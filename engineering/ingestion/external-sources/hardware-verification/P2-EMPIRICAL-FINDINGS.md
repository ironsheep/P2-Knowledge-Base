# P2 Empirical Findings — Running Ledger

**Golden source.** Each entry is a P2 behavior we **proved by test**, not by reading a
document. Cite these when grounding a YAML or manual change. Format per entry: the
**fact**, **how proven** (test + rig), the **result** (verbatim excerpt), the
**verdict + date**, and **what it grounds**.

> **Authority note.** For what was *observed*, these entries are ground truth — the
> silicon answered. Documentary sources (Silicon Doc, Titus) and our YAML are
> *downstream* of this. Where a host tool (PNut-Term-TS) behavior is recorded, note
> it may since have been fixed; silicon behavior is stable.

**Outcome legend:** `CONFIRMED` (test proved the claim) · `CONFIRMED-FALSE` (test
disproved the claim) · `NOT-OBSERVED` (could not reproduce; not asserted) ·
`HOST` (a toolchain/host behavior, not silicon). These are the **Outcome** row of
`AUTHORITATIVE-SOURCES.md` §1.5.4, which defines them; an entry's lifecycle
(`accepted` · `superseded → EF-NNN` · `retracted`) is its **Status** row there.

**Never allocated:** EF-005 … EF-009 — no entry in the ledger's history carries these ids; the numbering ran EF-004 → EF-010.

**Next EF ID: `EF-383`** — take the number from this line and advance it in the same edit that files
the entry. Each accepted entry's record fields, and any later status, are in
[`EF-INDEX.md`](EF-INDEX.md).

> **From 2026-11-09, new entries carry the record in `AUTHORITATIVE-SOURCES.md` §1.5.4.** That
> covers kind, relation to the documents, applicability (including the binary hash), coverage,
> controls, support, separate verdicts, and status. Accepted entries above that date are frozen and
> are not edited; the run audit (§1.8 A) records their fields in the EF index.

> **Sibling ledger.** Hardware results from a PARTNER PROJECT's bench live in
> [`EXTERNAL-HARDWARE-FINDINGS.md`](EXTERNAL-HARDWARE-FINDINGS.md) as `XF-NNN`. They are
> **equal in kind** to these entries — silicon answered there too. They are kept separate
> because `EF-NNN` carries a promise this ledger can keep and that one cannot: *we* built the
> test, *we* ran it, so its rig, its scope and its failure modes are ours to answer for. An
> `XF` entry names whose bench it was and carries that project's own scope statement verbatim.

**Campaigns:** [2026-06 — DEBUG windows & smart pins](campaigns/2026-06-debug-windows-and-smart-pins/README.md) · [2026-08 — manual corrections](campaigns/2026-08-manual-corrections/README.md) · [2026-09 — P2 errata predictions](campaigns/2026-09-p2-errata-predictions/README.md) · [2026-10 — KB findings](campaigns/2026-10-kb-findings/README.md) · [2026-10 — P2KB close-out, bench round 1](campaigns/2026-10-p2kb-close-out/README.md) · [2026-11 — KB contract gaps](campaigns/2026-11-kb-contract-gaps/RESULTS.md)

---

## DEBUG display windows (Spin2 backtick protocol)

### EF-001 · Backtick display TEXT must be single-quoted — `CONFIRMED`
*KB:* `language/spin2/statements/debug.yaml`; `language/spin2/debug-displays/term.yaml`
Double-quoted text in a backtick named-window feed is **silently dropped** (no compile
error); single-quoted text renders. *Proof:* `test1-term-string-quoting` — single-quoted
body displayed in full; both double-quoted bodies were blank. *Date:* 2026-06-17 (real P2,
Stephen). *Grounds:* F-136; `term.yaml`, `statements/debug.yaml`, `ch03-term.md`.

### EF-002 · A value-only FORMATTER fed to a named TERM renders as a glyph; use `` `(value) `` for text — `CONFIRMED`
*KB:* `language/spin2/debug-displays/term.yaml`
`` `udec_(value) `` into a NAMED TERM renders a single raw-byte glyph (char = the value),
not decimal text — and a bare formatter between text (`SDEC(x)`) showed nothing. The
trailing-underscore value-only formatters (`udec_`/`sdec_`/`uhex_`) emit a *numeric data
element* — the form the graphical windows (SCOPE/LOGIC/FFT) consume as a data point — so a
TERM renders that number as a character glyph (value 42 → `*`). The value-to-TEXT path in a
named feed is **`` `(expr) `` substitution** (short for SDEC_): `` debug(`MyTerm 'count =
`(n)') ``. *Proof:* `test1` W3 (nothing) + W4 (glyph char 42). *Corroborated by docs:* Spin2
v55 `spin2-v55-text.txt` L1090 + the canonical named-TERM example L1299 `` debug(`MyTerm 1
'Temp = `(i)') ``. *Date:* 2026-06-17 (test); resolved 2026-06-18. *Grounds:* F-136 — DONE
(`term.yaml`, `ch03-term.md`).

### EF-003 · A SCOPE channel-def on the CREATE line prevents window creation — `CONFIRMED`
*KB:* `language/spin2/debug-displays/scope.yaml`
SCOPE channel/trigger config MUST be a separate message AFTER create. With six windows
created, only the one whose channel-def (`'SC inline' -1000 1000`) sat on the create line
failed to appear. LOGIC + SCOPE_XY create-line labels DO work (those are config-phase).
*Proof:* `test2-createline-vs-config` (clean run). *Date:* 2026-06-17. *Grounds:* F-137;
`scope.yaml`, `statements/debug.yaml`, `ch07-scope.md`. (Confirms the **3-phase window
lifecycle**: create → one-time config → looping updates.)

### EF-004 · An FFT window with NO channel declared renders nothing — `CONFIRMED`
*KB:* `language/spin2/debug-displays/fft.yaml`
The FFT window needs at least one channel declared (as a separate post-create message)
before fed samples render. *Proof:* `test2c-fft-baseline` (the manual's verbatim minimal
snippet, no channel) = **blank on BOTH PNut-Term-TS and real PNut**; `test2d-fft-with-channel`
(same + one channel-decl line + a phase accumulator) = **single clean peak**. *Date:*
2026-06-17/18. *Grounds:* F-138; `ch09-fft.md` (released-manual snippet fixed), `fft.yaml`.
*Note:* the published figure recipe also warns full-scale `$7FFF_FFFF` can make peaks
vanish — use ~1000 with matching amplitude.

### EF-H01 · PNut-Term-TS window-registration same-ms collision — `HOST` (fixed)
Two windows created in the same millisecond could collide on a `<type>-<ms>` id. Observed
earlier; a clean `test2` run confirms it is fixed in PNut-Term-TS. *Note:* the FFT
"render gap" was NOT a host bug — it was the missing channel decl (EF-004).

<!-- 2026-07 conflict-test suite (A–J): v55-text-vs-REF-Pascal conflicts + undocumented
     behaviors, settled on real P2. Sources versioned under
     campaigns/2026-07-debug-conflict-tests/. Read-back via image-tools-mcp + PIL
     (centroid / color / geometry) by Claire; run on real P2 by Stephen (I/J on both
     macOS + Windows). Full analysis: the manual's audit/v55-vs-REF-reconciliation-2026-07-10.md. -->

### EF-025 · TERM default color pair is `clLime` ($00FF00), NOT the `GREEN` keyword — `CONFIRMED`
*KB:* `language/spin2/debug-displays/term.yaml`
The TERM default foreground is `clLime` = `$00FF00`, distinct from what the `GREEN` keyword
renders. *How proven:* `conflict-testA-term-color` — render the default TERM vs a
`GREEN`-keyword TERM; sample glyph-core RGB. *Result:* default glyph cores = **$00FF00**;
`greenkw` cores = **$09FF09** (exact, distinct). *Date/rig:* 2026-07-10, real P2 (Stephen),
read-back Claire. *Grounds:* C-R6 — v55 text "Green" INVERTS; `term.yaml` "Lime" + the manual
stand (add reader-note: no LIME keyword, reproduce with `GREEN`). *Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testA-term-color.spin2`.

### EF-026 · FFT negative `LINESIZE` draws vertical FILLED BARS (width grows with |n|), not isolated lines — `CONFIRMED`
*KB:* `language/spin2/debug-displays/fft.yaml`
A negative FFT `LINESIZE` renders filled vertical bars whose width scales with `|n|`. *How
proven:* `conflict-testB-fft-linesize` — render at `+4`, `−4`, `−16`; measure bar geometry.
*Result:* `pos(+4)` = thin connected polyline; `neg(−4)` = filled bar ~6px; `neg16(−16)` =
rectangular filled bar ~12px. *Date/rig:* 2026-07-10, real P2 (Stephen). *Grounds:* C-R5 —
v55 text "isolated vertical lines" INVERTS; `fft.yaml` "filled bars of width |n|" + manual
stand. *Source:* `.../conflict-testB-fft-linesize.spin2`.

### EF-027 · LOGIC keyword ranges: `LINESIZE` default 3 (→32), `SAMPLES` max 2047, `SPACING` min 1 default 8 — `CONFIRMED`
*KB:* `language/spin2/debug-displays/logic.yaml`
*How proven:* `conflict-testC-logic-ranges` — render LOGIC at `LINESIZE` 1/3/7/20/32,
`SAMPLES` 1024/2047/2048, `SPACING` 1/2/8; use window-width as a pixel ruler + measure trace
thickness. *Result:* default `LINESIZE` = **3px** (= `ls3`), monotone 1→3→5→11→**17px** at 32,
no clamp; `SAMPLES` `s2047`=2097px vs `s2048`=2097px **identical** → **2048 clamps, max 2047**;
`SPACING 1` accepted (`sp1`114 ≠ `sp2`178), default `SPACING` = **8** (`def` width 562 =
64·8+50). *Date/rig:* 2026-07-10, real P2 (Stephen). *Grounds:* C-R1/C-R2/C-R3 — v55 text
(`1_to_7`/`4_to_2048`/`2_to_32`) INVERTS; `logic.yaml` + manual stand. *Source:* `.../conflict-testC-logic-ranges.spin2`.

> **⚠️ PARTIAL CORRECTION 2026-07-14 — the RANGES stand; the UNIT CONCLUSION was WRONG.**
> **STANDS:** `LINESIZE` default **3**, accepted to **32** (no clamp at 7); `SAMPLES` max **2047**;
> `SPACING` min **1**, default **8**. Those are unaffected.
> **RETRACTED: the "`LINESIZE 3` -> 3px, therefore 1:1 / whole-pixels" reading.** It took a single
> *small-n* point as proof of a 1:1 law. **EF-027's own curve refutes it:** widths 1,3,5,**11**,**17** for
> `LINESIZE` 1,3,7,**20**,**32** -> the slope from 20 to 32 is `(17-11)/(32-20)` = **0.5**. That is
> **half-pixels**, riding a ~1px anti-aliasing envelope that dominates at small n and vanishes at large n.
> Directly re-measured 2026-07-14 (`conflict-testL`, SCOPE, flat trace): `LINESIZE` 3/7/20/32 ->
> **2/4/10/16** logical px = **exactly n/2**. See **EF-041**.
> **Consequence:** the "half-pixel wording is BANNED" instruction derived from this entry was wrong, was
> propagated into the 2026-07-14 REF cleanup handoff, and caused correct half-pixel wording to be stripped
> from the REF. v55's "half-pixels" was right all along.

### EF-028 · PLOT TEXTSTYLE weight bits are honored but the DEBUG font does NOT visibly distinguish the four weights ($00 renders == $01) — `CONFIRMED`
*KB:* `language/spin2/debug-displays/plot.yaml`
The style byte's weight field (bits 0–1) selects nominal font weights — Pascal
`weight[0..3] = (100,400,700,900)` = thin/normal/bold/heavy (PLOT theory-of-ops) — but the
DEBUG display font does not render them distinctly: `$00` renders identically to `$01`, and
the source's own style-example notes `$02` = "same as 0". *How proven:*
`conflict-testD-textstyle` — render TEXT rows `$00`–`$03`; measure prefix ink %. *Result:*
`$00`=**18.66%** ≈ `$01`=**18.71%** (identical); `$02`=11.6%, `$03`=12.3%. *Date/rig:*
2026-07-10, real P2 (Stephen), PIL ink-% (Claire). *Grounds:* F-205a — the manual's "`$00` =
light (lighter than the `$01` default)" is REFUTED (no visible difference); the nominal
weight mapping (per Pascal) is correct as a *selector* but does not render distinctly. Fix
the manual to state the nominal mapping + this render caveat. *Source:* `.../conflict-testD-textstyle.spin2`.

### EF-029 · MIDI accepts a 24-bit `$RRGGBB` color (rgb24), not named-only — `CONFIRMED`
*KB:* `language/spin2/debug-displays/midi.yaml`
*How proven:* `conflict-testE-midi-color` — render MIDI keys colored via rgb24 (`$0000FF`,
`$00FF00`) vs the `GREEN` keyword; sample key colors. *Result:* `rgbBLUE($0000FF)`=blue,
`rgbGREEN($00FF00)`=green **== `keyword`(GREEN)**; a blue key cannot be a default/green-fluke →
rgb24 definitively parsed. *Date/rig:* 2026-07-10, real P2 (Stephen). *Grounds:* B26 — the
"force named-only" finding INVERTS; the manual's `$RRGGBB` example stands. *Source:* `.../conflict-testE-midi-color.spin2`.

### EF-030 · SCOPE default `SIZE` width is 256 (not 255) — `CONFIRMED`
*KB:* `language/spin2/debug-displays/scope.yaml`
*How proven:* `conflict-testF-scope-size` — render SCOPE at `SIZE` 255/256/512 + default;
measure window width. *Result:* `s255`=269px vs `s256`=270px (**exactly 1px apart**),
`s512`=526px (+256); `s_default`=**270 = the s256 rail**. *Date/rig:* 2026-07-10, real P2
(Stephen). *Grounds:* C-R7 — v55 text "255" INVERTS; `scope.yaml` "256×256" + manual stand.
*Source:* `.../conflict-testF-scope-size.spin2`.

### EF-031 · PLOT TEXTSTYLE justification is a per-axis HYBRID — horiz %10=right/%11=left, vert %10=top/%11=bottom — `CONFIRMED`
*KB:* `language/spin2/debug-displays/plot.yaml`
The value→direction mapping differs by axis. *How proven:* `conflict-testI-textstyle-justify`
— render a `$00` center-align control plus `$20`/`$30` (horiz) and `$80`/`$C0` (vert) against a
guide line; centroid analysis of ink vs the guide. *Result:* `$00` control straddles the guide
both axes (centroid ≈ anchor). **Horiz:** `$20`(%10) ink LEFT of anchor → right-justified;
`$30`(%11) RIGHT → left. **Vert:** `$80`(%10) ink below guide (top-edge pinned) → top; `$C0`(%11)
above → bottom. *Date/rig:* 2026-07-11 (00:58–00:59, both macOS + Windows), real P2 (Stephen),
centroid PIL (Claire). *Grounds:* F-205b — horiz **v55 text correct** (REF §4.3 inverts); vert
**REF correct** (v55 text inverts). Note vertical also confirms the Pascal source
(`2:ty:=h //top; 3:ty:=0 //bottom`); the manual's `2=bottom,3=top` is inverted → fix to
`2=top,3=bottom`. *Source:* `.../conflict-testI-textstyle-justify.spin2`.

> **RE-VERIFIED 2026-07-14 — EF-031 STANDS. Do not "correct" it, and do not align the manual to the REF here.**
> The 2026-07-14 REF rebuild asserts the **opposite ink on BOTH axes** (`%10` ⇒ *"the text sits to the RIGHT of
> the anchor"*) and adds the line *"Hardware measurement and the code agree."* **It does not.** Re-measured
> straight from the original `img-macOS/textI_horiz.bmp` / `textI_vert.bmp`, with PLOT's **Y-UP** mapping applied
> (`screen_y = 209 − user_y`; forgetting this is what makes the rows read in reverse order and is the trap here):
> both `$00` controls **straddle** the guide (so the instrument discriminates — the test is valid), and
> `$20`(%10) ink lands **LEFT** (x 72–157, centre 114.5, anchor 160) while `$30`(%11) lands **RIGHT**
> (163–247, centre 205.4); `$80`(%10) lands **BELOW** the guide (centre 122.4, guide 104) and `$C0`(%11)
> **ABOVE** (centre 89.6). Identical to the original record.
> The REF derives its claim from `2: tx := 0` and argues no implementation could put ink left of a zero offset —
> but silicon says it does, on both axes. **The mechanism is an open question for the REF/`.pas` side; the
> observation is not.** Manual `ch05:319-320` and `plot.yaml:67` match this ledger and are CORRECT — leave them.
> *(Aside: `conflict-testI` itself carried the ch05 COLOR/TEXT defect — the colour keyword sat before `SET`
> instead of before `TEXT`, so every row rendered default white and the intended colour-coding never happened.
> The test resolved anyway because its rows are separable by position. Fixed 2026-07-14.)*

### EF-032 · PLOT POLAR: θ=0 points EAST (+x); increasing θ is counter-clockwise; no flip — `CONFIRMED`
*KB:* `language/spin2/debug-displays/plot.yaml`
*How proven:* `conflict-testJ-polar-theta0` — render a POLAR wheel with four colored spokes at
0°/90°/180°/270°; sample color at ρ≈150 around the origin (200,200). *Result:* **East=RED(0°)**
(#BF0707), **North/up=GREEN(90°)** (#07BF07), West=BLUE(180°), South=YELLOW(270°) → θ=0 East,
increasing θ CCW (math convention), no flip. *Date/rig:* 2026-07-11 (both platforms), real P2
(Stephen). *Grounds:* F-208 — closes the ch05 POLAR flip-risk; fills a doc gap (θ=0 direction
was undocumented in manual + `plot.yaml`). *Source:* `.../conflict-testJ-polar-theta0.spin2`.

---

## PASM2 core & hub (silicon — 2026-07 conflict-test suite)

### EF-033 · AUGS/AUGD augment SURVIVES intervening instructions — "must immediately precede" is FALSE — `CONFIRMED-FALSE` (of the "immediately precede" claim)
*KB:* `language/pasm2/augs.yaml`
The 23-bit augment prefix is consumed by the next instruction with a `#` immediate regardless
of intervening non-augmenting instructions. *How proven:* `conflict-testG-aug-intervening` —
compare a register's value after an augmented immediate reached via four intervening paths (M1
a NOP, M2 an ALU op (ROR), M3 two NOPs, M4 an ADD #S) vs an "absent-augment" rail. *Result:*
`noaug`=**$000001EF** (absent) vs `direct`=**$000055EF** (applied); M1/M2/M3/M4 **all =
$000055EF = direct**. *Date/rig:* 2026-07-10, real P2 (Stephen). *(Rig note: a run-1 `direct`
mismatch was rig-caught; relative rails unambiguous on re-run.)* *Grounds:* C-56 correct;
"augment must immediately precede" WRONG. Full write-up: catalog #644. *Source:* `.../conflict-testG-aug-intervening.spin2`.

### EF-034 · Hub egg-beater: scalar hub access ~15–16 clk each vs streaming ~2 clk/long (~7–8×) — `CONFIRMED`
*KB:* `architecture/hub.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`
*How proven:* `conflict-testH-eggbeater-timing` — cycle-count scalar `RDLONG` (×1, ×8) vs a
`SETQ`-block burst and a 16-long FIFO stream, using a base-2-clk NOP loop to resolve single
clocks. *Result:* `scalar1`=**15 clk**, `scalar8`=**16 clk/read**; `setq8`=**2 clk/long**,
`fifo16`=**2 clk/long**. *Date/rig:* 2026-07-10, real P2 (Stephen). *Grounds:* C-09 (scalar
RDLONG blocks ~9–16 clk) stands; egg-beater rotor confirmed. Full write-up: catalog #132.
*Source:* `.../conflict-testH-eggbeater-timing.spin2`.

### EF-035 · Two GETCTs bracketing a sequence add a fixed 2-clock measurement overhead (not 4) — `CONFIRMED`
*KB:* `language/pasm2/getct.yaml`
The cost of measuring elapsed cycles with a GETCT pair is **2 clocks** (one GETCT's worth), not
4. *How proven:* `getct-overhead-char` — cog-resident (2-clk-exact) PASM: a back-to-back GETCT
pair (`d_ctrl`) plus 10-NOP (20-clk) and 20-NOP (40-clk) bracketed sequences (`d_10`/`d_20`).
*Result:* `d_ctrl`=**2**, `d_10`=**22**, `d_20`=**42** — overhead = 2 three independent ways
(`d_ctrl`; `d_10`−20; `d_20`−40), slope exactly 1 clk/clk (linearity confirms the reading tracks
inserted cycles, ruling out a fixed-value artifact — the two-tailed control). *Date/rig:*
2026-07-11, real P2 (Stephen), debug-log readback. *Grounds:* A-F2 — the Assembly manual's
"2-cycle measurement overhead" (chapter-04-timing) is CONFIRMED; the pre-sweep "4-cycle" figure
is REFUTED. **Scope note:** proves the overhead RESULT (2), NOT the intra-instruction latch
mechanism — a 2-clk overhead falls out for any consistent GETCT latch point (start *or* end), so
the manual states the result, not a "samples-at-start" rationale. *Source:*
`.../campaigns/2026-07-pasm2-timing/getct-overhead-char.spin2`.

---

## Smart pins

### EF-010 · %00101 (transition) Y=0 leaves the pin IDLE — `CONFIRMED-FALSE` (of the YAML claim)
*KB:* `architecture/smart-pins/smart-pin-00101-transition-output.yaml`
Writing Y=0 in transition mode does NOT generate continuous transitions (the YAML claimed
it did) — the pin holds idle. Continuous square-wave generation is the NCO modes
(%00110/%00111). *Proof:* `test3-smartpin-00101-y0-continuous` over wired loopback P0→P2 /
P1→P3 — control pin at Y=2000 toggled then stopped; the Y=0 pin never toggled. *Date:*
2026-06-17. *Grounds:* F-135; `smart-pin-00101-transition-output.yaml` (false
`continuous_mode` block deleted).

### EF-011 · Universal smart-pin init order: enable BEFORE WYPIN — `CONFIRMED` (ratified)
*KB:* `architecture/smart-pins/smart-pin-00101-transition-output.yaml`; `language/pasm2/wrpin.yaml`; `language/spin2/methods/pinstart.yaml`
The teachable order is **Reset (PINCLEAR/DIRL) → Setup (WRPIN/WXPIN) → Enable (PINHIGH/DIRH)
→ Operate (WYPIN)**. It is **REQUIRED** for trigger/serial modes (Y is held 0 during reset,
so WYPIN-before-enable never triggers) and **SAFE** for value modes (order-independent).
`pinstart()` (which does WYPIN before DIRH) is therefore **UNSAFE for the trigger modes**.
*Proof — the A/B sweep:* `test4` (transition: old order never toggled, new order worked);
`test60` pulse %00100 **PASS-REQUIRED** (old=0, new=1); `test61` NCO %00110 **PASS-SAFE**
(200/200); `test62` async-TX %11110 **PASS-REQUIRED** (0→1); `test63` DAC-noise %00001
**PASS-SAFE** (305/305). None failed. *Date:* 2026-06-17. *Grounds:* F-135/F-139; the
set-wide reorder across the smart-pin YAMLs.

### EF-012 · WRPIN #0 resets a RUNNING smart pin with NO DIR cycle — `CONFIRMED` (Titus right)
*KB:* `language/pasm2/wrpin.yaml`
*Proof:* `batch1` RA-06 — `running=200, after=0`. *Date:* 2026-06-17. *Grounds:* IOSP ch4;
Titus cross-audit RA-06.

### EF-013 · NCO with Y=0 produces NO output (static) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`
*Proof:* `batch1` RA-12 — `Y=0 events=0`, control (Y>0) `events=200`. Corroborates EF-010
in a second mode. *Date:* 2026-06-17. *Grounds:* Titus cross-audit RA-12.

### EF-014 · DAC-noise (%00001) X=0 → sample period = 65 534 clocks (≈65536) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml`
*Proof:* `batch1` RA-17 — measured `period = 65_534`. *Date:* 2026-06-17. *Grounds:* IOSP
ch18 §18.3; Titus cross-audit RA-17. (The "reduces switching power" half remains for Chip.)

### EF-015 · RDPIN acknowledge AUTO-RESTARTS an event-timing (%10010) measurement — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-10010-time-x-a-events.yaml`
*Proof:* `test50-eventtiming-rdpin-restart` — two successive measurements both arrived
(`ok1=1 Z1=99_949_010`, `ok2=1 Z2=99_999_239`). *Date:* 2026-06-17. *Grounds:* Titus
cross-audit RA-24; IOSP ch13.

### EF-016 · async-TX first-byte glitch + $FF-preclear — `NOT-OBSERVED` (real wire)
*KB:* not a KB fact — NOT-OBSERVED asserts nothing; the KB does not assert the gotcha
The widely-repeated "first async-TX byte is corrupted unless you send a $FF settling frame"
gotcha did NOT reproduce. Over a **real wired loopback (TX P0 → RX P2)**, the cold first
byte arrived clean with no settle and no preclear, for both `$A5` and `$01`. (Raw 32-bit
words showed a faint sub-bit line-settle signature that does not corrupt the decoded byte.)
*Proof:* `test51b-asynctx-firstbyte-glitch-wired`. *Date:* 2026-06-17. *Disposition:* do not
assert the gotcha as a rule; not forwarded to Chip (Stephen). *Grounds:* IOSP async chapter;
recorded in the IOSP disproven-findings staging doc. **Supersedes** the earlier inconclusive
internal-loopback `test51` (which had also accidentally applied the fix via the universal
init order).

### EF-017 · Concurrent single-signal counter cells (%10101/%10110/%10111) need BOTH A and B routed — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-10110-count-highs-in-x-clocks.yaml`; `architecture/smart-pins/smart-pin-10111-count-periods-in-x-clocks.yaml`
The period-aligned X-clocks counter modes measure A-rise → B-rise (Y=%00). When several cells
watch one signal pin via relative-input routing, routing the **A-input only** (`P_MINUS*_A`)
**hangs**: each neighbour's B-input stays on its own idle pin, which never rises, so the window
never closes and IN never asserts. Routing **both** inputs (`P_MINUS*_A | P_MINUS*_B`) works.
*Proof:* `test70-f187-f192-concurrent-routing` — ~1 MHz NCO on P0 → P2 (jumper); rig phase
(mode %10010, A-only) proved all four cells' A-inputs LIVE (ticks≈199_850 for 1000 rises); then
**PASS A (A-only) → P3 TICKS / P4 HIGHS / P5 PERIODS all TIMEOUT**, **PASS B (A|B) → all READY**
(ticks=2_000_000, highs=1_000_000, periods=10_000, freq=1_000_000 Hz). A-routing byte-identical
across passes + proven A-liveness ⇒ the missing B-input is the sole cause. *Date:* 2026-07-04.
*Log:* `logs/debug_260704-125420.log`. *Grounds:* corrects F-187 (A-only); closes F-192. Agrees
with the Silicon Doc ("B can be tied to the A pin for single-pin measurement"), the working
`fb_measfreq2P` donor, and the released P2AN004 companion (`P_MINUS1_A | P_MINUS1_B`). *Applied:*
`smart-pin-10110/10111` YAML + IOSP ch15 §15 prose patched to route both inputs.

### EF-018 · Signed ADDS/SUBS/CMPS C-flag = TRUE SIGN (overflow-corrected), not bit-31 — `CONFIRMED`
*KB:* `language/pasm2/adds.yaml`; `language/pasm2/subs.yaml`; `language/pasm2/cmps.yaml`
On signed overflow the stored 32-bit result's bit 31 disagrees with the full-precision sign; silicon
sets C to the TRUE overflow-corrected sign — NOT bit 31, and NOT a signed-overflow flag. *Proof:*
`test71-signed-cflag-truesign` — six deliberately-overflowing cases, measured C = `0,1,0,1,1,0`, each
matching the true sign and OPPOSITE the bit-31 value: e.g. ADDS $7FFFFFFF+$1 → C=0 (result $80000000,
bit31=1); ADDS $80000000+$FFFFFFFF → C=1 (result $7FFFFFFF, bit31=0); SUBS/CMPS likewise. *Date:*
2026-07-04. *Grounds:* upgrades F-165 (adds/subs/cmps "true sign" wording) from documentary to empirical.

### EF-019 · Reordered smart-pin init preserves NCO phase-lock and sync-serial gapless streaming — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`; `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml`
> **Scope note, 2026-10-07 (F-554):** proof (b) measured inter-word **cadence** only, never word
> content. EF-090 later measured content: for %11100 continuous TX, priming **after** enable loses
> the first word. So (b) shows gapless streaming, not that prime-after-enable is correct for
> %11100 — the KB follows EF-090 (first word written during reset). Proof (a) stands.
The universal-order reorder (enable BEFORE WYPIN) does not disturb (a) a phase-locked NCO pair or
(b) sync-serial continuous double-buffering. *Proof (a):* `test72-nco-phaselock` — two NCOs set up with
the reordered init, 90° loaded via WXPIN, measured with mode %10011 through input routing (test70/F-192
machinery): period T=2000 clks exact, A→B offset **dead-stable at 1580 clks (0.79 T) across 4 repeats,
spread 0** ⇒ the pair starts and stays locked. *Proof (b):* `test73-syncserial-gapless` — %11100
continuous TX, reordered prime-after-enable: steady inter-word cadence 1584/1584/1592/1600 clks
(spread 16 ≈ one 8-bit word-time) ⇒ gapless double-buffer. *Date:* 2026-07-04. *Grounds:* closes the
F-139 residual hardware checks (the reorder was ratified order-insensitive by test61/EF-011; these two
special cases were flagged for a hardware look). *Note:* the phase read 0.79 T vs the ideal 0.75 T — a
fixed ~4% measurement/edge-definition offset, NOT drift (the zero spread is the phase-lock evidence).

### EF-020 · SETQ+WAITSEx = single-instruction event-OR-timeout; no-SETQ WCZ is a free flag-clear — `CONFIRMED`
*KB:* `language/pasm2/waitse1.yaml`
A `SETQ` (future CT target) immediately before an event-wait makes that ONE stalling instruction release on whichever
comes first, reporting which via `WC`: event first → C=0, timeout first → C=1. With **no** preceding SETQ, no timer is
armed, so the event is always "first" and `WAITSEx WCZ` clears **both** C and Z (a legitimate free-flag-clear idiom).
*Proof:* `test74-waitse-setq-timeout` (P0, single cog, rising-edge event) — event-wins (edge before wait, far SETQ)
**C=0**; timeout-wins (P0 held low, near SETQ) **C=1**; no-SETQ `WCZ` (edge) **C=Z=0**. *Date:* 2026-07-04. *Grounds:*
refutes IOSP ch05's "no single instruction waits on an event and a timer at once" (F-193); confirms the forum
(evanh/TonyB) no-SETQ corner case. Mechanism is shared by the 14-instruction wait family (WAITSE1-4, WAITCT1-3,
WAITATN, WAITFBW, WAITINT, WAITPAT, WAITXFI, WAITXRL, WAITXRO). *Rig note:* first run used P16, which has external
hardware that held the level high (no-event case failed); moved to P0 + a discrete rising edge for determinism.

---

## Cross-cog data structures (silicon — 2026-07 P2AN007 rig suite)

*Campaign: `campaigns/2026-07-cross-cog-data-structures/` (5 rigs + GOLDEN analysis). All dual-tail:
each rig runs the correct discipline AND a deliberately-broken control with any injected delay applied
identically to both arms, and refuses to report PASS unless the broken arm actually fails. `pnut_ts`
v1.55.0 `-d`, real P2 silicon, RAM download, `_clkfreq = 200_000_000`, 2026-07-13.*

### EF-036 · Ring buffer: publishing the index BEFORE the record's fields tears every time — `CONFIRMED`
*KB:* `application-notes/p2an007-data-structures-new-facilities.yaml`
In a single-producer/single-consumer hub ring of multi-field records, advancing the publish index
**after** writing a slot's fields is what prevents a torn read; advancing it **first** exposes the slot
while it is still being written. *How proven:* `vt1-ring-buffer-integrity.spin2` — two arms, identical
1µs window between the two field writes, differing only in where the index advance happens; the
consumer checks the invariant `value == seq * 10` on every record it drains. *Result:* fields-then-index
= **0 torn records in 200,000**; index-then-fields = **200,000 torn in 200,000** (every record).
Reproduced identically on two runs. *Verdict:* CONFIRMED 2026-07-13. *Grounds:* P2AN007 R2 + the
`data-flow-contracts` ring/buffer-management patterns; the "publish the index LAST" rule is not a
stylistic preference but the entire safety property.

### EF-037 · A record packed into ONE long is NOT atomic unless it is published in ONE store — `CONFIRMED`
*KB:* `application-notes/p2an007-data-structures-new-facilities.yaml`
**The counter-intuitive one.** Spin2 v54 member bitfields let a whole record (opcode + argument +
sequence) occupy a single LONG. Fitting in one long does **not** make the record atomic: each bitfield
write is a **read-modify-write of the backing long**, so filling the *shared* record field-by-field is
several separate stores and a reader lands between them. Atomicity comes from staging the record in a
private local and publishing it with **one** whole-struct store (and snapshotting it with one
whole-struct load). *How proven:* `vt4-packed-long-atomicity.spin2` — two arms, identical 1µs window
between field writes, differing only in whether the fields are assembled privately first; the reader
takes a one-load snapshot and checks `arg == opcode * 100 and seq == opcode`. *Result:* staged +
one-store publish = **0 torn snapshots in 200,000**; the same fields written straight into the shared
long = **116,452 torn in 200,000** (109,642 on a prior run — reproduced). `SIZEOF(cmd_t)` = 4 bytes as
expected. *Verdict:* CONFIRMED 2026-07-13. *Grounds:* P2AN007 R5 + `concepts/struct-bitfields.yaml`;
this is the fact the recipe is built around, and it inverts the natural assumption that a
one-long record is inherently safe to publish.

### EF-038 · Latest-wins mailbox: the seq/ack handshake is LOAD-BEARING — removing it tears 100% for any worker that dispatches between reads — `CONFIRMED` (F-213)
*KB:* `application-notes/p2an007-data-structures-new-facilities.yaml`; `language/spin2/patterns/implementation/spin2_latest_wins_mailbox.yaml`; `architecture/decomposition/data-flow-contracts.yaml`
A latest-wins mailbox whose worker reads `opcode`, `arg0`, `arg1` as three separate reads of shared
memory is protected **only** by the seq/ack handshake, which is what stops the writer overwriting the
command mid-read. *How proven:* `vt2-mailbox-publish-order.spin2` exp-2 — a **slow worker** (25µs
between reading the opcode and reading its arguments, modelling the near-universal `CASE cmd.opcode`
dispatch), with a matched control carrying the same slow worker and the ack present. *Result:* ack
present = **0 bad in 20,000**; ack removed = **20,000 bad in 20,000** (every single command torn). The
matched control is what isolates the ack as the cause rather than the injected delay. *Also measured
(the trap):* a **tight polling worker** with no work between its reads wins the race against the writer
and reports **zero** — so the missing ack *looks fine* under exactly the test most people would write.
Safety without the ack is contingent on worker timing. *Verdict:* CONFIRMED 2026-07-13. *Grounds:*
grounds **F-213** — P2AN007 v0.1.0's R3 invited the reader to drop the handshake ("drop that wait and
the newest command always wins"); v1.0.0 replaces it with a pitfall plus the two safe non-blocking
alternatives (pack the payload into one long per EF-037, or re-check the sequence after copying and
discard a straddling copy).

### EF-039 · One hardware lock serializes a concurrent enqueue read-modify-write; without it two writers collide — `CONFIRMED`
*KB:* `application-notes/p2an007-data-structures-new-facilities.yaml`
When two cogs enqueue to one queue, "advance the head index" is a read-modify-write they can interleave:
both read the same head, both write the same slot, and one record is lost while the head advances only
once. Bracketing the enqueue with a single P2 hardware lock (`LOCKTRY`/`LOCKREL`) makes it exclusive.
*How proven:* `vt3-lock-serializes-writers.spin2` — two writer cogs, identical 10µs window **inside**
the critical section in both arms, differing only in whether the lock brackets it; the consumer tracks
each writer's payload sequence and counts any gap or repeat as a lost/duplicated slot. *Result:* locked
= **0 anomalies in 20,000 drained**; unlocked = **3,331 anomalies**. *Verdict:* CONFIRMED 2026-07-13.
*Grounds:* P2AN007 R4 + `architecture/locks.yaml`. **Rig caveat worth carrying forward:** at a 1µs
window this rig reported 14,976 anomalies on one run and **0** on the next from a logic-identical
binary — two cogs running deterministic loops hold a near-fixed relative phase, so the collision was
decided at `cogspin` time rather than sampled. The 10µs window makes the overlap structural. See
`engineering/operations/lessons-learned/two-cog-race-rigs-must-be-structural.md`.

### EF-040 · STRUCT members pack with no padding — OFFSETOF/SIZEOF confirmed against the published layout numbers — `CONFIRMED`
*KB:* `language/spin2/methods/offsetof.yaml`
Spin2 packs STRUCT members with no padding or alignment, and `OFFSETOF` (v53) / `SIZEOF` return exactly
that layout. *How proven:* `vt5-offsets-and-sizes.spin2` asserts every layout number P2AN007 prints to a
reader, then writes the header through raw addressing (`WORD[@buf + OFFSETOF(hdr_t.length)] := …`) and
reads it back by name through a `^struct` pointer view of the same bytes. *Result (11/11 PASS):* for
`hdr_t(LONG magic, WORD length, BYTE kind, BYTE flags)` — `OFFSETOF` magic=**0**, length=**4**,
kind=**6**, flags=**7**; `SIZEOF(hdr_t)`=**8**; payload starts at **+8**; every raw-addressed write read
back correctly by name. For `reading_t(LONG timestamp, LONG value, BYTE status)` — `SIZEOF`=**9**.
*Verdict:* CONFIRMED 2026-07-13. *Grounds:* P2AN007 R6/R1 + `methods/offsetof.yaml`; confirms the
Verify text the note prints is correct as published.


### EF-041 · `LINESIZE` and `DOTSIZE` units are decided by the shift constant: `shl 6` = HALF-pixels, `shl 7` = WHOLE pixels — `CONFIRMED`
*KB:* `language/spin2/debug-displays/scope.yaml`; `language/spin2/debug-displays/scope_xy.yaml`
The rendered size of a `LINESIZE`/`DOTSIZE` value is **not** one rule across the windows — it follows the
call site's shift, exactly as the v55 text says. *How proven:* `conflict-testK-dotsize-render` (isolated dots,
`LINESIZE 0`, constant feed) + `conflict-testL-scope-linesize` (flat trace, `DOTSIZE 0`); measured on the
captured BMPs, halved for the 2x Retina device-pixel scale (the window's own declared `SIZE` is the ruler).
*Result (logical px):*
| directive | path | measured | v55 says |
|---|---|---|---|
| SCOPE `DOTSIZE` | `shl 7` | 2→2, 4→4, 8→8, 16→16, 32→**32** (slope **1**) | "dot size **in pixels**" ✅ |
| SCOPE_XY `DOTSIZE` | `shl 6` | 2→1, 6→3, 12→6, 20→**10** (slope **½**) | "dot size in **half-pixels**" ✅ |
| SCOPE `LINESIZE` | `shl 6` | 3→2, 7→4, 20→10, 32→**16** (slope **½**) | "line size in **half-pixels**" ✅ |
**v55 is correct on every one.** `shl 7` face value = a whole-pixel **diameter**; `shl 6` face value = **half-pixels**
(i.e. rendered width = n/2). At small n a ~1px anti-aliasing envelope inflates the measurement — which is exactly
what made EF-027 misread its own data. FFT `DOTSIZE` is the same `shl 7` path as SCOPE (inferred, not measured).
**CONFIRMED ON PNut (ground truth) 2026-07-14** — captures re-run on real PNut (1×, no Retina) give the *same law*:
SCOPE `DOTSIZE` 2→2, 4→4, 8→8, 16→16, **32→32** (slope **1**); SCOPE_XY `DOTSIZE` 2→1, 6→3, 12→7, **20→11**;
SCOPE `LINESIZE` 3→2, 7→4, 20→10, **32→16** (slope **½** across the large-n points, where the ~1px AA floor stops
mattering). **PNut and pnut-term-ts agree, and both agree with v55** — so term-ts is at parity here, and the
correction rests on ground truth, not on the port.
*Date/rig:* 2026-07-14, real P2 (Stephen), **both PNut and pnut-term-ts**; corroborated 4 ways (v55 text + the
Pascal's shift geometry + both renders). *Grounds:* supersedes EF-027's unit conclusion; settles H-2/H-3.
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testK-dotsize-render.spin2`, `campaigns/2026-07-debug-conflict-tests/conflict-testL-scope-linesize.spin2`.

### EF-042 · BITMAP `SPARSE` draws ROUND DOTS on a SOLID BACKGROUND FILL, and the `DOTSIZE >= 4` gate is REAL — `CONFIRMED (PNut + pnut-term-ts)`
*KB:* `language/spin2/debug-displays/bitmap.yaml`
*How proven:* `conflict-testM-bitmap-sparse` — a 6×4 canvas of pure-green `$00FF00` pixels at `DOTSIZE 12`, with
`SPARSE $FF0000`, captured via `SAVE WINDOW` (a plain BITMAP `SAVE` writes the bitmap **1× un-DOTSIZEd** and would
have shown nothing). Rail: the same window with **no** `SPARSE` contains **no red at all**. *Result:* the sparse
window renders as a **solid red field carrying a grid of round green dots** — the sparse colour is a full-cell
**background fill** behind a round dot drawn in the pixel's own colour (dot ≈ ¾ of the cell; measured green/(green+red)
= 43%, against 44% predicted for a ¾-diameter disc in its cell). *Date/rig:* 2026-07-14, real P2 (Stephen), pnut-term-ts.
*Grounds:* v55 L1331 ("large **round** pixels against a **coloured background**") and the REF ToO ("a solid fill of the
whole cell") are **CORRECT**; the manual's `ch04:49` ("outline each magnified pixel … the outline (grid) colour") and
`bitmap.yaml:32` ("grid-border colour") are **WRONG** — figure and ground inverted. `ch04:398-400` was already right.
**THE `DOTSIZE >= 4` GATE IS REAL — CONFIRMED 2026-07-14** (`conflict-testP-sparse-gate`, 20×15 canvas so even
`DOTSIZE 3` yields a real window; read reduced to a binary "is there any RED?"):
| capture | red | verdict |
|---|---|---|
| RAIL-OFF (DS12, no `SPARSE`) | **0.0 %** | rail holds — red can only come from `SPARSE` |
| RAIL-SHAPE (DS12, `SPARSE`) | **42.3 %** | rail holds — the instrument discriminates |
| **`DOTSIZE 3`** | **0.0 %** | **`SPARSE` self-disables** |
| **`DOTSIZE 4`** | **20.8 %** | **`SPARSE` active** |
Bracketed exactly at **3 → off / 4 → on**. *Rig:* pnut-term-ts (the PNut leg of this run was invalidated by *our*
test design, not by disagreement — see below).
> ⚠️ **Test-design lesson (recorded because the failure is instructive).** The first `conflict-testP` gave its four
> windows **no `POS`**. That is fine on pnut-term-ts, which **auto-arranges** them — but PNut has **no auto-layout**
> and **stacks** every no-POS window at the host origin. Since `SAVE WINDOW` is a **desktop scrape of a screen
> rectangle**, all four PNut windows occluded one another and both DS12 scrapes returned the **byte-identical**
> image (md5 `4856803a…`). Rails that cannot discriminate ⇒ INCONCLUSIVE, never a verdict.
> **That failure is itself independent confirmation of EF-043** — PNut windows *do* overlap. `conflict-testP` now
> carries an **explicit `POS` on every window** and is re-runnable on both tools.
> ### 🔴 PROVENANCE — THIS ENTRY RESTS ON THE MIRROR, NOT ON GROUND TRUTH (flagged by Stephen, 2026-07-14)
> **Every observation in EF-042 was made on pnut-term-ts.** The PNut leg of both runs is **VOID**:
> `conflict-testM`/`conflict-testP` gave their BITMAP windows **no `POS`**, and PNut (unlike term-ts) has **no
> auto-layout** — all four windows stacked at the host origin. Since `SAVE WINDOW` is a **desktop scrape**, every
> PNut capture grabbed whichever window was **topmost** (`Gp04`, created last). Proof: `gateP_ds03` is
> **byte-for-byte a top-left crop of `gateP_ds04`**, and the two DS12 scrapes were byte-identical (md5 `4856803a…`).
> **Not one PNut gateP capture shows the window it names.**
>
> **This matters:** EF-042 is what reverses `ch04:49` from "outline / grid-border" to "background fill" — a
> reader-facing change — and **pnut-term-ts is a PORT that has diverged from PNut four times this week**
> (SCOPE_XY polar, PLOT vertical TEXTSTYLE, PLOT `OPACITY`, `SAVE…CLOSE`). A render measured on the mirror is not
> ground truth. `reference_pnut_is_ground_truth_termts_mirrors`.
>
> **What DOES support it, short of a PNut render:** the Pascal (`SmoothShape` — a round dot over a full-cell square)
> and **v55 L1331** ("large **round** pixels against a **coloured background**") both agree with what term-ts drew.
> Three-way agreement, but **zero PNut pixels.**
>
> **TO CLOSE:** re-run the **fixed** `conflict-testP` on PNut — it now carries an **explicit `POS` on every window**,
> so they cannot occlude one another. Until then EF-042 must not be cited as PNut/P2 ground truth, and `ch04:49`
> must not ship on it.

**BONUS (pnut-term-ts log only — PNut emits no such log) — BITMAP window size = canvas × `DOTSIZE`, exactly 1:1** (read free from the pnut-term-ts placement log,
no measurement needed): `BITMAP 'SpGate' **18x12**` (canvas 6×4 at `DOTSIZE 3`) and `BITMAP 'SpOff'/'SpOn' **72x48**`
(same canvas at `DOTSIZE 12`). 6×3=18, 4×3=12; 6×12=72, 4×12=48. This also states plainly why the `DOTSIZE 3` capture
was unreadable — an 18×12 window is **smaller than its own title bar.** The log said so before a single pixel was
counted.
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testM-bitmap-sparse.spin2`, `campaigns/2026-07-debug-conflict-tests/conflict-testP-sparse-gate.spin2`.

### EF-043 · No-POS window placement is TOOL-DEPENDENT — pnut-term-ts AUTO-ARRANGES (no overlap); PNut has no such feature — `CONFIRMED (pnut-term-ts)`
*KB:* `language/spin2/debug-displays/scope_xy.yaml` (and the POS entry of every debug-displays window)
*How proven:* `conflict-testN-pos-origin-overlap` — three PLOT windows created with **no `POS`**, in decreasing size.
The instrument turned out to be the **log, not the screenshot**: pnut-term-ts emits a `WINDOW_PLACED` line per
auto-placed window. *Result:* `Pa` (400×300) → `POS 1076,60`; `Pb` (300×220) → `POS 622,60`; `Pc` (200×150) →
`POS 1680,60` — **distinct x, common y, tiled, NOT overlapping, NOT cascaded.** The 4th window, created with an
**explicit** `POS 500 0`, got **no** `WINDOW_PLACED` line — the layout engine only engages when `POS` is absent.
*Date/rig:* 2026-07-14, real P2 (Stephen), **pnut-term-ts**.
**PNut half now has DIRECT EVIDENCE (2026-07-14):** the `conflict-testP` PNut run gave four no-POS BITMAP windows,
and two same-sized `SAVE WINDOW` desktop scrapes came back **byte-identical** — which is only possible if the windows
were **stacked on top of one another at a common origin**. PNut overlaps; it does not tile and does not cascade.
**⚠️ THIS IS A TOOL BEHAVIOUR, NOT A P2/PNut FACT.** Stephen: *"pnut-term-ts has special auto-layout ability when no
POS directive is specified… PNut on Windows has no such capability."* PNut places every window at its host display
origin and display windows do **not** cascade, so successive no-POS windows there **overlap**. **Both are true, of
different tools.** *Consequences:* (1) `logic.yaml` / `term.yaml` claim windows "don't overlap" — that is **term-ts
behaviour recorded as P2 fact**, a KB defect. (2) The manual must **not** assert either placement; it should teach
"omit `POS` and your tool places the window for you" and print **no pixel values**.
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testN-pos-origin-overlap.spin2`.

### EF-044 · SCOPE_XY `SIZE` is a RADIUS: the canvas is 2×SIZE, and the default is radius 128 (a 256×256 canvas) — `CONFIRMED`
*KB:* `language/spin2/debug-displays/scope_xy.yaml`
*How proven:* read straight off the pnut-term-ts placement log in `conflict-testO`. *Result:* `SCOPE_XY Good SIZE 150`
→ window **340×340** (canvas 300×300 = 2×150, + 40px margins); `SCOPE_XY Bad` with **no** `SIZE` → window **296×296**
(canvas **256×256**, i.e. an implied radius of **128**). **PNut-CONFIRMED (2026-07-14):** the `SIZE`-is-a-radius half is independently visible in the PNut captures —
`conflict-testK`'s `SCOPE_XY SIZE 150` window saves at **360×360** (canvas **300** = 2×150, + margins). *(The
`default = 128` half still rests on the term-ts placement log; PNut emits no such log. Low risk — v55 states it —
but note the provenance.)*
*Date/rig:* 2026-07-14, real P2 (Stephen); radius half on **both PNut and pnut-term-ts**, default half term-ts only.
*Grounds:* v55 L1179 ("display **radius**", default **128**) is **CORRECT**; the pre-cleanup SCOPE_XY ToO §4a claim of
"SIZE default 256 (→ 512 px)" was wrong (it mistook the stored pixel width for the directive's argument), which the
2026-07-14 REF rebuild had already fixed. This is the independent confirmation. *Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testO-scopexy-parser-hang.spin2` (log).

### EF-050 · BITMAP `SET` out-of-range is NOT clamped — the manual was RIGHT and the REF is WRONG — `CONFIRMED (PNut)`
*KB:* `language/spin2/debug-displays/bitmap.yaml`
**This one PREVENTED a regression: we were about to reverse correct shipped text.** *How proven:* `conflict-testQ` Q6 —
an 8×8 BITMAP cleared to black, then `` `SET 999 999 `` followed by a single **white** pixel. *Result:* the saved canvas
is **100 % BLACK — no white pixel anywhere.** A clamped `SET` would have put it at **(7,7)**. It is not there.
⇒ **`SET` out-of-range is NOT clamped.** The REF's "`KeyValWithin` = assign-and-clamp" reading does **not** hold for
`SET`, and the manual's `ch04:241` — *"an out-of-range coordinate is **ignored, not clamped**"* — **is CORRECT AS
SHIPPED. Do not reverse it.** (The `FIX-MANUAL` item that would have done so is **killed**.)
*Honest caveat:* the test fed exactly 64 pixels into a 64-pixel canvas, so the write pointer was already past the end
when `SET` fired — "ignored" and "accepted-then-drawn-off-canvas" both predict no white pixel. **The CLAMP hypothesis is
dead either way**, which is all the manual turns on; the precise mechanism is not cleanly isolated. A follow-up (feed 32
pixels, then `SET 999 999`, then a white pixel) would separate them.
*Date/rig:* 2026-07-14, real P2 (Stephen), PNut v55.
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testQ-doc-claims-battery.spin2`.

### EF-051 · A keyword placed after `SAVE` is CONSUMED AND DISCARDED — `` `Win SAVE CLEAR `` writes no file AND loses the CLEAR — `CONFIRMED (PNut)`
*KB:* `language/spin2/debug-displays/bitmap.yaml`
*How proven:* `conflict-testQ` Q2 — two identical green BITMAPs. One is sent `` `SAVE CLEAR ``; the other (the **rail**)
is sent a plain `` `CLEAR ``. *Result:* the `SAVE CLEAR` window is **100 % GREEN** (the `CLEAR` never ran) and **no file
was written**; the rail window is **100 % BLACK** (a plain `CLEAR` works perfectly). The rail discriminates, so the
finding is real and not a dead feed. *Date/rig:* 2026-07-14, real P2 (Stephen), PNut v55.
**Reader consequence:** `SAVE` swallows the next keyword. Put `SAVE 'name'` **last**, or you silently lose both the file
and the command you thought you sent.
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testQ-doc-claims-battery.spin2`.

### EF-052 · A runtime `` `RATE -1 `` FREEZES BITMAP auto-refresh — and v55's own Feeding table advertises it as legal — `CONFIRMED (PNut)`
*KB:* `language/spin2/debug-displays/bitmap.yaml`
*How proven:* `conflict-testQ` Q4/Q5 — two identical green BITMAPs are each fed a full canvas of **red**. One is first
sent `` `RATE -1 `` (the test); the other `` `RATE 6 `` (the **rail**). *Result:* the `RATE -1` window stays **100 %
GREEN — auto-refresh froze**; the rail window goes **94 % RED — still refreshing**. The rail proves the feed was alive,
so the freeze is real. *Mechanism (REF):* the `-1` → `width×height` substitution happens **only at the end of
`BITMAP_Configure`**; the update handler is a bare `KeyVal(vRate)`, and the rate cycle tests **equality** against a
counter that only counts up from 0 — so a negative rate can never match. A later `TRACE`, `CLEAR` or explicit `UPDATE`
un-freezes it. *Date/rig:* 2026-07-14, real P2 (Stephen), PNut v55.
**Reader consequence — a real trap:** **v55 L1342's Feeding table advertises `RATE -1` as a runtime directive.** It is
meaningful **only in the create message**. At runtime it silently kills the display.
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testQ-doc-claims-battery.spin2`.

### EF-046 · PNut v55 `SAVE WINDOW` captures the WRONG RECTANGLE — truncated, offset, sometimes the neighbouring window — `CONFIRMED (PNut)` — TOOL BUG
*KB:* not a KB fact — a PNut v55 tool defect; the KB records intent, not per-version tool bugs (bitmap.yaml steers to plain SAVE)
`SAVE WINDOW 'name'` is meant to write a `.bmp` of the **entire window**. On PNut v55 the capture rectangle is both
**too small** and **mis-positioned**, and it fails **silently** — the file is a valid `.bmp` of plausible size, so
nothing signals that the capture is bad. *How proven:* `conflict-testQ-doc-claims-battery` + `conflict-testP-sparse-gate`
— several BITMAP windows at **explicit, non-overlapping `POS`**, each saved **both ways** (plain `SAVE` and `SAVE WINDOW`).
*Result:*
| observation | evidence |
|---|---|
| **Truncates the bottom** | window = ~50px title bar + 64px canvas ≈ **114px** tall; capture = **93px**. The bottom **~21 rows of canvas are missing**, and ~4px of desktop wallpaper bleeds in on the right ⇒ the rect is offset horizontally too. |
| **Can miss the window entirely** | four other windows' `SAVE WINDOW` files contain **nothing but desktop wallpaper** — correct dimensions, zero window content. |
| **Can capture the WRONG window** | the `SPARSE` window (`POS 300 0`) returned a **solid green** image — the content of its **non-sparse neighbour** at `POS 0 0`. A plain `SAVE` of that same window, moments later, correctly showed the red-background/green-dot sparse pattern. |
**The plain `SAVE` form is CORRECT in every case we exercised** — it writes the window's own buffer: occlusion-immune,
chrome-free, and accurate. *(It is 1× un-`DOTSIZE`d, per v55 L1347 — which is why `SAVE WINDOW` is the documented tool
for capturing a magnified view, and why this bug matters. A `SPARSE` window is the exception: it allocates at physical
size, so its plain `SAVE` comes out magnified.)*
*Date/rig:* 2026-07-14, real P2 (Stephen), PNut v55 (Windows); confirmed visually by Stephen.
*Grounds:* **This dissolves an apparent mystery** — we briefly suspected PNut's *screen* did not render `SPARSE`, because
`SAVE WINDOW` returned solid green for a sparse window. It was the same bug: the rect had drifted onto the neighbour.
**One bug, not two.** Bug report drafted: `DRAFTS/PNUT-BUG-save-window-wrong-rect.md`.
*Methodological note:* every `SAVE WINDOW`-based read in this campaign is therefore **void**; the tests were rewritten
to use plain `SAVE` throughout. Stephen called this early — *"I would think you'd get window specific content if using
save only even when overlap"* — and he was right, for a better reason than either of us had.

> **ROOT CAUSE (added 2026-07-14) — provenance: PNut-Term-TS team source/binary analysis, NOT our silicon run.**
> `KeySave` feeds the form's `Left/Top/Width/Height` straight into a `BitBlt` from a **desktop DC**, assuming the
> process's window coordinates are physical screen pixels. `PNut_v55.exe` ships with **no application manifest** ⇒
> the process is **DPI-unaware** ⇒ above 100% display scaling Windows virtualizes its coordinate space while the
> framebuffer stays physical. Our own numbers corroborate it: the file is **70×93** — the form's own `Width`/`Height`
> written straight through — against a window measuring **~114** on screen, and `93 × 1.25 = 116`. **Our observations
> above stand unchanged; this explains them.**
> **RETRACTED:** our bug report's original "suggested area to look at" (client-vs-outer-frame rectangle) was **wrong**
> — `Width`/`Height` on a VCL top-level form *are* the outer frame. Corrected in the report before routing.
> **One datum still unexplained:** we observed the wallpaper strip on the **right** edge; the DPI model predicts
> **left**. Open question back to us — Stephen's box is the only one that can settle it (re-run at 100% scaling).
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testQ-doc-claims-battery.spin2`, `…/conflict-testP-sparse-gate.spin2`.

### EF-047 · `SAVE` writes the FRONT buffer — under `UPDATE` mode you capture the STALE previous frame — `CONFIRMED (PNut)`
*KB:* `language/spin2/debug-displays/bitmap.yaml`
*How proven:* `conflict-testQ` Q3 — a BITMAP created with `UPDATE` (buffered). Fill **RED** → `` `UPDATE `` (red is now
the front buffer) → fill **GREEN** but do **not** update → `` `SAVE ``. *Result:* the saved file is **100% RED**. The
live green buffer was not captured. *Date/rig:* 2026-07-14, real P2 (Stephen), PNut v55. *Grounds:* confirms the REF's
front-buffer reading. **Reader consequence:** in buffered mode you must send `` `UPDATE `` *before* `` `SAVE ``, or you
will silently save the previous frame. This is live in ch04, ch05 and ch15 — all of which run buffered.
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testQ-doc-claims-battery.spin2`.

### EF-048 · PLOT `OPACITY 256` WRAPS to 0 — fully TRANSPARENT, the exact inverse of "fully opaque" — `CONFIRMED (PNut)`
*KB:* `language/spin2/debug-displays/plot.yaml`
*How proven:* `conflict-testQ` Q7 — two dots on a black PLOT: left at `OPACITY 255` (the rail), right at `OPACITY 256`.
*Result:* the capture shows **one dot**. The `OPACITY 255` dot is visible; the `OPACITY 256` dot is **absent**. The value
is assigned into a byte with range-checking off, so 256 → **0**. *Date/rig:* 2026-07-14, real P2 (Stephen), PNut v55.
**Reader consequence — a genuinely nasty trap:** a user reaching for "more opaque than 255" types 256, and **everything
they draw afterwards disappears**. The failure looks like "my drawing commands stopped working."
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testQ-doc-claims-battery.spin2`.

### EF-049 · `CLOSE` is UPDATE-FIRST, CLOSE-SECOND — and a bare `SAVE` (no filename) writes nothing — `CONFIRMED (PNut)`
*KB:* `language/spin2/debug-displays/scope_xy.yaml`; `language/spin2/debug-displays/bitmap.yaml`
*How proven:* `conflict-testQ` Q8 + Q1. **Q8:** `` `q8 SAVE 'q8_saved' CLOSE `` — a single message carrying both.
*Result:* **`q8_saved.bmp` was written AND the window closed** (Stephen, visually). So the rest of the message executes
before the close — the `` `Win SAVE 'shot' CLOSE `` idiom is real and usable. **Q1:** a bare `` `SAVE `` with no
filename produced **no file at all**, silently (the rail — a normal `SAVE 'name'` — wrote its file). *Date/rig:*
2026-07-14, real P2 (Stephen), PNut v55. *Grounds:* confirms the REF's `p2com.asm` dispatch reading (EF-045) and the
`KeySave` grammar. **Reader consequence:** the filename is mandatory and must come last; without it nothing is written
and nothing complains.
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testQ-doc-claims-battery.spin2`.

### EF-045 · A bare number in a SCOPE_XY create message HANGS PNut — and pnut-term-ts does NOT share the defect — `CONFIRMED (PNut) / REFUTED (pnut-term-ts)` — a TOOL DIVERGENCE
*KB:* not a KB fact — a PNut v55 tool defect; the KB records intent, not per-version tool bugs
The suspected infinite loop (`SCOPE_XY_Configure`'s `while not NextEnd do` matching neither `NextKey` nor `NextStr`,
so `ptr` never advances) **does not occur in pnut-term-ts**. *How proven:* `conflict-testO-scopexy-parser-hang` — a TERM
**heartbeat** is the instrument, distinguishing "the tool hung" from "the window just didn't open". *Result:* the
heartbeat printed `pre 1…5`, the suspect line `` `SCOPE_XY Bad 128 'A' `` executed, and the heartbeat continued
`post 1…20` → **"NO HANG - parser recovered"**. Moreover the `Bad` window **was created**, at the **default** 256×256
canvas — so the stray number ended (or was skipped in) the config parse rather than hanging it, and the `'A'` label
after it was not applied. *Date/rig:* 2026-07-14, real P2 (Stephen), pnut-term-ts.
**🔴 PNut RESULT (2026-07-14, Stephen, visual): PNut HANGS — frozen at `` `Beat 13 'pre  ' 5 ``.** That is the last
output before the suspect line, i.e. the exact predicted signature. The source-derived hypothesis is **CORRECT for
PNut**: `SCOPE_XY_Configure`'s loop is `while not NextEnd do begin if NextKey then … else if NextStr then … end;` — an
`ele_num` element matches **neither** branch, so `ptr` is never advanced and `NextEnd` never fires. **Infinite loop.**

**This is a genuine TOOL DIVERGENCE, and the poster child for `PNut is ground truth; term-ts mirrors`:**
| tool | result |
|---|---|
| **PNut** | **HANGS** (heartbeat frozen at `pre 5`; the `Bad` window never opens) |
| **pnut-term-ts** | **No hang** — heartbeat ran `post 1…20`; the `Bad` window was even created, at its default 256×256 canvas (the stray number ended the parse rather than hanging it) |

**Why the instrument mattered:** a screenshot could not have answered this — a hung tool writes no file, and "no file"
is indistinguishable from "the window never opened". The **TERM heartbeat** is what separates *hung* from *absent*.

**Trigger is a PLAUSIBLE TYPO, not a contrived input:** `` debug(`SCOPE_XY W 128 'A') `` — a user who meant `SIZE 128`
and dropped the keyword. No error, no diagnostic: the tool simply locks up. **SCOPE and FFT are NOT exposed** (their
configure loops are `while NextKey do`, which merely truncates the parse).

**CLASS-WIDE SWEEP DONE (2026-07-14) — blast radius is exactly ONE window:**
| configure loop | windows | exposed? |
|---|---|---|
| `while NextKey do` | SCOPE, FFT, SPECTRO, PLOT, TERM, BITMAP, MIDI | **No** — a non-key element ends the loop |
| `while not NextEnd do` **+ `if NextNum then Break;`** | **LOGIC** | **No** — explicitly guarded |
| `while not NextEnd do`, **no number guard** | **SCOPE_XY** | 🔴 **YES — hangs** |

LOGIC and SCOPE_XY are the **only** two windows that accept **channel-label strings on the create line**, so they are
the only two that cannot use `while NextKey do` — they must run to end-of-message and dispatch on *key or string*.
`LOGIC_Configure` guards the third case (`if NextNum then Break;   // number not allowed`); **`SCOPE_XY_Configure` is
missing exactly that line.** The fix is one line, and LOGIC already contains it.
*(This also cross-checks **EF-003**: SCOPE uses `while NextKey do`, so a channel-def **string** on its create line ends
the config loop — which is precisely why the SCOPE window is never created.)*

*Consequences:* (1) **ch08 must now carry the warning** — it is a real hazard, and the "write nothing until confirmed"
hold is lifted. (2) **PNut v55 bug report drafted:** `DRAFTS/PNUT-BUG-scope-xy-parser-hang.md` (minimal repro,
mechanism, blast radius, one-line fix) — for Stephen to route to Parallax/Chip.
*Source:* `campaigns/2026-07-debug-conflict-tests/conflict-testO-scopexy-parser-hang.spin2`.

## 2026-08 manual-corrections campaign (P2 Edge, 200 MHz)

<!-- Bench leg 2026-08-14. Probes + logs: campaigns/2026-08-manual-corrections/tests/.
     Authoring source with full evidence grading: that campaign's BENCH-FINDINGS-FOR-AUTHORING.md.
     Grades used below: [M] measured after the DEBUG_COGS fix (EF-057); [M-pre] measured before it —
     trustworthy where the test uses no streamer. Documentary and inferred material from that
     campaign is deliberately NOT carried here; this ledger holds only what our board showed us. -->

### EF-053 · Hub access inside a CORDIC fill or drain loop silently loses results; register-only loops stay clean to FILL=7 — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `application-notes/p2an002-cordic-for-real-work.yaml`
Deep CORDIC pipelining works. What breaks it is **hub I/O inside the fill or drain loop** — and it
fails *silently*: the reader gets wrong numbers, not missing ones. *How proven:*
`test-f263-cordic-pipeline-depth` — four arms issuing `QMUL` and retrieving with `GETQX`, differing
only in where hub access sits, swept FILL 1→7 against single-op `ROTXY` ground truth. **Control that
must fail:** queue-one-then-retrieve **stalled 58 clocks**, exactly the documented `GETQX` maximum
(`2…58`) — the rig was proven able to see the failure mode before any arm was trusted. *Result:* arm
**B** (`RDLONG` inside fill) first wrong at **FILL=2**; arm **C** (`WRLONG` inside drain) at
**FILL=3**; arm **D** (register-only fill *and* drain, hub I/O batched outside) **clean through
FILL=7**; arm **A** (Assembly ch.5 shape — two `RDLONG`s plus `CALL`/`RET` per issue) **15 of 16
results wrong**. Seven runs, fully consistent. *Date/rig:* 2026-08-14, real P2 (Stephen). [M-pre —
streamer-free, so the debug confound does not apply; 7 runs.] *Scope — do not overstate:* this
measures **where** results are lost, not **why**. We did not test every hub operation or cadence, so
state it as the tested shape — keep hub access out of both loops — not as an absolute law about "any
hub access", and do not prescribe a clock-level discipline we did not measure. *Grounds:* F-263;
**refutes** the community report of a ~2-deep result buffer; Chip's fill/steady/drain model stands.
**Two of our own shipped documents violate it:** `P2AN002/examples-library/cordic-pipeline-throughput.spin2`
and Assembly `chapter-05-hardware.md:~100-126`. *Source:* `campaigns/2026-08-manual-corrections/tests/test-f263-cordic-pipeline-depth.spin2`.

### EF-054 · A cog DAC drives with `TT=%01` alone; `P_OE`, `P_CHANNEL` and `P_TT_01` are ONE bit, so composing them with `+` breaks the mode — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml`; `language/spin2/methods/wrpin.yaml`
The Streamer Guide's cog-DAC recipe is **correct** — `TT=%01` drives, and `OUT` is irrelevant to it.
The real defect the sweep exposed is arithmetic: `P_OE`, `P_CHANNEL` and `P_TT_01` are three names for
the **same** bit-field value, so `P_CHANNEL + P_OE` carries `%01 + %01` into `%10` = `P_BITDAC`, a
different mode that does not drive. *How proven:* jumper P0→P1 (continuity verified digitally first);
P0 a cog DAC with `%TT` swept, P1 read by a smart-pin ADC (`P_ADC_1X | P_ADC`, `WXPIN` 12, `RDPIN`).
*Result:* `%00` = 1,408 (no drive) · **`%01` = 6,737 — drives** · `%10` = 1,409 · `%11` = 1,408 ·
`%01` with `OUT=1` = 6,737 (OUT irrelevant) · **`P_CHANNEL + P_OE` via `+` = 1,407 — dead**.
Reproduced three times; an independent replication returned 6,737 / 1,410. *Date/rig:* 2026-08-14,
real P2 (Stephen). [M-pre — streamer-free.] *Grounds:* F-259 — **CONFIRMED-FALSE** for the community
report that the recipe drives nothing (the reporter compared `%01` against `%10`, not with-OE against
without). Class sweep: 281 doc config lines use `|`, exactly **2** use `+`, both in the Streamer Guide
(`streamer-body.md:1238`, `:1306`) and both computing correctly today — a latent trap, not a live bug.
*Source:* `campaigns/2026-08-manual-corrections/tests/test-f260-goertzel.spin2`.

### EF-055 · In `DAC_MODE` with the smart pin off, `TT=%01` switches the DAC's SOURCE — adding `P_OE`/`P_CHANNEL` to a level-driven DAC kills its output — `CONFIRMED`
*KB:* `language/spin2/methods/wrpin.yaml`; `architecture/smart_pins.yaml`
`%TT` is **context-dependent**, keyed on whether the smart pin is on and whether `DAC_MODE`
(`M[12:10]=%101`) is active. With the smart pin off in `DAC_MODE`, `TT=%01` does not "enable output" —
it selects a **cog DAC channel** as the source instead of the pin's own level field. *How proven:* a
`P_DAC_124R_3V` pin driven from its level field, measured before and after adding `P_CHANNEL`.
*Result:* level-driven spread **1,305 of 2,000 samples**; **adding `P_CHANNEL` dropped it to 25.**
*Date/rig:* 2026-08-14, real P2 (Stephen). [M-pre — streamer-free.] *Grounds:* F-264 — the KB's
`architecture/smart_pins.yaml:249-253` carries the four-context table correctly, but
`language/spin2/methods/wrpin.yaml`'s `tt_field` gives one context-free meaning and its
`p_oe_required_for: "All output modes (… DAC …)"` is **wrong for the non-smart-pin DAC**. **This is
the highest-severity class we carry: guidance that, applied in a legitimate context, breaks working
code** — F-245's "add `P_OE`" remedy must never be applied to a cog-DAC configuration.

### EF-056 · DDS/Goertzel works and is sharply frequency-selective; with a discrete `XINIT`/`WAITXFI`/`GETXACC` sequence the reads are RUNNING TOTALS — `CONFIRMED`
*KB:* `language/pasm2/getxacc.yaml`; `architecture/streamer/dds-goertzel.yaml`
The mode detects, and it always did. *How proven:* an independent tone — smart-pin NCO
(`P_NCO_FREQ | P_OE`) on P0 producing a real 1 MHz square wave from cog 0, sharing no NCO with the
detector — read through the jumper on P1 by DDS/Goertzel in a launched cog. **Every row measures its
own ADC bitstream density before its Goertzel run**, so no row can misreport its own input.
*Result:* on-target 1 MHz detector, density 1020/2000 → magnitude **1,059,000**; 2× detuned → 2,575;
0.5× detuned → 286; no tone → 430. Densities identical across the three tone rows, so the only
variable is detector frequency: **selectivity 411:1, 3,700:1, and a 2,460:1 null.** *Date/rig:*
2026-08-14, real P2 (Stephen). [M — taken after the EF-057 fix.] **The protocol, which is the
finding:** with this discrete sequence a *fresh cog's first read equalled the previous cog's last
read* (five times, across `COGINIT`), and *two identical commands returned exactly twice one
command's total*. Absolute reads did not track the input; the difference across one command did.
**So read before the command, read after, and take the difference.** *Explicitly NOT established —
do not assert it:* that the accumulators are never zeroed. That over-reaches from one tested pattern,
and Chip's shipped `XCONT`-loop demo is evidence against it — his per-command reads plot a live
position and do not ramp without bound. Which of `XINIT` vs `XCONT`, the wait, or the cog lifecycle
accounts for the difference is **unknown**. *Grounds:* F-260, F-265 (the ADC pin is **raw** —
`P_ADC_x`, smart-pin mode `%00000`, no DIR). *Source:* `.../tests/test-f260-goertzel-input.spin2`.

### EF-057 · `DEBUG_COGS` defaults to ALL EIGHT cogs, and the debug interrupt corrupts streamer measurements — `CONFIRMED`
*KB:* `architecture/streamer/overview.yaml`; `language/spin2/debug-commands/debug-strategy-guide.yaml`
Debugging with `-d` — the normal way to debug — places the P2's **highest-priority interrupt inside
the cog running your streamer**, by default. *How proven:* not a question we set out to ask; our probe
crashed into the single-step debugger's memory dump. The `CogN INIT …` lines in every log were the
debugger announcing cog starts — direct evidence it was live inside the launched cogs. *Result:* with
the default mask the Goertzel accumulators read **1,000,000–7,000,000 of pure corruption**; setting
**`DEBUG_COGS = %0000_0001`** (report from cog 0 only) stopped the crash, made the launched cogs'
`INIT` lines disappear, and collapsed the accumulators to their true values **in the hundreds**.
**Every streamer measurement taken before this fix was confounded** — which is what the `[M-pre]`
grade on the entries above records. *Date/rig:* 2026-08-14, real P2 (Stephen). [M] *Grounds:* F-266.
`p2kbArchDebugInterrupt` already carries the limitation (*"Debug can disrupt streamer operations"*)
but nothing surfaces it where a streamer author will meet it. *General form worth teaching:* any
hardware sequencer measured under the debugger may be perturbed by it — restrict `DEBUG_COGS` to the
reporting cog when measuring.

### EF-058 · `_RET_ CALL` never returns — it is a plain `CALL`, and execution falls out of the routine — `CONFIRMED (corroborates documented behaviour — see F-273)`
*KB:* `language/pasm2/concepts/conditional_execution.yaml`; `language/pasm2/call.yaml`; `language/pasm2/ret.yaml`
> **REFRAMED 2026-08-16 (F-273). This is NOT a hardware discovery.** Parallax documents the rule in
> two independent primary sources: `_RET_` executes the instruction and returns **only if that
> instruction did not branch** (*P2 Assembly Language Manual* 2022-11-01 condition table p.68; *P2
> Instructions v35 Rev B/C Silicon* row 410 — *"if `<inst>` is not branching then return by popping
> stack[19:0] into PC"*). `CALL` branches, so the return is suppressed **by specification**. This
> test re-observed the spec; our KB had dropped the qualifier, which is the actual defect (F-273).
> **Two corrections to what this entry originally claimed:** the `_RET_` is not "silently
> ineffective" (it behaves exactly as documented), and **"dispatch does not resume" is FALSE** — see
> the corrected reading below.

The idiom **assembles**, so the objection "you cannot combine a CALL with ret" is wrong as stated —
and the reason is documented rather than mysterious: the prefix returns only on a non-branching
instruction. *How proven:* a
**differential** test, not an absolute one — two bytecode handlers doing identical work, differing
only in where the return lives (`$01` = `_ret_ call #helper`; `$04` = `call #helper` / `ret`, the
reference), both in the same cog and the same run. Handlers append tokens to a **trail**, so execution
*order* is readable rather than just a count. The reference arm runs first, so a dispatch failure
reports the idiom untested rather than disproven. **Control that must fail:** a handler deliberately
leaving XBYTE — its trail stopped at the break, exactly as required. *Result:* reference = 5 steps
(`h_plain → h_callret → helper → h_plain → h_halt`, correct); under test = **7 steps**
(`h_plain → h_retcall → helper → h_callret → helper → h_plain → h_halt`) — and **`$04` is not in that
bytecode stream**: `h_callret` ran because control fell into it. **Dispatch was not lost.** The test
stream was `$00 $01 $00 $03`, and all four bytecodes dispatched — steps 6 and 7 are the third and
fourth. The spurious handler ran to completion and **its** `ret` performed the return to `$1FF`, so
the VM finished normally having executed an entire handler it was never told to. **The failure mode
is silent EXTRA EXECUTION, not a hang**, and what runs is whatever the assembler placed after the
routine — so the damage is layout-dependent. The helper reported the pushed return
address as **`$8000_001A`**, and the map places `H_CALLRET` at cog `$01A`, the instruction immediately
after the `_ret_ call`; the reference pushed `$8000_001F`, its own `ret`. **Both forms pushed "next
instruction."** The compiler is not at fault: `_ret_ call #tgt` emits `$0DB00008` with `EEEE=%0000`
(the `_RET_` condition genuinely present) versus `$FDB00004`/`EEEE=%1111` for a plain call.
*Date/rig:* 2026-08-14, real P2 (Stephen). [M-pre — but a differential in one run: a confound acting
on both arms equally cannot manufacture a 7-vs-5 trail difference, and the result is self-consistent
three ways (trail, return address vs map, compiler encoding).] *Grounds:* F-256 — the XBYTE Guide's
`:879` claim and every use of the idiom (`:416`, `:793`, `:1391`, `:1400`); §15.3 needs
**restructuring**, not a patch. *The failure is silent and misleading:* the next handler in cog memory
executes spuriously, which a reader would hunt in their VM logic for days. *Source:*
`.../tests/test-f256-retcall-xbyte.spin2`.

### EF-059 · `adc_pin<<17` in `X_1ADC8_0P_1DAC8_WFBYTE` changes the streamer MODE — the byte-count signature proves it — `CONFIRMED`
*KB:* `architecture/streamer/modes-reference.yaml`; `architecture/streamer/pin-selection.yaml`
That mode's template is `%1111_DDDD_W000_0010`: `D[22:20]` are fixed zeros, **there is no pin field**,
and the ADC channel is selected by `S[1:0]`. So `adc_pin<<17` lands inside `D[19:16]` and the `add`
carries, silently selecting a *different* streamer mode. *How proven:* nothing analog required — the
three candidate modes write 1, 2 and 4 bytes per NCO rollover, so the byte count reads out which mode
the silicon actually ran. A hub buffer pre-filled with a sentinel; the guide's line run verbatim at
three pin values; highest modified byte read back. *Result:* `adc_pin`=0 → `$F082_0400` → **1,024
bytes** (correct, 1-ADC8→WFBYTE); =1 → `$F084_0400` → **2,048** (2-ADC8→WFWORD); =2 → `$F086_0400` →
**4,096** (4-ADC8→WFLONG); corrected form → 1,024. Reproduced four times, hitting the a-priori
prediction exactly. *Date/rig:* 2026-08-14, real P2 (Stephen). [M-pre — this one *does* use the
streamer, so the grade is honest; but debug interference produces jitter and dropped samples and
cannot convert one byte per rollover into *exactly* two or *exactly* four — the write width is set by
the mode field. A confirming run is cheap insurance rather than an open question.] *Grounds:* F-260
sibling at `streamer-body.md:607` — the line is correct **only** for `adc_pin = 0` and never selects
the channel at all. *The defect is invisible in testing:* the capture "works", the buffer fills, and
the data is simply the wrong shape.

### EF-060 · Inside a Spin2 object, `##hubsymbol` in a `DAT` block resolves against `$400`, not the object's load address — `CONFIRMED`
*KB:* `language/spin2/integration/spin2-pasm2-integration.yaml`
A PASM fragment that is correct in a standalone file reads **interpreter memory** when pasted into a
Spin2 object. *How proven:* surfaced while getting the EF-058 rig working — compare the address Spin2
reports for a `DAT` symbol against the one PASM sees via `##`. *Result:* `@disp` = **`$1AF9`** from
Spin2 versus `##disp` = **`$0651`** from PASM — differing by **5,288 bytes**; the `##` form returned
garbage. In a **standalone PASM** file the precondition holds and `##hubsym` is correct. *Date/rig:*
2026-08-14, real P2 (Stephen). [M-pre — streamer-free.] *Grounds:* no F-number yet; this bites anyone
who copies a PASM fragment out of a guide into a Spin2 object, which is how most P2 code is written,
and our guides present standalone-PASM fragments without saying so. *Workaround:* pass hub addresses
in from Spin2 with `@`, or use PTRA.

---

### EF-062 · Streamer digital pin output through `X_PINS_ON` **requires `DIRH`** — the streamer feeds the pin's output STATE, not its output ENABLE — `CONFIRMED`
*KB:* `architecture/streamer/pin-selection.yaml`; `architecture/streamer/pin-capture.yaml`
`X_PINS_ON` (`D[23]=1`) enables the streamer's contribution to the pin's **OUT** side; the pin still
does not drive until **DIR** is high. *How proven:* one streamer command, run twice, differing only
in whether the pin was enabled first — and the DIR-high leg started from `OUT`=0, so a pass proves
the streamer overrode `OUT` rather than the `OUT` bit doing the work. Bracketed by a plain-drive
control (no streamer at all) and by a digital continuity check on the jumper. *Result:* `D1` plain
pin drive **8 of 8** · `D2` streamer with DIR low **4 of 8** · `D3` same command with `DIRH`
**8 of 8**. The `4 of 8` is a *constant* readback scored against an alternating expectation — an
undriven pin, not a partly-working one. *Date/rig:* 2026-08-20, real P2 (Stephen); jumper P0→P1,
continuity certified digitally first (both legs, with a defined open-circuit answer — see EF-063's
rig note). [M — **caveat retired 2026-08-20 by VO-J-004**, which ran this identical measurement
twice in one program: leg A in cog 0 with the debug interrupt live, leg B in a launched debug-free
cog. Every digital count matched exactly (`D1` 8/8 & 8/8, `D2` 4/8 & 4/8, `D3` 8/8 & 8/8) and the
analog legs agreed in verdict. The debug interrupt did not change any answer here, and this is also
the confirming second run — no longer single-run.] *Grounds:* **F-308** — corrects the Streamer
Guide's §11.0 callout at `streamer-body.md:834`, *"Ordinary pin output through `X_PINS_ON` drives the
pin bus directly and requires no `WRPIN` and no `DIRH`"*, and the note repeating it at
`P2KB-CORRECTION-FINDINGS.md:251`. **The "no `WRPIN`" half is correct and stands** — digital output
needs no smart-pin mode, no DAC mode, no COGID, no channel. Only "no `DIRH`" is wrong. This matches
the Silicon Doc v35 read straight: streamer pin data is OR'd *"with {OUTB, OUTA} to produce the final
64 pin output states"*, while *"an I/O pin's output enable is controlled by its DIR bit"*. The
prediction was recorded in the program before the run, with the falsifying outcome named — the bench
was free to reverse F-308 and did not. *Source:*
`campaigns/2026-08-manual-corrections/tests/test-f272-streamer-dac-tt.spin2`.

### EF-063 · A **streamer-fed** DAC needs `%TT = %01` (`P_CHANNEL`); at `%TT = %00` the pin ignores the streamer and holds its own level field — `CONFIRMED`
*KB:* `architecture/streamer/dac-routing.yaml`; `architecture/streamer/dds-goertzel.yaml`
Closes the one arm EF-054 and EF-055 did not cover: both are graded `[M-pre — streamer-free]`, having
swept `%TT` with the streamer uninvolved. *How proven:* a DAC on P0 jumpered to a smart-pin ADC on
P1, driven full-scale then zero-scale, reading the HI−LO spread; the same routing
(`X_DACS_X_X_X_0`) and the same streamer immediate at both `%TT` values, against a level-driven
control that uses no streamer at all. *Result:* control `C` (level-driven DAC, `TT=%00`) spread
**5,331** · `T0` streamer-fed at `TT=%00` spread **1** · `T1` streamer-fed with `P_CHANNEL` spread
**5,330**. `T1` tracks the control to within one count; `T0` is flat. *Mechanistically consistent
with EF-055*, which found `TT=%01` switches the DAC's **source**: at `%00` the pin takes its own
`M[7:0]` level (here the COGID, so a constant), and only at `%01` does it take the cog DAC channel
the streamer is feeding. *Date/rig:* 2026-08-20, real P2 (Stephen). [M — **confirmed twice**; see EF-062's
grade note. VO-J-004's second run read `C` 5,330 / `T0` 1 / `T1` 5,328 in cog 0 and `C` 5,331 /
`T0` 1 / `T1` 5,331 in a debug-free cog — same verdict both ways, and matching the first run's
5,331 / 1 / 5,330.] *Rig note worth keeping:* the jumper is certified **digitally, both legs, before
anything analog** — the far pin holds the net through a 15 kΩ drive while the near pin drives it
hard, so an open circuit reads the *opposite* value instead of an undefined float (a released P2 pin
holds its last state on pin capacitance long enough to read back as a false pass). *Grounds:*
**F-272**, which reached the same answer from documentary sources and is already `RESOLVED`; this is
the empirical seal, not a change of answer. *Source:*
`campaigns/2026-08-manual-corrections/tests/test-f272-streamer-dac-tt.spin2`.

### EF-064 · Streamer pin placement is **mode-dependent**, and the `DIRx/DRVx` pin-span form works as documented — `CONFIRMED`
*KB:* `architecture/streamer/pin-selection.yaml`
Two facts one probe settled. (a) A **1-pin** mode reaches **any** pin: `X_IMM_32X1_1DAC1` at pin 20
drove P20 and nothing else, so its pin field spans `D[22:17]`. An **8-pin** mode takes a **window**:
`X_IMM_4X8_1DAC8` at base 16 drove exactly P16–P23, its group coming from `D[22:20]` in 8-pin steps,
with `D[19:17]` serving as DAC-configuration rather than pin bits. (b) `DRVH` over a pin span —
`#(count-1)<<6 + base`, the `+D[10:6]` form — drove exactly P16–P23 and nothing adjacent.
*How proven:* a **canvas** — P8..P31 held at a 15 kΩ low with `DIR` high, so an undriven pin reads 0
for a stated reason instead of floating, while any driven pin overpowers the pull and reads 1; the
readback is then a map of which pins were driven. Every canvas pin was certified free *weakly*
before anything drove hard. The no-streamer span test is the control the streamer tests depend on
and cannot prove for themselves. *Result:* canvas `$0000_0000` (all 24 pins free) · span `$0000_FF00`
· 8-pin mode base 16 `$0000_FF00` · 1-pin mode pin 20 `$0000_1000`. Masks are `pinread(P8..P31)`,
bit 0 = P8. *Date/rig:* 2026-08-20, real P2 (Stephen). [M — measured in a launched debug-free cog.]
*Grounds:* **confirms the Streamer Guide's Chapter 12 as written** — §12.1 (group field `D[22:20]`)
and §12.2 (sub-pin `D[19:17]`, and its statement that as the pin count rises those bits become
DAC-config bits) are correct and now empirically backed. It also dissolves an apparent conflict
between the Silicon Doc's *"%ppp in D[22:20] … in 8-pin increments"* and the manual's `pin<<17`
idiom: they never disagreed, the field is mode-dependent. *Source:*
`campaigns/2026-08-manual-corrections/tests/test-f308-cog-and-pingroup.spin2`.

### EF-065 · Composing an **unaligned** pin base with `+` in a multi-pin streamer mode silently selects a **different mode at a different pin group** — `CONFIRMED`
*KB:* `architecture/streamer/pin-selection.yaml`; `architecture/streamer/modes-reference.yaml`
`X_IMM_4X8_1DAC8 + X_PINS_ON + 20<<17` assembles to `$60B6_FFFF`, not the intended
`$60AE_FFFF`: `20<<17` sets bit 19, `D[19:16]` already holds the mode template `%1110`, and the `+`
**carries** — leaving `D[19:16] = %0110` (`X_IMM_4X8_4DAC2`, a different mode) and `D[22:20] = %011`
(the P24–P31 window, not P16–P23). *How proven:* run it against the EF-064 canvas and read which
pins moved. *Result:* **`$00FF_0000` — P24..P31**, exactly the predicted wrong answer; the aligned
control drove P16–P23 in the same run. *Date/rig:* 2026-08-20, real P2 (Stephen). [M]
*The `|` form fails differently and worse:* `| 20<<17` sets a bit the template already sets, so the
word comes out **byte-identical** to base 16 — an unaligned base composed with `|` does not carry,
it silently *vanishes*. Neither form errors, and the compiler cannot see either. **This was caught
by reading the assembled constant out of the compiler listing before the run, not by the bench** —
the first draft of the test would have compared two identical command words and called it a result.
*Grounds:* **F-309** — the Streamer Guide's §12.0 caution covered the fewer-than-8-pin modes and
DDS/Goertzel but stopped short of **8 pins and wider**, where `D[19:17]` holds no pin bits at all and
the operand must therefore be a multiple of 8. Extended 2026-08-20. **The book's `pin` naming is
correct and was not changed** — §12.0 explains that `pin<<17` splits a plain pin number into
`pin>>3` (group) and `pin&7` (sub-pin), which is exactly what those fields expect. This is
**EF-059's failure in a second mode family** — there `adc_pin<<17` changed the mode of
`X_1ADC8_0P_1DAC8_WFBYTE` and the defect was invisible in testing because the capture still "worked".
*Source:* `campaigns/2026-08-manual-corrections/tests/test-f308-cog-and-pingroup.spin2`.

---

## P2 errata predictions (silicon — 2026-09 campaign, VO-J-007..011)

Five predicted silicon defects from an HDL-reading study, each decided by a test written from the
prediction alone and run on real P2 silicon. **All five held.** Two had been published by the vendor
(EF-066, EF-067) and are grounded on silicon here for the first time; **three had never been observed
on a part** (EF-068, EF-069, EF-070). Every test measures in a launched PASM cog with the debugger
kept out of it (`DEBUG_COGS = %0000_0001`, EF-057), gates its verdict on in-run controls, and fixed
both outcomes in the program before the run. Each verdict below was re-derived from the raw log
lines, not taken from the program's own `VERDICT` line. *Rig for all five:* bare P2 board, 200 MHz,
`pnut-ts` 1.55.8 `-d`, RAM download with reset, 2026-09-24 (Stephen). **Run twice**, from two builds
(as authored, then style-conformed with identical measuring engines): every measured value matched.
Each is N=1 real silicon; all five are structural yes/no behaviours, so one part is dispositive.
Campaign: `campaigns/2026-09-p2-errata-predictions/`.

### EF-066 · An `ALTx` with an immediate `#S` between `AUGS` and its target is itself augmented, and the target still gets the augment — `CONFIRMED`
*KB:* `language/pasm2/augs.yaml`
The pending `AUGS` value fills bits 31:9 of the intervening `ALTx`'s own `S` and is **not** cancelled,
so the intended target receives it as well. **Where the damage lands:** an `ALTx` takes its base from
`S[8:0]` and its auto-increment from `S[17:9]`. The augment leaves `S[8:0]` alone, so the substituted
register is the one aimed at. What changes is the **auto-increment**, now taken from the `AUGS` value,
which silently moves the `ALTx`'s D register. *How proven:* `test-o1-altx-imm-s-steals-augs` —
`AUGS #$3C5C0A55` (`S[17:9]` = 5) then an immediate-`S` `ALTx` then `MOV 0-0,#$55`, against a
sentinel-filled register window; three passes in fresh cogs. *Result:* **A6** `ALTD idx,#0` →
`win[8]=$3C5C_0A55 dIdx=5` · **A7** `ALTR idx,#3` → `win[11]=$3C5C_0A55 dIdx=5`. Controls exact:
bare `MOV` `$0000_0055`; `AUGS`+`MOV` `$3C5C_0A55`; `ALTD` with a register `S` of `$A00` → `dIdx=5`
(the same auto-increment path, driven deliberately). **Workaround proven:** a register `S` on the
`ALTx` (**A5**) → `win[12]=$3C5C_0A55 dIdx=0`. **`AUGD` survives an intervening immediate-`S`
`ALTx`:** `AUGD` / `ALTS idxs,#0` / `WRLONG #$13C` wrote `$1357_9B3C` with `idxs` unchanged
(`$61`→`$61`). An `ALTx` has no immediate-`D` form, so it cannot consume a pending `AUGD`. One `ALTx`
variant was tested for this half. All 3 passes bit-identical. *Grounds:* `pasm2/augs.yaml`
`intervening_altx_immediate_s_consumes_augs` — the erratum, its workaround, where the effect lands, and
the `AUGD` half of its `scope_note`. *Source:* `…/tests/test-o1-altx-imm-s-steals-augs.spin2`.

### EF-067 · `SETQ`/`SETQ2` then `ALTD` then a block `RDLONG`/`WRLONG` with a `PTRx` update: the whole block moves, but `PTRx` takes the ordinary expression's step — `CONFIRMED`
*KB:* `language/pasm2/setq.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`
The block transfer is unaffected — every long lands at the `ALTD`-redirected destination — but the
pointer update ignores the block size and applies the **plain `PTRx` expression's own step**. That is
+4 for `ptra++`, but **+12 for `ptra++[3]`**: the step is not "one long", it is whatever the
expression would do without `SETQ`. *How proven:* `test-o17-setq-altd-block-ptr-delta` — 15 arms ×
4 interleaved rounds; destination and a trap region pre-filled with `$5E5E_5E5E`; source long *k* =
`$A5A0_0000+k`. *Result (every round identical; trap region untouched in every arm):*

| Arm | Control Δ (no `ALTD`) | Hazard Δ (with `ALTD`) | Data |
|---|---|---|---|
| `setq #3` + `rdlong …, ptra++` | +16 | **+4** | 4/4 at the `ALTD` destination |
| `setq #7` + `rdlong …, ptra++` | +32 | **+4** | 8/8 |
| `setq #3` + `rdlong …, ptra++[3]` | +16 | **+12** | 4/4 |
| `setq #3` + `rdlong …, ptrb++` | +16 | **+4** | 4/4 |
| `setq #3` + `wrlong …, ptra++` | +16 | **+4** | 4/4 |
| `setq2 #3` + `rdlong` (LUT) `…, ptra++` | +16 | **+4** | 4/4 |

Controls also exact: plain `rdlong ptra++` +4, `ALTD` alone +4, plain `ptra++[3]` +12. **Workaround
proven:** keep `SETQ` adjacent to the transfer (the control column). Only `ALTD` was tested as the
intervening instruction; `AUGS`/`AUGD` and the other `ALTx` are named by the vendor, not tested here.
*Grounds:* `pasm2/setq.yaml` `block_transfer_ptrx_delta` (its "+4 for one long" is only the `[1]`
case), `concepts/setq_block_ops.yaml`, `pasm2/augs.yaml`; the Assembly Reference's Appendix J.
*Source:* `…/tests/test-o17-setq-altd-block-ptr-delta.spin2`.

### EF-068 · `GETCT WC` in a group of four cogs that had no running cog when the low `CT` long wrapped returns a **stale upper long** — `CONFIRMED` (new; not in any vendor source)
*KB:* `language/pasm2/getct.yaml`
Cogs 0–3 and 4–7 each read their own copy of the 64-bit counter. A group's copy of the **upper** long
advances only at a wrap of the lower long **while at least one cog of that group is running**; the
lower long is always current. A cog started in a group that missed wraps reads an upper long **behind
by one per missed wrap**, until its group runs through the next wrap. From reset only cog 0 runs, so a
program whose first cog in 4–7 starts after the first wrap (2³² clocks — **21.5 s at 200 MHz**) gets a
wrong 64-bit time from that cog. *How proven:* `test-o18-getct-upper-stale-runA` / `-runB` — cog 0
brackets each sampler read with its own `GETCT WC`/`GETCT` pair (10 valid pairs per reading, all lower
longs between `$1000_0000` and `$F000_0000`); D = cog 0's upper long minus the sampler's. *Result:*
**Run A** (cog 4 first started after wrap 1): **D = 1** at hi=1, early and late (sampler reads
`$0000_0000_$1020_D8B3` beside cog 0's `$0000_0001_…`, lower long current); **D = 0** at hi=2 (its
group ran through the wrap); cog 4 then stopped and restarted after two missed wraps → **D = 2**
(sampler `$0000_0002_…` beside `$0000_0004_…`). **Run B** (cog 4 running from the start — the
workaround): **D = 0** at hi=0, 1 and 2. **Control:** cog 1 (group 0) **D = 0** in every reading of
both runs; running-cog mask and lower-long bracket held throughout. **Workaround proven:** keep a cog
of each group in use running from before the first wrap. *Grounds:* `pasm2/getct.yaml` — a new
`silicon_errata` entry. *Source:* `…/tests/test-o18-getct-upper-stale-runA.spin2`, `…-runB.spin2`.

### EF-069 · `GETXACC` does not clear the Goertzel accumulators unless the streamer is running in Goertzel mode; mid-burst, it neither drops nor double-counts a term — `CONFIRMED` (new; contradicts `getxacc.yaml`)
*KB:* `language/pasm2/getxacc.yaml`; `architecture/streamer/dds-goertzel.yaml`
**Idle, or in any other streamer mode, `GETXACC` clears nothing:** it returns the live accumulator and
leaves it as it was, so repeated reads — including across a new non-Goertzel streamer command — return
the same value, and the accumulator keeps growing from burst to burst. **During a Goertzel burst** the
clear does act, and exactly partitions the burst: the read plus the next read sum to what one unread
burst gives. *How proven:* `test-so80-getxacc-clear-gating` — one engine cog drives P3 low (no jumper),
every LUT long `$173D_0000` so each active clock adds C = ±61 (sine ±23); 8 reps, each from a
measured baseline B. *Result:* **Half A** — `GETXACC` idle (G1), as the next instruction after
`XINIT` of a non-Goertzel mode `$4000_0400` (G2), ~100 clocks into it (G2L), and after it (G3):
**50 of 50 reads equal B bit-for-bit** (e.g. rep 0: B = G1 = G2 = G2L = G3 = 488). B itself grows
across reps (488 → 14,335) with no clear between them. **Half B** — rep 0: unread 256-clock burst
dA = 15,555 = **255 × 61**; with one read inside, R1 − P = 1,769 = **29 × 61**, then R2 = 13,786 =
**226 × 61**; 29 + 226 = 255, so **dd = 0**. All 8 reps dd = 0 as the read point moved from clock 29
to 189 (k1 = waitx − 1 every time). Controls: CAL sign flips with P3 (+3,843 / −3,843 = ±63 × 61),
LUT, streamer-finished flag and P3 level all held. *Grounds:* **`pasm2/getxacc.yaml` is wrong** where
it says `GETXACC` captures into holding registers and **clears** them and that values hold "until a new
streamer command executes" — idle reads never clear, and a new streamer command does not reset the
value either. Its read-before-and-after, take-the-difference rule is exactly what this behaviour
requires. *Source:* `…/tests/test-so80-getxacc-clear-gating.spin2`.

### EF-070 · The Goertzel accumulators trail their term by one active clock: a burst's last term lands in the **next** Goertzel burst — `CONFIRMED` (new)
*KB:* `language/pasm2/getxacc.yaml`; `architecture/streamer/dds-goertzel.yaml`
A reading taken after a burst of N clocks holds **N − 1** terms; the last one waits in an internal
register no instruction reads, and is added on the first active clock of the next Goertzel burst.
Waiting does not deliver it. **Workaround proven:** follow each burst with a short zero-term burst
(same mode, input enables `imm[15:12]` clear) before reading — the reading then holds all N terms and
nothing spills into the next burst. *How proven:* `test-so84-goertzel-last-term-lag` — P3 driven by
the engine cog, every LUT long `$2513_0000` (C = ±19, sine ±37); N = 64 and 65, P3 low and high,
4 reps each = 16 sequences. *Result:* every sequence reads **d1 = (N−1)·C** after the burst (N=64,
C=−19: −1,197), **R1b − R1 = 0** 1,000 clocks later, and **d2 = C** after the zero burst (−19); the
carry arm reads (N−1)C, then **N·C** (carrying the stranded term), then C. 16 of 16; sign flips with
P3; the sine channel shows the same pattern with |C| = 37. Controls: measured C = −19 ×4 / +19 ×4,
every delta a whole multiple of 19, zero-after-zero moves 0. *Grounds:* `pasm2/getxacc.yaml` — a new
`silicon_errata` entry. *Source:* `…/tests/test-so84-goertzel-last-term-lag.spin2`.

---

## P2 errata — second bench session (silicon, 2026-09-25, VO-J-012..014)

Three tests built after the first five: the `RDFAST`/`WRFAST` readiness boundary (VO-J-012), Chip
Gracey's Goertzel SINC2 iteration-count report (VO-J-013), and the study's sixth prediction, the
DAC-mode ADC enable (VO-J-014). Same house rig as EF-066..070: measurement in a launched PASM cog,
`DEBUG_COGS = %0000_0001` (EF-057), verdicts gated on in-run controls, outcomes fixed in the program
before the run, every verdict **re-derived here from the raw log lines**. *Rig:* **Rev C** P2 on
Stephen's bench board (free pins P0–P7, P32–P47 only), 200 MHz, `pnut-ts` 1.55.8 `-d`, RAM download
with reset, 2026-09-25. **Run twice, same builds** (21:40 and 21:49 local log stamps): RDFAST's 1,496
report lines are identical; SO9 is identical except the running ADC's C2 toggle counts; SINC2 is
identical in every arm except the two deliberately jittered arms (JIT-S1/S2) and the verdict lines
quoting them. Campaign: `campaigns/2026-09-p2-errata-predictions/`.

### EF-071 · In a DAC smart-pin mode, `OUT` does not switch the ADC while `TT` bit 0 is clear — `CONFIRMED` (new; contradicts the published `%TT` table)
*KB:* `architecture/smart_pins.yaml`; `language/spin2/methods/wrpin.yaml`; `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml`; `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml`; `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml`
The P2 Documentation's `%TT` table (`p2-documentation.txt:7652-7657`) publishes, for every smart mode,
"x0 = output disabled, regardless of DIR", and for the DAC smart modes (`%SSSSS` = `%00001..%00011`)
"0x = OUT enables ADC in DAC_MODE". On silicon, with `TT` = `%00` raising `OUT` runs **nothing**: the
pin's read state stays exactly as with `OUT` low. With `TT` = `%01` (output enabled), `OUT` runs the
ADC, and the fast DAC drives the pin while it does. *How proven:* `test-so9-dac-mode-adc-enable` — P4
in DAC-noise mode (`$0014_0002` TT=`%00` / `$0014_0042` TT=`%01`), P5 configured `$7000_0000` (A input
= relative −1 pin, DIR low) so P4's read state is `INA` bit 5; one sample = 4,096 `INA` reads counting
bit 5; four conditions × 5 rounds. *Result (run 1 / run 2):* **C1** TT=`%01` OUT low: 0 every sample ·
**C2** TT=`%01` OUT high: 1,963–2,093 / 1,958–2,017 (the ADC's decisions toggling) · **C3** TT=`%00`
OUT low: 0 · **C4** TT=`%00` OUT high: **0 every sample**. C2 separates from C1 (the reading sees the
ADC); C4 does not separate from C3 and does separate from C2 — the pre-registered CONFIRMED pattern,
both runs. Controls: the P4→P5 plain-pin path read 4,096 high / 0 low before and after the rounds; all
three words decoded to the published fields and equal their Spin2 symbol compositions.
**Workaround proven:** set `TT` bit 0 and accept the fast DAC driving the pin (C2). Of the `TT`
settings, only `%00` and `%01` were tested; the `OTHER`-enable forms (`TT` = `%1x`) were not. *Also measured:* with the ADC off (C1, C3) the
read state is 0 in every sample. **Classification: silicon erratum** (a published statement
contradicted on silicon) → **P2 Errata E6**. *Grounds:* the KB's smart-pin `%TT` coverage needs a
`silicon_errata` entry (to register). *Source:* `…/tests/test-so9-dac-mode-adc-enable.spin2`.

### EF-072 · Chip Gracey's Goertzel SINC2 corruption reproduces value for value from the accumulator structure (SINC2's running first stage across unequal windows); his two workarounds hold — `CONFIRMED` (heading and classification corrected 2026-09-26: see *Correction* below)
*KB:* `language/pasm2/getxacc.yaml`
Chip's 2024-12-16 report (`ingestion/external-inputs/forum-threads/ProblemGoertzelSINC2mode/INGEST.md`):
in SINC2 mode a non-power-of-two iteration count makes `GETXACC` "off by one double integration",
corrupting that sample and the next. Measured, and **explained value for value** by EF-070's carry:
the term held on a window's last clock is added on the next window's first, and in SINC2 that held
value is the first-stage integral J, so a window one clock longer or shorter than usual moves J
between two adjacent samples. *How proven:* `test-goertzel-sinc2-iteration-count` — P3 driven as the
Goertzel input (constant term C_X = ±1, C_Y = ±3 by P3 level), 14 arms of XCONT/XZERO streams with
power-of-two, non-power-of-two (2^23±64), 1 MHz (100 cycles) and 25,000-cycle windows, SINC1 and
SINC2 twins, and a `WAITX #1 WC` read-jitter pair. *Result:* **Q1** power-of-two SINC2: 0 of 1,020
samples off; non-power-of-two: every odd-length window corrupts that sample and the next, then clean
— NPS-S2 30 outliers in 15 pairs, NPL-S2 30 in 15, CHP-S2 12 in 6 (max |e| 1,968,115 / 1,966,097 /
36,619,996); no outlier without a window change, no window change without an outlier. **Q2** SINC1:
every sample = C × (clocks in its window); an odd window is off by exactly one term. **Q3** one clock
of read jitter: SINC2 75 % of samples off by ≥ 1,000 terms (max 4,124,674 / 4,149,250), SINC1 off by
at most one term — Chip's "huge noise" reproduced. **Q4** XZERO kept one window length and an
unchanging SINC2 sample at 10.24 µs, 100 µs and 25 ms windows, where the XCONT twins varied and
corrupted. **Q5 mechanism:** the carry model, J fitted once at k = 3 and then predicted from measured
window lengths alone, equals **every** sample — all 829 / 834 outliers and every clean sample — in
the four decisive arms. Worked pair (NPS-S2, k = 65/66): a 2,047-clock window gives e = −133,121 then
+131,073, sum −2,048, exactly the model. Controls: LUT readback 0 of 512 differ; CAL C sign flips
with P3 and C_Y = 3·C_X; the power-of-two loop locked at 2,048 clocks per window, g = 0.
**Classification:** not a new erratum. Chip's workarounds hold: a power-of-two iteration count, or XZERO.
**Correction (2026-09-26):** this entry first classified the corruption as "EF-070 (E5) seen in SINC2".
The rig's own model section (`test-goertzel-sinc2-iteration-count.spin2` header, "What the one-clock lag
itself contributes cannot be isolated in a continuous stream: it shifts every J by one C, which the fit
absorbs") does not support that: the same corrupted pairs follow from SINC2's first-stage running
integral crossing reading windows of unequal length, with or without the lag. And the behaviour is
**published** — the P2 Documentation's *NOTE ABOUT GOERTZEL SINC2 MODE (2024.12.16)*
(`silicon-doc-text.txt:1703-1704`) states that a varying iteration count "will corrupt the current and
next samples". Documented behaviour, confirmed on silicon: **not an erratum, and not part of E5**. P2
Errata E5 carries it only as a scope note (its SINC1 fix does not cover SINC2). Where it belongs, if
anywhere beyond the P2 Documentation: P2 Anti-Patterns.
**Scope note (study reading, untested):** in SINC2 the E5 zero-burst workaround does not flush the
first stage. *Grounds:* `pasm2/getxacc.yaml` `sinc2_constraint` (F-469 already open on its citation)
— now also its mechanism, citing this entry. *Source:*
`…/tests/test-goertzel-sinc2-iteration-count.spin2`.

### EF-073 · `RDFAST` readiness: a blocking `RDFAST` keeps its promise; a no-wait `RDFAST` needs 8–15 clocks, and a read before that returns zero — `CONFIRMED` (blocking) / measured (no-wait)
*KB:* `language/pasm2/rdfast.yaml`
The P2 Documentation promises a **blocking** `RDFAST` (`D[31]` = 0) "will additionally wait until the
FIFO has begun receiving hub data, so that it can start being used in the next instruction"; for
**no-wait** (`D[31]` = 1) "your code must allow a sufficient number of clocks before any attempt is
made to read or write FIFO data" — a requirement with no number and no stated consequence.
*How proven:* `test-rdfast-wrfast-readiness-boundary` — every arm swept over all 8 hub slices × 8
phases (a whole egg-beater rotation, confirmed: 8 distinct `RDFAST` durations per slice) × 16 trials,
no-wait distances 2..44 clocks; six gating controls (clock arithmetic, `RDLONG` pattern, stale
priming, late no-wait read, blocking and late `WRFAST`) all correct in every trial.
*Result:* **Blocking read — the promise holds:** 3,072 of 3,072 next-instruction reads (`RFLONG`,
`RFWORD`, `RFBYTE`) returned the new first datum with consistent C/Z; `RDFAST` took **10–17 clocks**,
exactly the v35 instruction table. **No-wait read — the boundary:** the first all-correct distance is
8..15 clocks depending on hub alignment, the same range in every slice; **safe from 15 clocks** (=
`WAITX #11` after the no-wait `RDFAST`); no non-monotonic cell. **A read too early returns ZERO** —
all 8,704 wrong reads of 43,008, never stale data (the rig had predicted stale and pre-listed zero as
refuting that detail), with C/Z consistent with the zero and no stall. **No-wait write:** **no unsafe
distance observed** — 0 of 43,008 writes dropped, skipped or wrong from 2 clocks on, every slice.
**Re-arming (E_RENW):** a second no-wait `RDFAST` issued while the first is still arming wins — the
new data read in 43,008 of 43,008. **Classification:** the no-wait hazard is an **anti-pattern**
(documented requirement, undocumented number and consequence) → **P2 Anti-Patterns**, with the
measured 15-clock rule. Chip's mitigation ("allow enough clock cycles", SOURCE-ERRATA E-015) now has
its number. *Grounds:* `pasm2/rdfast.yaml` — the measured no-wait boundary and the zero read.
*Source:* `…/tests/test-rdfast-wrfast-readiness-boundary.spin2`.

### EF-074 · A blocking `RDFAST` issued while a no-wait `RDFAST` is still arming can skip its wait, and the next read returns zero — `CONFIRMED` (new; breaks the blocking promise)
*KB:* `language/pasm2/rdfast.yaml`
The same test's E_REBLK arm: `rdfast $8000_0000,mid` (no-wait) · `waitx` gap · `rdfast #0,new`
(**blocking**) · `rflong` in the next instruction. The blocking promise quoted in EF-073 is unqualified.
*Result (identical in both runs):* in each of the 64 slice × phase cells, **exactly one gap fails, in
all 16 trials**, and at that gap the blocking `RDFAST` takes **2 clocks** — it does not wait — and the
next `RFLONG` returns **`$0000_0000`** (never the first `RDFAST`'s data, never stale). 1,024 of 43,008
reads. The failing gap moves with hub phase and falls on each of 8..15 clocks exactly eight times — the
same 8..15-clock window as EF-073's no-wait arming boundary: the blocking `RDFAST` is fooled when it is
issued at the moment the earlier no-wait fill begins arriving. On either side of the failing gap it
waits as usual (in slice 0, start 0: 12, 11… one clock earlier and the full 17 one clock later; the
value one clock later varies with alignment — slice 1, start 0 waits 10, log line 1369; corrected
2026-09-26, the earlier wording generalised slice 0). Every other gap, 41,984 reads, correct. Gated on the same six
controls as EF-073. **Classification: silicon erratum** (the published blocking promise is broken
on silicon) → **P2 Errata E7**, pending the chapter's own reproducer. This is plausibly the bug Chip
Gracey confirmed without explaining (SOURCE-ERRATA E-015: "Yes, but I can't explain it well").
**Workaround measured in this arm:** issue the blocking `RDFAST` more than 15 clocks after the no-wait
one — every gap from 16 to 44 clocks read correctly in every cell. *Not tested:* the `WRFAST` twin of
this arrangement; any other fix (e.g. making the earlier `RDFAST` blocking). *Grounds:* `pasm2/rdfast.yaml` — a `silicon_errata`
entry. *Source:* `…/tests/test-rdfast-wrfast-readiness-boundary.spin2`.

---

## P2 errata — workaround tests (silicon, 2026-09-26)

Three tests that each run, **byte for byte**, the drop-in workaround P2 Errata v0.2.0 prints (a
*workaround*, never a *fix*: the defect stays and code steps around it — Stephen, 2026-09-26) (between marker
comments in the rig), and reproduce the erratum in the **same run** as a positive control — a rig that
cannot see the defect prints `RIG FAIL`, never a verdict. Same house rig as EF-066..074; same bench
board (free pins P0–P7, P32–P47 only), 200 MHz, `pnut-ts` 1.55.8 `-d`, RAM download with reset,
2026-09-26 (Stephen), **run once each**; each downloaded `.bin` size equals the rig compiled here.
Every verdict **re-derived from the raw log lines**. Structural yes/no behaviours on one part, as
EF-066..070. Campaign: `campaigns/2026-09-p2-errata-predictions/` (tests 9–11).

### EF-075 · E3's workaround holds: a keeper cog started in cog 7 as the first line of `main()` keeps cogs 4–7 reading the current 64-bit counter across wraps — `CONFIRMED`
*KB:* `language/pasm2/getct.yaml`
*How proven:* `e3-fix-keeper-cog-test` — the drop-in (`KEEPER_COG = 7`, a `jmp #keeper` loop,
`coginit(KEEPER_COG, @keeper, 0)` as the first line of `main()`) at boot, then samplers started and
stopped in cogs 4, 5, 6 around it; each reading = 10 bracketed `GETCT WC`/`GETCT` pairs against cog 0;
cog 1 is the group-0 control. *Result (log `debug_260926-015546`):* boot upper long `$0000_0000`,
running cogs `%10000001` (cog 0 + keeper) (l.22). Keeper alone in 4–7: hi=0 cog 4 **D = 0** (l.35);
after wrap 1 cog 5 **D = 0** (l.75), cog 6 late **D = 0** (l.111); after wrap 2 cog 4 **D = 0**
(l.138), cog 5 late **D = 0** (l.174); every reading 10 of 10 valid pairs. **Positive control:** keeper
stopped at `$0000_0002_$E088_2186` (l.186), wrap 3 missed → cog 6 **D = 1** (l.201) — the erratum,
reproduced in the same run. Controls: cog 1 **D = 0** in all six readings; running-cog mask
`%10000011` on every poll before the stop and `%00000011` after; cog 0's upper long equal to its own
wrap count on all 55 alive lines; 0 bracket failures. **Kind:** one-time startup fix. *Limits:* a busy
`jmp` loop only (a keeper parked in `WAITX`/`WAITATN` not tested); cog 7 only; 200 MHz. *Source:*
`…/tests/e3-fix-keeper-cog-test.spin2`.

### EF-076 · E4 and E5's workaround holds: the `burst_sums` helper routine returns exactly N terms of a SINC1 Goertzel burst, whatever ran before it — `CONFIRMED`
*KB:* `language/pasm2/getxacc.yaml`
*How proven:* `e4-e5-fix-read-sums-test` — the printed routine (zero burst built from the caller's D/S
with count 4 and `S[15:12]` = 0 to deliver any held term, idle `GETXACC`, the caller's burst,
`WAITXFI`, zero burst, idle `GETXACC`, subtract), called 10 times back to back per record with
N = 1, 2, 3, 4, 7, 64, 65, 255, 256, 1001, 3 records at P3 low and 3 at P3 high, each record's first
call following a deliberately unflushed 7-clock burst; after every call an independent idle read
1,000 clocks later. *Result (log `debug_260926-015810`):* calibration C = **±61** cosine / **±23**
sine in all 6 records (e.g. l.31: 61,000 → 64,904 → 68,869 = 64C, 65C); **60 of 60 calls returned
exactly N·C on both channels** (cosine 61 … 61,061 at P3 low, l.34–43; sine −23 … −23,023 at P3 high,
l.76–85); each record's first call began exactly one C above the reading after the unflushed burst
(l.32 RD = 77,104 → l.34 B = 77,165), every later call began at the previous call's closing reading,
and every independent read equalled start + sum — nothing held, nothing moving. **Positive control
(same run, all 12 rows):** a "clearing" `GETXACC` read idle changed nothing (P2 = R1), and a 64-clock
burst, a 65-clock burst, a zero burst and a 7-clock burst read 63C, 65C (64 of its own terms plus the
one carried in), C (the carried term alone) and 6C (l.32: 3,843 / 3,965 / 61 / 366) — E4 and E5,
reproduced. Controls: the routine's zero-burst words `$F007_0004` /
`$0008_00A5`, 0 LUT mismatches (l.29); P3 level held around every record. **Kind:** helper routine.
*Limits:* SINC1 only (SINC2: EF-072, documented, not this fix); NCO `$8000_0000`, P3 input only, cog
RAM, 200 MHz. *Source:* `…/tests/e4-e5-fix-read-sums-test.spin2`.

### EF-077 · E7's workaround holds: `WAITX #12` after the no-wait `RDFAST` (16 clocks to the blocking one) gives a correct first read in every hub alignment — `CONFIRMED`
*KB:* `language/pasm2/rdfast.yaml`
*How proven:* `e7-fix-rdfast-spacing-test` — the printed block (`rdfast nowait,hub_first` /
`waitx #12` / `rdfast #0,hub_next` / `rflong first_long`) swept over all 8 slices × 8 phases × 16
trials, first and second read checked; beside it the unspaced sweep of EF-074 (gaps 2..44) as the
positive control. *Result (log `debug_260926-015823`):* **printed block: 1,024 of 1,024** trials read
the new first long then the next (`$A5A5_0080`, `$A5A5_0081` in s0 p0), the blocking `RDFAST` waiting
**10..17 clocks**, 8 distinct values per slice (l.484–547, 556). **Positive control reproduced:** in
all 64 cells exactly one gap in 8..15 clocks failed in 16 of 16 trials, reading zero with a 2-clock
blocking `RDFAST` — 1,024 of 43,008 reads, 8 cells at each gap 8..15, the same per-cell pattern as
EF-074 (l.355–482, 552–554); gaps 16..44: first read correct in 29,696 of 29,696, no wrong second read
(l.555). Controls: `WAITX #12` measured 16 clocks issue to issue (2 + 14) in every trial (l.94–157);
clock, plain-read, primed-FIFO and late no-wait read correct in every trial (l.549). **Kind:** rule
at each use — at least 16 clocks from the start of the no-wait `RDFAST` to the start of the blocking
one. *Limits:* only `WAITX` tested between them (no hub-stalling instructions); the `WRFAST` twin not
tested. *Source:* `…/tests/e7-fix-rdfast-spacing-test.spin2`.

**The reader copies re-run (2026-09-26, Stephen, same bench, once each).** P2 Errata ships the 12
programs as style-conformed reader copies (`manuals/p2-errata/examples-library/`, the three
workaround tests renamed `e3-/e4-e5-/e7-workaround-…`): every measuring PASM image is
byte-identical to the as-run build, cog-0 Spin2 was restyled. Each downloaded `.bin` equals a fresh
compile of the archive source. Compared line by line with the original runs (logs in
`p2-errata/audit/verification-tests/logs-archive/debug_260926-1444*…1525*`): **every analysed
value, class and verdict matched in all 12.** Differences, all by design or by nature: labels and
ids (`O17`→`Erratum E1`, `F_FIX`→`W_BLOCK`, `F1`→`W1`, `accx`→`xsum`, "FIX"→"WORKAROUND"),
absolute hub addresses (E1 `before=/after=` +$18 as predicted; E7 and E7-workaround `bases:`),
E3 counter timestamps, E6's C2 ADC toggle counts (2,041–2,113; run-to-run by nature), and the
SINC2 test's JIT-S1/JIT-S2 arms (jittered by design). **One unexplained:** SINC2 arm XZS-S2's
first sample `k=0` read x = 90,090,539 (y = 270,271,617) where both original runs read
92,185,644 (276,556,932) — a start-up sample the program excludes (`WARM = 3`); every analysed
sample of that arm matched. Recorded as an open question below.

---

## P2 errata — E3 band follow-ups (silicon, 2026-09-27, VO-J-015..017)

Three tests that decide what the E3 chapter may say about the stale window — the **band** — that
EF-068 found: whether a *waiting* cog keeps its group current, whether cogs 0–3 behave as cogs 4–7
do, and whether the band closes in one wrap from a long lag, in Spin2's `GETMS()`/`GETSEC()` as
well as `GETCT WC`. Written by the arbiter (not an independent agent), then reviewed adversarially
before the run by a fresh agent per test: no blocker (VO-J-015..017). Same house engine as
EF-068/EF-075 (sampler words `$FD701A1A`/`$FD601C1A`; D = reference upper long − sampler upper
long; a reading = 10 bracketed pairs), same bench board, 200 MHz, `pnut-ts` 1.55.8 `-d`, RAM download
with reset, 2026-09-27 (Stephen), **run once each**; each downloaded `.bin` (13,291 / 13,497 / 14,906
bytes) equals the rig compiled here, and two header-comment edits made after the run leave the
binary byte-identical (rebuilt and compared). Every verdict **re-derived from the raw pair lines**,
not from the program's `VERDICT` line: all 40 counter readings (8 + 16 + 16) 10 of 10 valid pairs,
0 discards, 0 timeouts, 0 bracket failures; the 3 Spin2 readings 10 of 10 pairs in one class; no
`RIG FAIL`. Campaign: `campaigns/2026-09-p2-errata-predictions/`
(tests 12–14).

### EF-078 · A cog of 4–7 held in a wait at the wrap keeps its group current: `WAITATN` and `WAITX` both count as running — `CONFIRMED`
*KB:* `language/pasm2/getct.yaml`
*How proven:* `e3-waiting-keeper-test` — a keeper in cog 7 held in `WAITATN` (`$FD603C24`; no cog sends
ATN) started by the first line of `main()` and alone in 4–7 through wrap 1; it was then stopped and a
keeper in cog 6 held in `WAITX ##$FFFF_FFF0` (`$FFFFFFFF`, `$FD67E01F`; 2 + D clocks, 14 short of
2^32, started with the lower long just past `$101F_xxxx` so the wait spans the wrap) alone through
wrap 2; then no keeper through wrap 3. Samplers started in cogs 4/5 for one reading each and
stopped; cog 1 the group-0 control. *Result (log `debug_260927-162313`):* boot `$0000_0000_$00C1_3C9C`,
running `%10000001` (l.22). hi=0 cog 4 **D = 0** (l.35). **After wrap 1 with only the `WAITATN`
keeper: cog 5 D = 0** (l.75; e.g. l.65 `ref=$0000_0001_$101F_D95F smp=$0000_0001_$101F_D97F`).
**After wrap 2 with only the `WAITX` keeper: cog 4 D = 0** (l.115). **Positive control:** no cog in
4–7 through wrap 3 → cog 5 **D = 1** (l.155; l.145 `smp=$0000_0002_$101F_EBE7` beside `ref=$0000_0003`).
Controls: cog 1 D = 0 in all four readings; running-cog mask on every poll `%10000011` (19) with the
`WAITATN` keeper, `%01000011` (17) with the `WAITX` keeper, `%00000011` (17) with none. **Grounds:**
the E3 chapter may say an application's own cog of 4–7 meets the workaround condition while it is
held in `WAITATN` or `WAITX`. *Limits:* two waits tested (not `WAITCT`, `WAITSEx`, `WAITPAT`,
`WAITINT`, `WAITFBW`/`WAITXFI`/`WAITXMT`/`WAITXRL`/`WAITXRO`); cogs 6 and 7 as the keeper; one
wrap each; 200 MHz. Spin2's `WAITCT()`/`WAITMS()`/`WAITUS()` are not wait instructions: the
interpreter polls `GETCT` in a loop (Spin2 interpreter v55, `pwct`), so a Spin2 cog in them is
executing, as the polling samplers of EF-068 were.
*Reader copy re-run (2026-09-27, Stephen):* the shipped `p2-errata/examples-library/e3-workaround-waiting-cog-test.spin2`,
whose `verdict()` was restructured to a single exit (measuring image identical, same offset), ran once
(`logs-archive/debug_260927-172602`, 13,291 bytes = the committed file compiled): every reading's D,
pair count and bracket result identical to the run above; both verdicts `CONFIRMED`.
*Source:* `…/tests/e3-waiting-keeper-test.spin2`.

### EF-079 · Cogs 0–3 show the same band as cogs 4–7 when every one of them is stopped across wraps, and it closes in one wrap — `CONFIRMED`
*KB:* `language/pasm2/getct.yaml`
*How proven:* `e3-group0-idle-band-test` — cog 0 checked the boot state, started the test (Spin2) in
cog 4 with `COGSPIN`, and stopped itself; cog 4 was the reference from `$0000_0000_$00C1_3D4C` on
(started before wrap 1, its upper long equal to its own wrap count on every poll), cog 5 the group-1
control. Cogs 0–3 held empty through wraps 1 and 2, then cogs 1 and 3 started and never stopped.
*Result (log `debug_260927-162507`):* boot `%00000001` (l.21), cog 0 stops (l.22), cog 4 up (l.24).
Running-cog mask on every poll: **`%00110000` (35) — no cog of 0–3 — until the band opened**, then
`%00111010` (36). **In the band (hi = 2): cogs 1 and 3 D = 2, early and late** (l.84, 95, 131, 142; l.130
`ref=$0000_0002_$E013_B7FF smp=$0000_0000_$E013_B819`). **After the one closing wrap (hi = 3): D = 0,
early and late** (l.169, 180, 216, 227; l.159 `smp=$0000_0003_$1001_4BF1`), **and at hi = 4: D = 0**
(l.254, 265). Controls: cog 5 D = 0 in all six readings. **Grounds:** E3 is a property of both
groups, not of 4–7; the chapter's "measured on cogs 4–7" becomes "both groups". A Spin2 program is
exposed in 0–3 only if cog 0 stops (or its top method ends) while 0–3 is otherwise empty. *Limits:*
the group-0 cogs sampled were 1 and 3; a lag of two wraps; 200 MHz. *Source:*
`…/tests/e3-group0-idle-band-test.spin2`.

### EF-080 · The band closes at the first wrap its group runs through, in one step, from a lag of 8 wraps; Spin2 `GETMS()`/`GETSEC()` read short by the same time inside it — `CONFIRMED`
*KB:* `language/pasm2/getct.yaml`; `language/spin2/methods/getms.yaml`; `language/spin2/methods/getsec.yaml`
*How proven:* `e3-band-closes-in-one-wrap-test` — cogs 4–7 held empty through 8 wraps (171.8 s at
200 MHz), then PASM samplers in cogs 4 **and** 7 and a Spin2 sampler in cog 5 (`GETMS()` then
`GETSEC()` on each request) started and never stopped; cog 1 the group-0 control. The Spin2 pairs are
classed from cog 0's own `GETMS`/`GETSEC` before and after, against the time of 8 wraps computed from
`clkfreq` by `MULDIV64`: **171,798..171,799 ms, 171..172 s** (l.14). *Result (log
`debug_260927-162927`):* running-cog mask `%00000011` on all 131 polls up to the band, then
`%10110011` (36). **In the band (hi = 8): cogs 4 and 7 D = 8, early and late** (l.170, 181, 228, 239).
**After the one closing wrap (hi = 9): D = 0, early and late** (l.277, 288, 335, 346), **and at
hi = 10: D = 0** (l.373, 384). **Cog 4's own upper long went from 0 to 9 across that one wrap** (l.413;
last band pair `smp=$0000_0000_$E013_BB32`, first after it `smp=$0000_0009_$1001_546A`): a 64-bit
interval timed across it is 8 × 2^32 clocks too long. **Spin2:** all 20 band pairs SHORT (l.203,
261; offsets 171,798–171,799 ms and 172 s — e.g. l.260 cog 0 `ms=190_617 s=190`, cog 5 `ms=18_819
s=18`); all 10 pairs after the closing wrap CURRENT (l.310; l.300 both `ms=194_637 s=194`).
Controls: cog 1 D = 0 in all six readings. **Grounds:** the band closes at the first wrap its group
runs through, whatever the lag (1 in EF-068, 2 in EF-079, 8 here) — so *waiting out the band* (one
wrap after the group's first cog starts) is a proven workaround; and `GETMS()`/`GETSEC()`, which the
interpreter computes from the calling cog's `GETCT WC` + `GETCT` (Spin2 interpreter v55, `getms_`),
are affected exactly as `GETCT WC` is. *Limits:* one lag (8) beyond EF-068/EF-079's 1 and 2; the
Spin2 sampler in cog 5 only; 200 MHz. *Source:* `…/tests/e3-band-closes-in-one-wrap-test.spin2`.

### EF-081 · No PASM2 instruction that takes a CT target sees E3's stale upper long — `WAITCTn`, `POLLCTn`, `JCTn`, `JNCTn`, the CT interrupts, the `SETQ` timeout and `WAITX` time exactly as in a current group, in the window and across its closing wrap; a cog held in `WAITCT1` counts as running — `CONFIRMED`
*KB:* `language/pasm2/getct.yaml`
*How proven:* `e3-scope-pasm2-ct-events-test` (VO-J-018) — a PASM2 probe runs one of seven commands
per request, each on three targets after its own arm-time `GETCT`: `ADDCT1-3` + `WAITCT1-3`;
`POLLCT1-3`; `JCT1-3`; `JNCT1-3`; `INT1-3` on CT-passed-CT1-3; three `SETQ` + `WAITATN WC` timeouts;
three `WAITX`. Control probes in cogs 1-3; stale probes in cogs 4-7, started after their group missed
a wrap (three windows: wraps 1, 3, 5 missed). Every command ran **IN** a window (targets 84–168 ms)
and **ACROSS** the wrap that closes it (armed at lower long ≈ $F801_xxxx, targets $0800_0000–$0900_0000
past the wrap, so the group's upper copy jumped while each target was pending), in both groups.
*Result (log `debug_260929-140800`, 2026-09-29, first run, clean):* running-cog mask exactly as
started on every poll (`%00001111` ×69, `%11111111` ×15, `%01111111` ×15, `%10001111` ×1). All 29
arms status 0 and bracket held (l.277–306); **all 87 targets fired 3–49 clocks after their target,
the same spread in the control arms as in the stale ones** (tolerance 1,000). Stale arms: Darm = 1 in
all 15 (l.307 — `GETCT WC` stale, the E3 control), Dend = 1 IN and 0 ACROSS (e.g. l.147 cog 4
`WAITCT` armed `$0000_0000_$F801_9270` beside cog 0's `$0000_0001_$F801_F1A3`, ended
`$0000_0002_$0901_9282`: Dend 0). `SETQ` timeouts: C = 1 in all 12. Every command `NOT AFFECTED`
(l.308–314). **K arm:** cog 7 alone in 4-7, held in `WAITCT1` through wrap 6, read Dend = 0 (l.272,
315). **Grounds:** the CT events, the `SETQ` timeout and `WAITX` use the lower long only, as the P2
Documentation defines the events (`silicon-doc-text.txt`:2040, :2084, :2137) — now measured, including
across the jump; and a cog held in `WAITCT1` keeps its group current, as `WAITATN` and `WAITX` do
(EF-078). *Limits:* `WAITATN` stands for the `SETQ`-timeout family (EF-020: one mechanism across the
wait family); lag 1 in each window; the K arm tests `WAITCT1` only; 200 MHz; run once.
*Source:* `…/tests/e3-scope-pasm2-ct-events-test.spin2`.

### EF-082 · No Spin2 counter method but `GETMS()`/`GETSEC()` sees E3's stale upper long — `WAITCT()`, `POLLCT()`, `WAITMS()`, `WAITUS()` and `GETCT()` are current in the window and across its closing wrap — `CONFIRMED`
*KB:* `language/pasm2/getct.yaml`; `language/spin2/methods/getct.yaml`
*How proven:* `e3-scope-spin2-counter-methods-test` (VO-J-019) — a Spin2 probe runs `WAITCT(salo +
dn)`, `REPEAT UNTIL POLLCT(salo + dn)`, `WAITMS` or `WAITUS` on three targets after its own arm-time
`GETCT()`; control probes in cogs 1-3, stale probes in cogs 4-7 started after their group missed
wrap 1; each method IN the window and ACROSS its closing wrap, in both groups. `GETCT()` is judged by
a bracket against cog 0's reads at arm and end; `GETMS()`/`GETSEC()` at arm and end are classed
against cog 0's (one wrap = 21,474..21,475 ms, 21..22 s at 200 MHz, l.22). *Result (log
`debug_260929-140656`, 2026-09-29, first run, clean):* all 16 arms status 0 and bracket held
(l.159–175); all 48 targets ended 34–2,202 clocks after their target (tolerance 50,000). Stale arms
Darm = 1; Dend = 1 IN, 0 ACROSS. **`GETMS()`/`GETSEC()` short by one wrap at arm and end IN the
window, current at the end ACROSS it** (e.g. l.90: cog 0 22,827 ms / 22 s, probe 1,352 ms / 1 s —
short by 21,475 ms); current in every control arm. Verdicts l.176–181: `WAITCT()`, `POLLCT()`,
`WAITMS()`, `WAITUS()`, `GETCT()` `NOT AFFECTED`; `GETMS()`/`GETSEC()` `CONFIRMED AFFECTED`.
**Grounds:** measured, as the v55 interpreter reads: only `getms_` takes `GETCT WC`; `GETCT()`,
`pwct` (`WAITCT`/`POLLCT`) and `waitus_` (`WAITUS`/`WAITMS`) take the lower long only. *Limits:* lag
1; 200 MHz; run once. *Source:* `…/tests/e3-scope-spin2-counter-methods-test.spin2`.

### EF-083 · `DEBUG_TIMESTAMP` stamps a DEBUG line with the sending cog's own copy of the counter: a line sent from E3's stale window carries a stamp one wrap early, and prints out of time order beside cog 0's — `CONFIRMED`
*KB:* `language/pasm2/getct.yaml`; `language/spin2/constants/special-configuration-symbols.yaml`
*How proven:* `e3-scope-debug-timestamp-test` (VO-J-020) with `DEBUG_TIMESTAMP` declared and
`DEBUG_COGS` = cogs 0, 1, 4, 7 — per pair, cog 0 sends a stamped REF line carrying its own
`GETCT WC`/`GETCT`, a probe sends a stamped PRB line carrying its own, cog 0 sends a second REF.
Probes: cog 1 (Spin2, group 0, control), cog 4 (Spin2 `debug()`) and cog 7 (PASM2 `DEBUG`), both
started after group 1 missed wrap 1. Stamps judged by `e3-scope-debug-timestamp-verdict.py`, rules
fixed before the run. *Result (log `debug_260929-141026`, 2026-09-29, first run, clean):* all 471
DEBUG lines carry a `$HHHH_HHHH_LLLL_LLLL` stamp after `CogN`. **In the window, all 40 PRB
stamps from cogs 4 and 7 are one wrap behind cog 0's REF stamps and match their own stale payload**
— e.g. l.129–131: cog 0 `$0000_0001_10CC_275E`, cog 7 `$0000_0000_10CD_6197` (its payload
`$0000_0000_10CD_617E`, 25 clocks before), cog 0 `$0000_0001_10CE_9896`; so every one of the 40
prints earlier than the line sent before it. **After the closing wrap, all 20 are current** (l.353–355:
cog 4 `$0000_0002_1002_D5A2` between cog 0's `$0000_0002_1001_959E` and `$0000_0002_1004_0D0E`).
Controls: cog 1's 40 pairs current, in order, each stamp at its own payload; every REF stamp at its
own payload; program window line `AS NEEDED` (l.487). Verdict (script): `AFFECTED` for Spin2
`debug()` and PASM2 `DEBUG`. **Grounds:** the v55 debugger reads the stamp by `GETCT WC` / `GETCT`
in the sending cog's debug interrupt (`debug_isr`), so it inherits that cog's group copy — measured
here. The debugger's breakpoint view shows a CT read by the same code (`debug_entry`); not tested
separately. *Limits:* lag 1; 200 MHz; run once; PNut-Term-TS v1.1.0 passed the stamp through
unchanged. *Source:* `…/tests/e3-scope-debug-timestamp-test.spin2` +
`…/tests/e3-scope-debug-timestamp-verdict.py`.

### EF-084 · After a no-wait `RDFAST`, a `RDLONG` issued within 16 clocks is released before its own read and returns the previous hub read's long, and a `WRLONG` is released before it lands and is lost if another hub instruction follows; the waiting form prevents both, and 16 clocks (7 non-hub instructions) prevents the read (a write at 16 clocks was not run) — `CONFIRMED`
*KB:* `language/pasm2/rdfast.yaml`; `language/pasm2/rdlong.yaml`; `language/pasm2/wrlong.yaml`
*How proven:* `test-o29-rdfast-nowait-releases-hub-op` (VO-J-021; the clean-room study's O29
prediction). Measuring cog 1 in cog execution, cog 0 reporting (`DEBUG_COGS = %0000_0001`). Each
trial: a primer `RDLONG` of `$A5A5_0001` (also fixing the hub phase), then `RDFAST` (D =
`$8000_0000` no-wait, or `0` waiting) of a stream long in slice `af`, k `NOP`s, then the instruction
under test on a long in slice `ar`; 64 (`af`, `ar`) cells × 16 repetitions per run; records read
after the cog settles. Image R: `RDLONG` of a sentinel `$5A5A_0002` into a destination seeded
`$C3C3_0003`. Image W: `WRLONG $F0F0_0005` over `$0F0F_0004`, read back at once (T3) or after a
`NOP` (T4), and again after settling. Each command echoed the mode it ran with.
*Result (log `debug_261001-000927`, 2026-10-01, first run, clean):* controls — C1 (`NOP` for the
`RDFAST`) sentinel 1024/1024 (l.49); PS (no-wait, `WAITX #200`, `RFLONG`) the stream's first long
1024/1024 (l.59); C3 `(new,new)` 1024/1024 (l.249); no unwritten record, no other value, every
cell's 16 repetitions identical (l.480). **T1, k = 0: 43 of 64 cells read the primer `$A5A5_0001`
in every repetition (688 of 1024), by δ = (`ar` − `af`) mod 8: 8 8 7 6 5 4 3 2** (rows l.151–158,
re-derived from the rows: 43, split as stated; l.159). **The k sweep, per repetition: 43, 54, 61, 64,
48, 32, 16, 0, 0 for k = 0..8** (rows l.161–238; totals over 16 repetitions 864, 976, 1024, 768,
512, 256, 0, 0, l.169–239), every δ split as the study predicted (l.493–501). The escaping cells at
k = 0 were the ones the study's phase inference named (no escape at `af` 2–3; `ar` 3 alone at
`af` 4; `ar` 0 and 3–7 at `af` 1, l.151–158). **T3: 43 cells `(old,old)` — the write lost — by δ
8 8 7 6 5 4 3 2, and 21 `(primer,new)` — the immediate read-back released instead** (l.263–272);
**T4: `(seed,new)` in all 64 — the write lands when no hub instruction follows** (l.274–283).
**Waiting form: C2 sentinel 1024/1024 at every k = 0..8 (l.69–149), C4 `(new,new)` 1024/1024
(l.260)**, in the same run. Verdicts l.502–505: RDLONG, WINDOW, WRLONG, WAITING FORM all
`CONFIRMED`. **E7 arms:** E7N (no-wait then blocking `RDFAST`, spacings 2 and 4–20 clocks)
reproduced E7 in 64 of 64 cells, failing spacing by phase 10, 9, 8, 15, 14, 13, 12, 11 clocks in
every slice, as EF-074 (l.481–490); **E7B (the first `RDFAST` blocking) read `new[s]` then
`new[s+1]` in all 18,432 trials**, the two `RDFAST`s taking 20–34 clocks (l.506–507).
**Grounds:** the P2 Documentation restricts only FIFO reads after a no-wait `RDFAST`
(`silicon-doc-text.txt`:3043) and says nothing of `RDLONG`/`WRLONG`, which are documented to read
and write their own address: a silicon erratum (P2 Errata E7 — planned as E8, merged into E7 on 2026-10-01: one trigger, one window, one workaround; `p2-errata/CLASSIFICATION-GUIDANCE.md`). E7's failing spacings (8–15 clocks)
and safe spacing (16) coincide with this window, so E7 is the same release acting on a waiting
blocking `RDFAST` (the study's mechanism: the no-wait `RDFAST`'s completion signal raised a second
time when its FIFO first holds data). The Spin2 v55 interpreter uses only the blocking form.
*Limits:* `RDLONG`/`WRLONG` only (byte/word, `SETQ` blocks and a no-wait `WRFAST`: VO-J-023);
the write runs (T3, T4, C4) ran at k = 0 only — no `WRLONG` at 16 clocks or more was run, so the
16-clock rule was proven here for reads, not writes (corrected 2026-10-01 from a title that said it
prevents both; found while writing the merged E7 chapter; **writes at 16 clocks: EF-088**);
`RETA` and an interrupt inside the window not tested; hub execution excluded by the P2
Documentation (`RDFAST` cannot be used there, :353-357); one cog; cog execution; 200 MHz; run
once. *Source:* `…/tests/test-o29-rdfast-nowait-releases-hub-op.spin2`.

### EF-085 · With break-on-`BRK` armed, a `BRK` whose condition is false still enters the debug interrupt, and `GETBRK` shows the last condition-true `BRK`'s code, not its own; a `SKIP` before or a taken `JMP` before cancels both — `CONFIRMED`
*KB:* `language/pasm2/brk.yaml`
*How proven:* `test-so109-conditional-brk-breaks` (VO-J-022; the clean-room study's SO109
prediction), no DEBUG. Cog 0 enabled break-on-`BRK` for cog 1 alone (`HUBSET $2000_0002`), wrote a
16-long debug ISR to cog 1's load area `$FFF40` and read it back 16/16, started cog 1. The ISR
recorded each entry's `GETBRK` word and its return-address word (C bit 31, Z bit 30), re-armed
(`BRK #$10`) and returned. Report on P62, plain serial, 2,000,000 baud.
*Result (log `debug_261001-001006`, 2026-10-01, first run, clean):* 10 records, none unattributed
(l.72–82). Entry record: bit 23 set, return `$000` (l.72). Controls `p1` `$A1`, `p2` `$A9`
(l.73, 81). **Condition-false sites entered the ISR, each showing the previous condition-true
code, its saved flags confirming the condition was false: `e1` (`if_z`, Z = 0) code `$A1`;
`e2` (`if_nz`, Z = 1) `$D4`; `e3` (`if_c`, C = 0) `$D4`** (l.74, 77, 78); condition-true `t1`
`$C3`, `t2` `$D4` (l.75–76). No record from `s1` (`SKIP #1` before), `j1` (taken `JMP` before),
`w1` (`if_z JMP` taken), `w3` (`if_z SKIP #1` taken); `w2` delivered `$F4` and `w4` `$F6` with
the condition true for the break (l.79–80). Verdicts l.96–101: BREAK, CODE (stale), CANCELS,
IDIOMS all `CONFIRMED`. **Grounds:** as the P2 Documentation states — "Regardless of the execution
condition, the BRK instruction will trigger a debug interrupt, if enabled. The execution condition
only gates the writing of the 8-bit code" (`silicon-doc-text.txt`:2491) — so documented behaviour,
not an erratum. Spin2 v55's "a condition has no effect" (:62) is right about the break and, read
literally, wrong about the code. *Limits:* the `SKIP` idiom tested outside an ISR only; one cog;
200 MHz; run once. *Source:* `…/tests/test-so109-conditional-brk-breaks.spin2`.

### EF-086 · The no-wait `RDFAST` erratum's scope (P2 Errata E7): a no-wait `RDFAST` releases `RDBYTE`, `RDWORD`, `WRBYTE` and `WRWORD` exactly as `RDLONG`/`WRLONG`; a released read writes the flags of the value it returns and still steps `PTRA++`; a no-wait `WRFAST` releases nothing; a `SETQ` block `RDLONG` in the window wrote one wrong long and the cog then stopped responding — `CONFIRMED` (predicted arms) / `OBSERVED` (`WRFAST`, `SETQ`)
*KB:* `language/pasm2/rdfast.yaml`; `language/pasm2/rdbyte.yaml`; `language/pasm2/rdword.yaml`; `language/pasm2/wrbyte.yaml`; `language/pasm2/wrword.yaml`
*How proven:* `test-o29b-rdfast-nowait-hub-op-scope` (VO-J-023), the EF-084 construction (primer,
`RDFAST`/`WRFAST`, k `NOP`s, instruction under test; 64 cells × 16 repetitions; each run with a
`NOP`-for-the-FIFO control and the waiting form), cog 0 reporting through a hub line buffer.
*Result (log `debug_261001-014330`, 2026-10-01, first run, clean):* **positive control** — C1, PS,
T1 at k = 0 (688 primer, 43 per repetition by δ 8 8 7 6 5 4 3 2) and k = 7 (sentinel 1024)
reproduced EF-084 (l.90). Every `NOP` control and waiting form correct in all 1024 records or
cells; no repetition disagreed in any run; **in every predicted test run the released cells were
exactly T1's 43** (re-derived from the rows).
- **Flags** (`RDLONG … WCZ`, flags preset C = 1 Z = 1, captured after the read): primer
  `$A5A5_0001` → released records `($A5A5_0001, C=1, Z=0)`; primer `$0000_0000` → `($0000_0000,
  C=0, Z=1)`; correct records `($5A5A_0002, C=0, Z=0)`; 688/336 each; no preset left, no late change
  (l.201, 203). A released read writes C and Z from the long it returns.
- **`PTRA++`:** `PTRA` stepped +4 in all 688 released and all 336 correct records (l.205): a
  released read still advances its pointer.
- **`RDBYTE` (offsets 0–3) and `RDWORD` (0, 2):** released in T1's 43 cells at k = 0, none at
  k = 7; each released value is the previous read's long shifted by the instruction's own offset and
  masked to its size (`$D4`/`$C3`/`$B2`/`$A1`; `$C3D4`/`$A1B2` from `$A1B2_C3D4`), with that value's
  flags (l.490, 495; totals R 688 S 336 in every test run).
- **`WRBYTE` (0–3) and `WRWORD` (0, 2):** with a read-back following, 43 cells kept the target's old
  long unchanged — the write lost — and 21 released the read-back; with nothing following, all 64
  landed (l.788, 793; old 1376 / new 336 / primer 336 in every W1 run).
- **No-wait `WRFAST`** (FIFO flushed by a blocking `RDFAST` after every trial): **no early release**
  of `RDLONG … WCZ` or `WRLONG` at k = 0 or k = 7 (reads: 2,048 test records correct with their
  flags; writes: `(new,new)` in all 1,024 cells at k = 0 and at k = 7; l.906, 908).
- **`SETQ #7` + `RDLONG` (block of 8)** into a guarded sacrificial register range: the `NOP` control
  and the waiting form read the right block in 1024/1024 records with cog RAM unchanged outside
  the range (l.922–937). After the no-wait `RDFAST` at k = 0, the first trial's record held **the
  previous read's long in register 0 and registers 1–7 not written** (l.942, 951); **the measuring
  cog then did not finish the run within 1 s** and cog 0 stopped it (l.940–941); 1,023 records were
  never written (l.952).
**Grounds:** the release is one mechanism across widths and directions (EF-084 → E7): every hub
read and write width is affected the same way, at the same cells. The returned value is the
previous read's long seen through this instruction's own size and offset, and the flags follow that
value. `WRFAST`'s no-wait form does not release a following hub instruction. A released block read
is the most damaging case seen: one wrong long, the rest unwritten, and the cog lost. *Limits:* the
`SETQ` result is one trial — why the cog stopped (stalled or running elsewhere), whether it wrote
hub RAM after, and k = 7 for the block read were not observed; `RETA` and an interrupt inside the
window not tested; hub execution cannot use `RDFAST`; one cog; cog execution; 200 MHz; run once.
*Source:* `…/tests/test-o29b-rdfast-nowait-hub-op-scope.spin2`.

### EF-087 · The no-wait `RDFAST` erratum's workaround (P2 Errata E7) protects a `SETQ` block `RDLONG` — the waiting form and 16, 18 and 20 clocks after a no-wait `RDFAST` read the right block with cog RAM intact; released at 4 clocks, a block read either writes one wrong long and overwrites cog registers `$000`–`$001`, or the cog does not finish — `CONFIRMED` (workaround) / `OBSERVED` (release)
*KB:* `language/pasm2/setq.yaml`; `language/pasm2/rdfast.yaml`
*How proven:* `test-o29c-setq-block-workaround` (VO-J-024), the EF-086 construction with **every run
and every trial in a fresh measuring cog** (COGINIT, a cog-RAM baseline equal to the loaded image,
the run, COGSTOP). *Result (log `debug_261001-114625`, 2026-10-01, first run, clean):*
**positive control** reproduced EF-084 (l.84).
- **Release, single trials at k = 0** (`SETQ #7` + `RDLONG` starting 4 clocks after the no-wait
  `RDFAST`), 4 trials per cell, each cell the same in all 4: **af0/ar0 and af0/ar4** — block long 0
  the primer `$A5A5_0001`, longs 1–7 not written (seed `$C3C3_0003`), the cog finished and answered
  a ping, and **cog registers `$000` and `$001` changed** from `$FC78_00B0`/`$F605_8C64` to
  `$0000_0060` (af0/ar0) or `$0000_0061` (af0/ar4) and `$4000_0053` — neither block data nor the
  primer (l.107–160); **af2/ar0 and af1/ar3** — nothing written, the cog did not finish within 1 s
  (stopped) (l.161–193). The four cells are all released in EF-084's single-read map at k = 1
  (also 4 clocks), including the two that escape at k = 0. `NOP` controls: the right block, cog RAM
  intact, in all four (l.85–106).
- **Workaround, 1024 records each:** the waiting form, and a no-wait `RDFAST` with 6 `NOP`s (16
  clocks to the block `RDLONG`: the rule's boundary), 7 (18) and 8 (20): **the right block in
  1024/1024, 0 cog registers changed outside the destination, the cog finished** (l.213–271);
  verdicts `CONFIRMED` (l.273–283).
**Grounds:** E7's rule — the waiting form, or 16 clocks (7 non-hub instructions, `SETQ` counting as
one) — holds for block reads as for single ones. A released block read is the most damaging E7
case: one wrong long and seven unwritten, with cog registers outside the destination overwritten,
or a cog that does not finish. *Limits:* what wrote `$000`/`$001`, and whether a cog that did not
finish was stalled or running elsewhere, are not known; block distances between 4 and 16 clocks,
other cells, and a block read's flags were not measured; one cog; cog execution; 200 MHz; run once.
*Source:* `…/tests/test-o29c-setq-block-workaround.spin2`.

### EF-088 · The E7 workaround blocks P2 Errata prints hold for a single read and a single write: `WAITX #12` after a no-wait `RDFAST` (the next hub instruction at 16 clocks) protects `RDLONG … WCZ`, `WRLONG` with an immediate read-back, and `WRBYTE`/`WRWORD` at every offset; the waiting form protects a write and its read-back — `CONFIRMED`
*KB:* `language/pasm2/rdfast.yaml`; `language/pasm2/wrlong.yaml`
*How proven:* `e7-workaround-hub-access-test` (VO-J-025, campaign test 22), the EF-084 construction
(primer `RDLONG` of `$A5A5_0001`, then the `RDFAST`, then the instruction under test; 64 (af, a)
cells × 16 repetitions = 1,024 records per run), cog 0 reporting through a hub line buffer (DEBUG
data 24 bytes). The three blocks the chapter prints ran between marker comments, nothing between
their instructions (W_READ `rdfast nowait,hub_stream` / `waitx #HUB_SPACING_WAITX` (12) /
`rdlong value,hub_addr wcz`; W_WRITE the same with `wrlong value,hub_addr` / `rdlong
check,hub_addr`; W_WAIT `rdfast #0,hub_stream` / `wrlong` / `rdlong … wcz`), flags preset C = 1 Z = 1
before the primer. *Result (log `debug_261001-140939`, 2026-10-01, first run, clean; downloaded
`.bin` 24,590 bytes = a fresh build of the source, `cmp` silent):* re-derived from the per-cell rows
(every cell's 16 repetitions identical, agree `.` in all 15 runs). **Controls:** K_CLK `getct` /
`waitx #12` / `getct` = 16 in all 1,024 (l.42); C1 sentinel C = 0 Z = 0, PS the stream's first long,
C3 (new,new), all 1,024 (l.52, 62, 72); `nowait` echoed `$8000_0000` after every run (l.184).
**Positive controls (same run):** P_READ — 43 cells per repetition the primer with C = 1 Z = 0, by
δ 8 8 7 6 5 4 3 2, 21 the sentinel with C = 0 Z = 0 (688/336, l.82); P_WRITE — 43 (old,old) by δ
8 8 7 6 5 4 3 2 and 21 (primer,new) (688/336, l.102): EF-084 reproduced. **Workarounds, 1,024 of
1,024 each:** W_READ the sentinel `$5A5A_0002` with C = 0 Z = 0 (l.92); W_WRITE (new,new) `$F0F0_0005`,
read back at once and read later (l.112); W_WAIT (new,new) with C = 1 Z = 0 (l.122); `WRBYTE` +0..+3
and `WRWORD` +0, +2 the merged long (`$4C3D_2EFB`, `$4C3D_FB1F`, `$4CFB_2E1F`, `$FB3D_2E1F`,
`$4C3D_EAFB`, `$EAFB_2E1F` from `$4C3D_2E1F`), read back at once and later (l.132–182). Verdicts
l.188–191 all `CONFIRMED`. **Grounds:** E7's rule — the waiting form, or the next hub instruction at
least 16 clocks after the no-wait `RDFAST` — now proven for writes of every width as well as reads;
P2 Errata prints the three blocks as proven (KB: F-472/F-478 carry it). *Limits:* only `WAITX #12`
as the spacing (16 clocks exactly; no other filler, no longer spacing); `WRLONG`/`WRBYTE`/`WRWORD`
with a following `RDLONG` of the same long only; `WMLONG`, block writes, `RETA`, an interrupt in the
window not tested; one cog; cog execution; 200 MHz; run once. *Source:*
`…/tests/e7-workaround-hub-access-test.spin2`.

**The E7 reader copies re-run (2026-10-01, Stephen, same bench, once each, same session as
EF-088).** `examples-library/e7-next-hub-instruction-test` (EF-084's rig), `e7-every-hub-width-test`
(EF-086's) and `e7-workaround-setq-block-test` (EF-087's): each measuring PASM image byte-identical
to the as-run build (1,112 / 1,800 / 896 bytes, compared at the object base), cog-0 Spin2 restyled
(the last two restructured to single-exit methods). Each downloaded `.bin` (30,090 / 44,438 / 32,254
bytes) equals the archive build. Compared line by line with the original runs (logs
`p2-errata/audit/verification-tests/logs-archive/debug_261001-141047`, `-141100`, `-141120` against
`logs/debug_261001-000927`, `-014330`, `-114625`): **same line count (491 / 957 / 288), and every
analysed value, class, count and verdict matched in all three**; the differing lines (21 / 31 / 53)
carry only labels (`O29`/`O29B`/`O29C`/`E8`/`EF-084` → E7 wording) and hub string addresses. The
block-read copy reproduced both released outcomes exactly (af0 cells: one wrong long, registers
`$000`/`$001` → `$0000_0060`/`$0000_0061` and `$4000_0053`; af1/af2: did not finish within 1 s).
**One post-run edit:** the release-test copy printed `VERDICT E7RDLONG:` (and `E7WINDOW`, `E7WRLONG`,
`E7WAITING`) — a space lost in the relabelling; the 28 strings were corrected after the run (Spin2
text only; the measuring image re-checked byte-identical, DEBUG data 24 bytes).

### EF-089 · A CORDIC divide by zero returns quotient = NOT (upper long of the numerator) and remainder = its lower long, every time, in normal time, and harms nothing after it; Spin2's divide operators and MULDIV64 inherit it — `CONFIRMED` (characterisation)
*KB:* `language/pasm2/qdiv.yaml`; `language/spin2/operators/op_div.yaml`; `language/spin2/methods/muldiv64.yaml`
*How proven:* `test-divide-by-zero` (VO-J-026, campaign test 23), no pins, no prediction. PASM2 in a
measuring cog (cog execution): `QDIV` and `QFRAC` by `#0` and by a zero register, without and with
`SETQ`, `GETQX` and `GETQY`, 8 repetitions per case, each between a marker divide (a stale-value
detector) and a follow-up `1000/3`, timed `GETCT` to `GETCT`. Spin2 in a `COGSPIN` cog, every divisor
a run-time local (no folding — listing-checked): `/`, `//`, `+/`, `+//`, `FRAC`, `MULDIV64`, `/=`,
`//=`, `+/=`, `+//=`. *Result (log `debug_261001-155208`, 2026-10-01, first run, clean; `.bin`
21,198 bytes = the build):* **all 32 controls exact** in 8 of 8 (incl. every immediate form,
1000/3, 64-bit SETQ cases, QFRAC 1/3 = `$5555_5555` r 1, `SETQ $8000_0000`/QFRAC 1/7 =
`$36DB_6DB6` r 6, Spin2 sign rules: `-1000/3` = −333, `-1000//3` = −1, `1000//-3` = 1); **all 100
zero-divisor cases DETERMINISTIC**, the follow-up divide right after 800 of 800; PASM clocks 66 for
every op, zero divisor or not; no stall. Re-derived from the per-case rows:
- **PASM2, numerator {hi:lo} (QDIV: hi = `SETQ` value or 0, lo = D; QFRAC: hi = D, lo = `SETQ` value
  or 0) → GETQX = NOT hi, GETQY = lo**, in all 50 cases. So `QDIV D,#0` (no SETQ) → `$FFFF_FFFF`
  r D; with `SETQ #1` → `$FFFF_FFFE`; `SETQ $1234_5678` → `$EDCB_A987`; `SETQ $FFFF_FFFF` → 0.
  `QFRAC D,#0` → NOT D r 0 (D = 1 → `$FFFF_FFFE`, `$8000_0000` → `$7FFF_FFFF`, `$FFFF_FFFF` → 0).
  `#0` and a zero register identical.
- **Spin2** (each = the interpreter's sign handling around that rule): `a / 0` → `$FFFF_FFFF` (−1)
  for a ≥ 0 and 1 for a < 0; `a // 0` → a; `a +/ 0` → `$FFFF_FFFF`; `a +// 0` → a; `a FRAC 0` →
  NOT a; `MULDIV64(a,b,0)` → NOT (upper long of a×b): `$FFFF_FFFF` whenever a×b < 2^32,
  `$1234_5678`×16 → `$FFFF_FFFE`, `$FFFF_FFFF`² → 1, `$1234_5678`×`$9ABC_DEF0` → `$F4FF_15B1`
  (= NOT `$0B00_EA4E`); `/=`, `//=`, `+/=`, `+//=` as their operators. The "equal to the marker"
  hits (6 of 400) are values 1 / −1 coinciding with the marker remainder, not stale reads (each
  case's 8 values are identical and follow the rule).
**Grounds:** no Parallax document states a zero-divisor result (F-480 search); this measurement
replaces `qdiv.yaml`'s uncited "undefined" and the removed MULDIV64 "returns 0" (which was wrong
whenever a×b < 2^32: it returns `$FFFF_FFFF`). *Limits:* one board, 200 MHz, Rev C; the numerators
tested (0, 1, 7, `$7FFF_FFFF`, `$8000_0000`, `$FFFF_FFFF`, `$1234_5678`; hi 0/1/`$1234_5678`/
`$FFFF_FFFF`) — the rule fits all, it is not proven for every 64-bit value; hub execution not
tested; run once. *Source:* `…/tests/test-divide-by-zero.spin2`.

### EF-090 · In sync serial TX `%11100` continuous mode, a word written with WYPIN during reset is sent; enabling first and then writing two words loses the first and sends the second twice — `CONFIRMED` (documentary claim decided)
*KB:* `language/spin2/methods/pinstart.yaml`; `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml`
*How proven:* `test-f526-sync-tx-prime-in-reset` (campaign `2026-10-kb-findings`), no wiring: TX P4
(`P_SYNC_TX | P_OE | P_PLUS1_B`, `$0100_0078`), clock P5 (`P_TRANSITION | P_OE`, 100 clocks per
transition), receiver P6 (`P_SYNC_RX | P_MINUS2_A | P_MINUS1_B`, `$6700_003A`, sampling just before the
B edge); 8-bit words W1 = `$A5`, W2 = `$3C`; every round from all three pins reset; 5 rounds per arm.
*Result (log `debug_261003-223909`, 2026-10-03, first run; `.bin` 12,513 bytes = the build):* control C
(start-stop, enable, WYPIN W1, 16 transitions) received exactly `[$A5]` in 5 of 5, every clock run
completed. **Arm A** (continuous X = `%0_00111`: WRPIN, WXPIN, **WYPIN W1 with DIR low**, DIRH,
WYPIN W2; 32 transitions) received **`$A5, $3C` in 5 of 5**. **Arm B** (the same, but DIRH first, then
WYPIN W1, WYPIN W2) received **`$3C, $3C` in 5 of 5** — W1 lost, W2 sent twice. Pre-registered verdict
printed: `CONFIRMED`.
**Grounds:** decides F-526. The Silicon Doc's %11100 text ("a first word is written via WYPIN during
reset (DIR=0) to prime the shifter … Upon release of reset, the output will reflect the LSB of the
output word written by any WYPIN during reset") holds; the KB's v1.23.0 listing of `%11100` among the
modes whose reset-time Y is lost (an inference beyond EF-011, which tested `%00100`, `%00101`,
`%11110`) is wrong, and so is the enable-first continuous example. *Limits:* one board, 200 MHz, Rev
C; 8-bit words at one clock rate; continuous mode with two words (start-stop with a reset-time write
not tested). *Source:* `…/tests/test-f526-sync-tx-prime-in-reset.spin2`.

### EF-091 · The AUGS that a `##` operand emits takes its own skip-pattern bit under SKIP and SKIPF; a skipped instruction leaves a preceding AUGS pending for the next immediate — `CONFIRMED`
*KB:* `language/pasm2/concepts/instruction_skipping.yaml`
*How proven:* `test-f540-augs-skip-pattern-bit` (campaign `2026-10-kb-findings`), no pins, one PASM
cog in cog RAM. Sequence after SKIP/SKIPF: `add acc,#1` · `mov x,##$12345` (listing: `AUGS #$91`
`$FF000091` + `MOV x,#$145`) · `add acc,#4` · `add acc,#8`; a control sequence with `mov x,#5` (no
`##`); patterns 0, `%0010`, `%0100`, `%1000`. *Result (log `debug_261003-223951`, 2026-10-03, first
run; `.bin` 11,940 bytes = the build):* all 8 control results and both AUG pattern-0 results exact
(gate). AUG `%1000` → **acc 9** under SKIP and SKIPF (bit 3 lands on `add #4`, so bit 1 = AUGS,
bit 2 = MOV) — the AUGS counts. Corroborated by the two characterization patterns, both exactly as
the counts reading predicts: `%0010` (AUGS skipped) → x = `$145` (MOV un-augmented); `%0100` (MOV
skipped) → acc = `$1220D`, i.e. the pending AUGS augmented the next immediate (`add acc,#4` became
`add acc,#$12204`). Pre-registered verdict printed: `CONFIRMED-COUNTS`.
**Grounds:** decides F-540. The P2 Documentation's "shifted right by one bit for each instruction
encountered" applies to the AUGS as an instruction; the P2 XBYTE guide (`xbyte-body.md:321-328`)
teaches exactly this and is right; the KB had removed the rule as unsourced (F-485) and now has a
source. *Limits:* one board, Rev C, cog execution; AUGS only (AUGD not run, though it is the same
kind of prefix instruction); run once. *Source:* `…/tests/test-f540-augs-skip-pattern-bit.spin2`.

### EF-092 · In an XBYTE shared body, a relative `call #` whose next instruction the pattern skips corrupts the VM; the absolute `call #\` runs it right — `CONFIRMED`
*KB:* `language/pasm2/concepts/instruction_skipping.yaml`; the P2 Interpreters & Emulators Guide §4.5
*How proven:* `test-f537-absolute-call-skip` (campaign `2026-10-kb-findings`), no pins, pure PASM in
cog 0. The XBYTE guide's growing VM (11 bytecodes: shared ALU body for ADD/SUB/AND/OR, variables,
JZ/JMP, CMPLT) run twice on its own two jobs: engine A opens the ALU body with `call #\pop_two`
(the corrected example), engine B is identical except `call #pop_two` (relative). The SUB, AND and OR
patterns skip the `add` straight after that call. *Result (logs `debug_261004-170721` and
`-170743`, 2026-10-04, two runs identical but for timestamps; `.bin` 4,427 bytes = the build):*
**A** — vars 0 / 15 / 8 / 15 / 1, exactly the example's expected values (gate, pre-registered
`A PASS`). **B** — vars 0 / 126,768 / 0 / 0 / 0, 4 of 5 wrong (`RELATIVE-MISBEHAVES`): job one's
loop still terminated (vars[0] = 0) but its sum is garbage, and job two stored nothing.
**Grounds:** decides F-537 on silicon. The P2 Documentation's *Special SKIPF Branching Rules*
(`silicon-doc-text.txt:889`) require an absolute CALL address wherever the next instruction might be
skipped; this shows the rule is load-bearing, not advisory, and that the guide's corrected example
runs. *Limits:* one board, Rev C, cog execution under XBYTE (SKIPF patterns from EXECF); one body
layout; the failure mode of the relative form (where the call lands) was not traced, only its
effect. *Source:* `…/tests/test-f537-absolute-call-skip.spin2`.

*EF-093..EF-100 come from the P2KB close-out bench, round 1 (campaign `2026-10-p2kb-close-out`, run by
Stephen 2026-10-09, one board, Rev C, 200 MHz from the 20 MHz crystal, bare board, `pnut-ts -d` 1.55.8;
each `.bin` byte-identical to a build of the committed source). Each program was written by a fresh
agent, reviewed adversarially, fixed, and the fixes checked independently before the run; each printed
its readings before measuring and gated its verdict on in-run controls. Every verdict below was
re-derived from the raw log lines.*

### EF-093 · A live `WRPIN` that switches a running USB pair between drive and sniffer takes effect without a reset — `CONFIRMED` (documentary conflict decided)
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml`
*How proven:* `test-vo-f372-usb-wrpin-on-running-pair` (VO-J-032), pair P0/P1, full-speed host
(WXPIN `$CF5C`), nothing attached, the receiver sensing the pair's own output. Drive word `$76`
(TT = %01), sniffer word `$36` (TT = %00). Per round: control (WYPIN K, J, a 4-byte packet), live WRPIN
to sniffer then WYPIN J, live WRPIN back to drive then WYPIN K (a different line state from the one the
sniffer step left), a packet after, and a DIR-cycle reference doing the same changes through reset; 5
rounds. *Result (log `debug_261009-123836`, first run; `.bin` 17,574 bytes):* every gate held in every
round (control K = %010, J = %001, packet `$A5 $5A $3C $C3`; DIR-cycle back gives K; DIR-cycle sniffer
stable at SE0 %100, never J). Live sniffer status %100 = the DIR-cycle sniffer; live back-to-drive
%010 (K) — not a retained J; the packet after the live changes returned all 4 bytes, 5 of 5.
Pre-registered verdict printed: `SURVIVES`.
**Grounds:** decides F-372 (study S-324). The Hardware Manual's and Titus's "A new WRPIN can be done …
without resetting the smart pin" holds for this case; the P2 Documentation's general rule (configure with
DIR low, `silicon-doc-text.txt:3856`) is not required here. *Characterisation, not asked:* re-issuing
WXPIN on the running pair after the live changes left the next packet empty (n = 0) in 5 of 5 — a lead,
not a finding; it was not a question of this test. *Limits:* one pair, full speed, host mode, no
external device or resistors; live changes of TT only. *Source:* `…/tests/test-vo-f372-usb-wrpin-on-running-pair.spin2`.

### EF-094 · The 8-level hardware stack discards its OLDEST entry on a 9th push, and holds full 32-bit values — `CONFIRMED` (characterisation)
*KB:* `language/pasm2/concepts/stack_operations.yaml`; `language/pasm2/push.yaml`; `language/pasm2/pop.yaml`; `language/pasm2/call.yaml`; `language/pasm2/ret.yaml`
*How proven:* `test-vo-g028-hw-stack-overflow` (VO-J-031), no pins, PASM in cog 1; each arm after an
8-push poison prefill; 8 repetitions. *Result (log `debug_261009-123852`, first run; `.bin` 16,630
bytes):* all controls 8 of 8 (poison round trip; push 8 / pop 8 → v8..v1; push 8 / pop 9 → v8..v1 then
v1, the stated bottom copy). **Push v1..v9, pop 12 → v9 v8 … v2, then v2 v2 v2 v2**; push v1..v10, pop
12 → v10 … v3, then v3 v3; nine nested CALLs return through eight sites, the oldest return lost, then
repeat the bottom one. All deterministic (8 of 8), no poison value returned. Arms II, IIB and the
CALL/RET chain agree: `DROP-OLDEST`. **Width:** pushing `$A5A5_0001..$A5A5_0008` popped all 32 bits
unchanged, 8 of 8.
**Grounds:** G-028 and S-394. The P2 Documentation states the depth (8) and the under-run end ("bottom
value copied", `silicon-doc-text.txt:1149-1150`) but not the over-run end or the stored width; the
Datasheet gives only what CALL pushes, `{C, Z, 10'b0, PC[19:0]}` (`p2-datasheet-text.txt:1725`). The
KB's "22 bits (20-bit address + 2 flags)" (`stack_operations.yaml:58`) is wrong: entries hold 32 bits.
*Limits:* one board; PUSH/POP and CALL/RET in cog execution; values chosen to separate five models.
*Source:* `…/tests/test-vo-g028-hw-stack-overflow.spin2`.

### EF-095 · Streamer digital pin capture sustains one sample per clock in the 4-, 8- and 16-pin modes; an input filter of N flip-flops at tap 0 delays its lane by N + 1 clocks — `CONFIRMED` (characterisation)
*KB:* `architecture/streamer/pin-capture.yaml`; `architecture/smart_pins.yaml` (input filters)
*How proven:* `test-vo-j-005r-streamer-capture-ceiling-and-skew` (VO-J-005, reduced), pins P32–P47, base
P32 (group %100). Stimulus P32 = TRANSITION, one transition every 64 clocks; MON_R P33 (A = relative −1,
unfiltered), MON_F P34 (A = relative −2, takes filt0), NULL P35 low, P36–P47 held low. *Result (log
`debug_261009-123908`, first run; `.bin` 22,914 bytes; all gates passed):* CERT; gate A — six static
patterns per mode, every sample exact, lane N = P(32+N); gate O — 4-pin samples packed **low nibble
first**; C/D — the smart pin's own lane carries one edge (its completion flag) while a routed
neighbour carries the waveform (the documented IN rule); no buffer over-run in 98 captures.
**Ceiling (arm E):** 4-, 8- and 16-pin captures of 1024 samples at NCO 1:16, 1:8, 1:4, 1:2 and **1:1**
were EXACT in 4 of 4 repetitions at every rung (every edge interval = 64/N samples, all bytes written,
no LATE): `NO CEILING REACHED` — each mode sustained one sample per clock. **Skew (arm S):** both
monitors unfiltered → 0 clocks; filt0 at tap 0 with 2, 3, 5, 8 flip-flops → **3, 4, 6, 9 clocks**, rising
and falling alike, constant over 3 repetitions; engagement leg (5 flip-flops, tap 3 = every 8th clock)
→ 37 clocks. The program's pre-registered skew readings (N, N − 1) did not include N + 1, so it printed
`OTHER`; the raw delays are the finding.
**Grounds:** the two facts `pin-capture.yaml` records as NOT STATED (sustained rate; filter lane
delay). Arms A–D agree with the P2 Documentation (`silicon-doc-text.txt:1443-1456`, `:3706`).
*Limits:* 32-pin capture not run (needs more pins than the free set); 1024-sample bursts, one hub
pattern, no other cog loading the hub; one stimulus rate; tap 0 lengths plus one tap-3 point.
*Source:* `…/tests/test-vo-j-005r-streamer-capture-ceiling-and-skew.spin2`.

### EF-096 · LUT write-sharing carries `SETQ2` block loads, so a Spin2 cog's start-up image reaches an enabled partner; a COGINIT of the receiver resets its enable — `CONFIRMED` (characterisation)
*KB:* `architecture/lookup_ram.yaml`; `language/pasm2/setluts.yaml`
*How proven:* `test-vo-j-006-lut-share-block-load-and-spin2` (VO-J-006, arms D + F), no pins; each arm
from a fresh `COGEXEC_NEW_PAIR` with `SETLUTS #0` sent to both cogs; hub handshakes, 3 rounds. *Result
(log `debug_261009-123919`, first run; `.bin` 20,198 bytes):* controls all held (receiver at #0
unchanged 512/512; WRLUT arrives 4/4 and nothing else changes; the sender is not written by the
receiver; a block load with sharing off lands only in the sender). **D:** a `SETQ2` + `RDLONG` block
load into the sender's LUT arrives in the receiver, 128 of 128 and 64 of 64, every round —
`PROPAGATES`. **F1:** with the receiver enabled before a Spin2 sender is launched, the receiver's LUT
equals the sender's own dump at all 512 longs (the interpreter's start-up loads arrive); **F2:** enabled
after the launch, nothing earlier arrives (not retroactive); in both, the Spin2 sender's inline WRLUT
arrives 4/4. **S1:** after a COGINIT of the receiver, GETBRK D[26] reads 0 (it read 1 after SETLUTS #1)
and writes no longer arrive — the enable is reset. **S2:** a COGINIT of the sender leaves the
receiver's enable in force.
**Grounds:** the P2 Documentation says only "its local lookup RAM writes" (`silicon-doc-text.txt:493`)
and does not say whether block loads count or what a COGINIT does to the enable. *Limits:* one pair at a
time; cog execution; the timing of a write against a concurrent enable not explored. *Source:*
`…/tests/test-vo-j-006-lut-share-block-load-and-spin2.spin2`.

### EF-097 · In counter modes %01110, %01111, %10010–%10111 and ADC %11001, a Y written with WYPIN while DIR is low is in force after DIRH — `CONFIRMED` (documentary silence decided)
*KB:* `architecture/smart-pins/smart-pin-01110-count-a-edges-optional-b-dec.yaml`; `architecture/smart-pins/smart-pin-01111-count-highs-optional-dec.yaml`; `architecture/smart-pins/smart-pin-10010-time-x-a-events.yaml`; `architecture/smart-pins/smart-pin-10011-count-time-x-periods.yaml`; `architecture/smart-pins/smart-pin-10100-count-highs-x-periods.yaml`; `architecture/smart-pins/smart-pin-10101-count-ticks-in-x-clocks.yaml`; `architecture/smart-pins/smart-pin-10110-count-highs-in-x-clocks.yaml`; `architecture/smart-pins/smart-pin-10111-count-periods-in-x-clocks.yaml`; `architecture/smart-pins/smart-pin-11001-adc-external-clock.yaml`
*How proven:* `test-vo-j-028-y-written-dir-low-counter-modes` (VO-J-028), measured pin P4 with inputs
from P5/P6 through the relative-pin selectors (NCO sources), nothing attached. Per mode four arms × 5
rounds, each from a reset and a scrub of Y: Z (Y never written), B (Y written in reset), A (Y after
DIRH, control), A0 (the inactive value written after DIRH — separates the value from the act of
writing). *Result (log `debug_261009-123933`, first run; `.bin` 20,762 bytes):* every construction
control held (words decoded = symbol compositions; plain-pin path 4096/0 before and after; each source
in band before and after). In all nine modes A separated from Z, A0 matched Z (the write act alone
changes nothing), and **every B sample lay in A's range, none in Z's** — e.g. %10011 Z 1024 / B 512 /
A 512 / A0 1024; %11001 Z 116 / B 326 / A 326 / A0 116; %10010 (event timing, Y = 5) Z no event / B
4014 / A 4028 clocks. All deterministic over 5 rounds. Pre-registered summary: `ORDER-SAFE` for all
nine. (The clocks-to-IN observable of %10101/%10110 did not separate A from Z and was reported NOT
OBSERVABLE; their Z observable decided them.)
**Grounds:** decides F-386: the P2 Documentation states Y's reset behaviour for pulse, transition and
PWM but is silent for these modes (`silicon-doc-text.txt:4116-4254`, `:4387`); the KB's mode pages that
write Y before DIRH are order-safe. *Limits:* one board; one Y value pair per mode; internal routing
only. *Source:* `…/tests/test-vo-j-028-y-written-dir-low-counter-modes.spin2`.

### EF-098 · NCO duty %00111 with Y = 0 gives no output and raises no IN; the EF-013 frequency-mode result repeats — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00111-nco-duty.yaml`; `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`
*How proven:* measured inside `test-vo-j-028-y-written-dir-low-counter-modes` (VO-J-034), 5 rounds.
*Result (log `debug_261009-123933`):* duty Y = `$1999_999A` control: 400 high reads of 4096 and IN in
every round; **duty Y = 0: 0 high reads and no IN, 5 of 5**; frequency %00110 Y = `$1999_999A` control
2032 / IN; frequency Y = 0: 0 / no IN (EF-013 agrees).
**Grounds:** G-006's duty half: EF-013 measured %00110 only; for %00111 it was an inference from the
adder. *Limits:* one board; output read through a routed neighbour. *Source:* as EF-097.

### EF-099 · `COGATN` with the issuing cog's own bit raises that cog's attention event — `CONFIRMED` (documentary silence decided)
*KB:* `language/pasm2/cogatn.yaml`; `language/spin2/methods/cogatn.yaml`; `architecture/cog_attention.yaml`
*How proven:* `test-vo-s037-cogatn-self` (VO-J-030), no pins; detectors `POLLATN WC`, `JATN`, `SETQ` +
`WAITATN WC` (timeout) and Spin2 `POLLATN()`; per form and repetition a helper-cog strobe (control), a
self strobe and no strobe, flag cleared first; 8 repetitions. *Result (log `debug_261009-123949`, first
run; `.bin` 14,806 bytes):* controls held in every form (helper strobe 8 of 8, no strobe 0 of 8, clean
pre-clears, acks, tags). **Self strobe delivered 8 of 8 in all four forms** (14 / 16 / 24 clocks in
PASM — equal to the helper's strobe — and 344 in Spin2 against the helper's 352). Pre-registered verdict: `DELIVERED`.
**Grounds:** the P2 Documentation describes strobing other cogs (`silicon-doc-text.txt:2020`, `:2053`)
and does not exclude the issuing cog; now measured. *Limits:* one board; cog execution; the attention
interrupt path not tested (event flag only). *Source:* `…/tests/test-vo-s037-cogatn-self.spin2`.

### EF-100 · In PWM triangle and sawtooth, a zero base period (X[15:0]) or a zero frame count (X[31:16]) acts as 65,536 — `CONFIRMED` (documentary silence decided)
*KB:* `architecture/smart-pins/smart-pin-01000-pwm-triangle.yaml`; `architecture/smart-pins/smart-pin-01001-pwm-sawtooth.yaml`
*How proven:* `test-vo-s304-pwm-x-zero-fields` (VO-J-033), P4 never driven; frame time = interval
between the pin's own IN rises (SETSE1 + GETCT); 3 repeats per arm; controls before and after.
*Result (log `debug_261009-124012`, first run; `.bin` 16,030 bytes):* controls X = `$0010_0010` →
sawtooth 256 (offset 0), triangle 511 (offset −1), span 14, identical before and after. **Sawtooth
X = `$0004_0000` (base 0, frame 4) → 262,144 clocks (= 4 × 65,536); X = `$0000_0010` (frame 0, base 16)
→ 1,048,577 (= 65,536 × 16). Triangle → 524,288 and 2,097,152 (twice those).** Every repeat within
max(40, 1 %); pre-registered verdict `ZERO = 65,536` for all four.
**Grounds:** decides S-304; the P2 Documentation's "zero = 65,536" is stated only for the DAC/NCO modes
(`silicon-doc-text.txt:3925`). *Limits:* one board; one non-zero partner value per field. *Source:*
`…/tests/test-vo-s304-pwm-x-zero-fields.spin2`.

### EF-101 · A zero state is absorbing for `XORO32` and Spin2 `??`: with x = 0, `??x` returns 0 and x stays 0 — `CONFIRMED` (characterisation)
*KB:* `language/spin2/operators/op_rand.yaml`; `language/pasm2/xoro32.yaml`
*How proven:* `test-vo-s059-xoro-zero-seed` (VO-J-029), no pins; seeds 0, 1, `$DEADBEEF`, `$0001_0000` on
three paths — PASM `XORO32 x` / `MOV r,x`, Spin2 `??x` on a method local, and on an object VAR — 8 calls
each (result and state after every call), 8 repetitions, a marker seed iterated before every run.
*Result (log `debug_261009-125412`, 2026-10-09; `.bin` 14,806 bytes = the build):* controls all passed
— the three nonzero seeds deterministic 8 of 8, P = L = V in every field, every marker identical across
paths, the state moving. **Seed 0: all 8 results 0 and the state 0 after every call, on all three
paths, in 8 of 8 repetitions.** Pre-registered verdict: `ABSORBING`. (The first run, log
`debug_261009-124002`, gave NO VERDICT from a rig defect — its repeatability check compared the
per-repetition marker; its raw values are identical to this run's.)
**Grounds:** S-059. No ingested source gives the zero case: the P2 Datasheet names `XORO32`
(`p2-datasheet-text.txt:1557`), Spin2 v55 names `??` (`spin2-v55-text.txt:412`), and the v55 interpreter
implements `??` as `XORO32` then a copy (`Spin2_interpreter.spin2:319-320`). A `??` generator must not be
seeded with 0. *Limits:* one board; four seeds; 8 calls per seed (the period is not measured). *Source:*
`…/tests/test-vo-s059-xoro-zero-seed.spin2`.

*EF-102 comes from the close-out bench, round 2 (same campaign, run by Stephen 2026-10-09, same board and
conditions as round 1). The program was written by a fresh agent, reviewed adversarially, fixed, and the
fixes checked by a third agent; its verdict was re-derived from the raw record lines by a separate parse.*

### EF-102 · A WXPIN on a running USB pair takes effect with no reset: the baud it sets is in force for the next packet, which arrives intact — `CONFIRMED` (documentary claim decided)
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml`
*How proven:* `test-vo-j-035-usb-wxpin-on-running-pair` (VO-J-035), pair P0/P1, host mode, nothing
attached, the receiver sensing the pair's own output. Each arm: the documented start (DIRL, WRPIN
`$76`, WXPIN, DIRH), J driven and settled 4,000 clocks, then at a GETCT-marked site the arm's WXPIN step
(none in the controls), then one packet `SOP $A5 $5A $3C $C3` written at fixed deadlines for the speed
under test. A packet is GOOD when the 4 bytes arrive in order between SOP-in and EOP-in and the
first-to-fourth byte time is within ±25 % of 24 bit periods at that speed (FS 400, LS 3,203 clocks), so
the baud in force is measured, not assumed. Arms: re-issue the same word (FS, LS), FS→LS, LS→FS, FS→LS
then back to FS on the same pair, and FS→LS / LS→FS with no settle (~119 clocks from the WXPIN to the SOP
write); matched no-WXPIN controls at both speeds and both settles; negative controls (2-byte packet,
nothing sent, an FS pair written at the LS schedule); 5 rounds. *Result (log `debug_261009-145113`,
2026-10-09; `.bin` 30,214 bytes, byte-identical to a build of the committed source):* every gate held
(J before every arm and at every control baseline; every write within 48 clocks of its deadline,
largest 30; no log overflow). **All 15 arms 5 of 5: each WXPIN arm's packet was GOOD with its duration
in the new speed's window** (FS→LS arms 3,206 clocks in every round, LS→FS arms 398–416; expected
3,203 and 400), the controls GOOD, the mismatched
schedule not intact, the short and empty packets read as short and empty. Pre-registered verdict:
`SURVIVES`; the separate re-derivation from the 75 raw records gives the same.
*Observed, printed, not judged:* the DP pin's IN did not rise within 10,000 clocks after a fresh DIRH
in 70 of 75 arms (the J was written regardless), and rose in 8 clocks in all 5 D2 arms, which follow a
packet; at the baseline read just after an LS→FS WXPIN with no settle (arm SC) the steady bit (3) read 0
in 5 of 5, line J; at the same point after an FS→LS WXPIN (arm SB) the line read K once in 5, and that
packet was still GOOD.
**Grounds:** decides S-395. The P2 Documentation's "Once established, these settings can be changed
on-the-fly without resetting the USB smart pins" (`silicon-doc-text.txt:4581`) holds for the baud.
The empty packet after a re-issued WXPIN in VO-J-032's unjudged characterisation step (EF-093) does not
recur here: with the line driven to J first, every re-issue arm carried its packet. What emptied that
step's packet was not measured. The first run of this test (log `debug_261009-140053`) gave NO VERDICT
from a rig defect: its packets started from the host IDLE line, which with nothing attached reads SE0,
and none arrived. *Limits:* one board, Rev C; one pair, self-sensing; host mode only; D[14]
(FS/LS signalling) is not observable on a self-sensing pair, so "FS/LS mode changed" is NOT claimed, only
the baud (D[13:0]); the shortest WXPIN-to-packet gap tested is ~119 clocks; nothing attached, so no
device's view of the line. *Source:* `…/tests/test-vo-j-035-usb-wxpin-on-running-pair.spin2`.


### EF-103 · Under PNut v55 a SCOPE create named `Trace` (TRACE is a SPECTRO and BITMAP directive) does not open its window; a create identical to it but for the name `D` does — `CONFIRMED (PNut)`
*KB:* `language/spin2/statements/debug.yaml`
*How proven:* `probe-ch14-scope-create` (campaign `2026-07-debug-conflict-tests`), one program, one run. A TERM
log window, then six SCOPE creates, each given a channel by a separate message and fed the same sine wave:
`A` (`SIZE`), `B` (`SIZE` `SAMPLES`), `C` (`POS 460 0` `SIZE` `SAMPLES`), `D` (`POS 0 0` `SIZE 400 220`
`SAMPLES 256`), `E` (the same keywords in another order), and `Trace` (`POS 0 0` `SIZE 400 220` `SAMPLES 256`).
`D` and `Trace` are byte-identical apart from the name, so `D` is the control for `Trace`. *Result (Stephen,
recorded 2026-07-27 in the corrections register, F-228):* **`A` to `E` all opened; `Trace` did not.** The
compiler raised no error for the `Trace` create (CP-008).
*Date/rig:* 2026-07-26/27, real P2, PNut v55 on Windows (Stephen). *Not reproduced under pnut-term-ts:* a
2026-07-11 pnut-term-ts capture of a create line naming a window `Trace` shows a window titled "Trace - SCOPE",
so the two hosts differ on this name; PNut is the ground truth here.
**Grounds:** no ingested Parallax document states a naming rule for a DEBUG window. The result is one name on
one display type: it shows that a directive word used as a window name can leave the window unopened, and
nothing about any other name. *Limits:* one board; one name tried that is also a directive (`Trace`); the
other directives, colour, colour-mode and packed-mode words, a name of 30 or more characters, a digit-led name,
a name differing only in case, and a name reused after `CLOSE` were not run. The raw log is not versioned (the
program regenerates it). *Source:* `campaigns/2026-07-debug-conflict-tests/probe-ch14-scope-create.spin2`.

*EF-104 comes from the close-out bench, round 3 (same campaign, run by Stephen 2026-10-10, same board
and conditions as rounds 1 and 2). Its verdict and every raw 64-bit and distinguishing row were
re-derived off the board with an exact integer square root (Python `math.isqrt`): all 22 match.*

### EF-104 · `QSQRT` truncates: the root is the floor of the exact square root, for 32-bit and 64-bit inputs; Spin2 `SQRT` returns the same — `CONFIRMED` (documentary silence decided)
*KB:* `language/pasm2/qsqrt.yaml`; `language/spin2/operators/op_SQRT.yaml`
*How proven:* `test-vo-j-036-qsqrt-rounding` (VO-J-036), no pins, cog 0. Two paths: inline PASM
`QSQRT nl, nh` / `GETQX`, and the Spin2 `SQRT` operator. Cases: every N 0..16,383; N = i × 1,048,573 for
i = 0..4,095 (the 32-bit range); every N `$FFFF_FE00`..`$FFFF_FFFF`; eleven 64-bit inputs with a non-zero
upper long (QSQRT only). Each root is classified FLOOR / ROUND (nearest) / CEIL by a 64-bit QMUL classifier,
gated by 14 hand-checked rows (GATE C), and the QSQRT sweep ran twice (GATE R, repeatability).
*Result (log `debug_261010-161757`, 2026-10-10; `.bin` 11,848 bytes = the build):* GATE C passed; no
GATE R failure. **QSQRT: FLOOR holds for 21,003 of 21,003 cases** (ROUND 10,289, CEIL 133). **SQRT: FLOOR
holds for 20,992 of 20,992** (ROUND 10,282, CEIL 129). Pre-registered verdict `FLOOR` on both paths.
Examples: √2 → 1, √3 → 1, √8 → 2, √13 → 3, √24 → 4, √99 → 9, √`$FFFF_FFFF` → 65,535; 2^33 → 92,681 (exact
92,681.9); 2^63 → `$B504_F333`; 2^64 − 1 → `$FFFF_FFFF`; perfect squares (2^32, 2^34, 2^62,
(2^32 − 1)^2) exact.
**Grounds:** no ingested source states the rounding: the P2 Datasheet gives "Begin CORDIC square root of
{S, D}. GETQX retrieves root." (`p2-datasheet-text.txt:2027`), and the v55 interpreter compiles `SQRT x` to
`qsqrt x,#0` (`Spin2_interpreter.spin2` v55 `:220`). The integer root is the truncated root; code that
needs the nearest integer must round itself. *Limits:* one board; 21,003 inputs (every 32-bit N up to
16,383 and the top 512, a stride across the rest, eleven 64-bit N), not every input. *Source:*
`campaigns/2026-10-p2kb-close-out/tests/test-vo-j-036-qsqrt-rounding.spin2`.

### EF-105 · A 2-pin or 4-pin streamer capture reads from the pin its base names; a stopped cog's OUT and DIR no longer reach a pin; an NCO smart pin it configured keeps its mode, X and Y, and stops toggling only when no cog holds its DIR high — `CONFIRMED`
*KB:* `architecture/streamer/pin-selection.yaml`; `language/spin2/methods/cogstop.yaml`; `language/pasm2/concepts/basic-io.yaml`; `language/spin2/concepts/basic-io.yaml`; `architecture/smart_pins.yaml`; `architecture/decomposition/resource-ownership.yaml`; `architecture/cog_state.yaml`
*How proven:* `test-f361-f564-subpin-cogstop` (F-361, F-564, VO-J-005 arm B), bare board, P0–P2 and P32–P47. Capture: static levels at 1:16, each lane group carrying a value that names it, at every 4-pin base (32, 36, 40, 44) and every 2-pin base (32..46). Plain pin: cog 0 holds P0 with a 15 kΩ low, a worker drives it high. Smart pin: P1 runs NCO with `P_OE`, one transition per 100 µs, watched by P2 with A from relative −1, changes counted over 20 ms.
*Result (log `debug_261106-142849`, 2026-11-06; `.bin` 13,235 bytes = the build):* no gate failed.
- **Capture:** all-low and all-high read `$00` and `$FF` at every base. 4-pin bases read groups 0, 1, 2, 3 under the pattern and its complement; 2-pin bases read pairs 0..7. With the first two groups' levels swapped on purpose, base 36 read `$11` and base 34 read pair 0: the decoder reports a wrong base when there is one.
- **Plain pin:** no worker 0; worker alive 1, then 1 after 20 ms; worker stopped 0. Cog 0's own DIR stays high throughout, so this arm shows the worker's OUT gone.
- **Smart pin (changes in 20 ms):** nothing running 0; worker alive 200, 200; **worker stopped 0**, which shows the worker's DIR gone; cog 0 raises DIR by `DRVL`, with no WRPIN, WXPIN or WYPIN, **200**; the same after `WRPIN 0`, 0; cog 0 holding DIR 200, **worker stopped 200**; cog 0 drops DIR 0.

**Grounds:** F-361 holds. F-564 is answered. In the arm that holds DIR, COGSTOP leaves the smart pin running: what stops it is its DIR bit. *Limits:* one board. NCO only, with `P_OE`. Output toggling is what was observed, not the smart pin's internal state. Bases in P32..P47 only; other groups and the 1-pin and 8-pin families are EF-064 and EF-065. *Source:* `campaigns/2026-11-kb-findings/tests/test-f361-f564-subpin-cogstop.spin2`.

### EF-106 · `CALLD PA,#label` to a far hub label takes its 20-bit field as a byte offset: pnut-ts encodes an instruction count, so the compiler's word lands 1,006 bytes back, not on its label; a hand-encoded byte field lands on its label — `CONFIRMED`
*KB:* `language/pasm2/calld.yaml`; `language/pasm2/concepts/branch_addressing.yaml`
*How proven:* `test-contract-gaps-p1-instruction-flow` arm A, bare board, no pins, 200 MHz, built `pnut-ts -d`. A worker cog executes from hub three words, each reporting where it landed. Control: a far `CALL` to a label behind it, its field the label's byte distance. Word 1: the compiler's own `CALLD PA,#a_land_d` to a label 4,024 bytes back. Word 2: a hand-encoded `CALLD PA` whose 20-bit field is the byte distance to its label (−64). Every long of the stretch where word 1 would land if its field were bytes, and every long of the stretch where word 2 would land if its field were instructions, is `CALL #\HANDLER`, and the handler reports the address it was called from; so a miss names its landing. Premises checked before any verdict: each word's form and field against its label's distance, the handler still in place.
*Result (log `debug_261109-123208`, 2026-11-09; `.bin` 27,654 bytes = the build, source as committed in `e9d2df58`. Since that log the tracked program changed arm D's expected constant and its end-of-session line; re-runs `debug_261109-124537` and `debug_261109-124618`, `.bin` 27,638 bytes, gave the same verdicts for arms A to C and E to H):*
- **Words:** control `$FDBF_F048`; compiler's CALLD `$FE1F_FC12` (field `$FFFF_FC12`, −1,006); hand-encoded CALLD `$FE1F_FFC0` (field `$FFFF_FFC0`, −64).
- **Control far CALL:** finished; landed on its label (marker 1).
- **Word 1 (compiler):** finished; landed in the sled (marker 4); sled return `$0000_263E`, so the landing is `$0000_263A`, the address the rig predicted for the field read as bytes (`$0000_263A`); its label is at `$0000_1A70`.
- **Word 2 (hand-encoded bytes):** finished; landed on its label (marker 3).
- Rig verdict: BYTES.

**Grounds:** the Silicon Doc's hub-to-hub relative `JMP` example gives the field in bytes (`silicon-doc-text.txt:748`, `JMP #hub '$FD9FFFEC`, −20 for a label 20 bytes back). The instruction table gives `CALLD PA/PB/PTRA/PTRB,#{\}A` as "If R = 1 then PC += A, else PC = A" (instruction CSV line 430); neither line, nor `silicon-doc-text.txt:717` or `:5424`, gives the unit of A for `CALLD`. pnut-ts's encoding of the field as an instruction count is a compiler behavior, measured here. *Limits:* one board. `CALLD PA` with a 20-bit relative immediate, executed from hub; the PB, PTRA and PTRB forms and cog-executed `CALLD` are not measured; the control is a far `CALL`, not a far `JMP`. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p1-instruction-flow.spin2`.

### EF-107 · A backward `DJNZ x,##label` (AUGS + DJNZ, the compiler's 18-bit count) misses its label in cog execution, landing in hub at PC plus the field taken positive, and lands on its label in hub execution — `CONFIRMED`
*KB:* `language/pasm2/djnz.yaml`; `language/pasm2/concepts/branch_addressing.yaml`; cited as the DJNZ result only, each file stating its own backward `##` form as not documented and not run: `language/pasm2/djz.yaml`, `language/pasm2/djf.yaml`, `language/pasm2/djnf.yaml`, `language/pasm2/ijz.yaml`, `language/pasm2/ijnz.yaml`, `language/pasm2/tjz.yaml`, `language/pasm2/tjnz.yaml`, `language/pasm2/tjf.yaml`, `language/pasm2/tjnf.yaml`, `language/pasm2/tjs.yaml`, `language/pasm2/tjns.yaml`, `language/pasm2/tjv.yaml`, `language/pasm2/callpa.yaml`, `language/pasm2/callpb.yaml`, `language/pasm2/jint.yaml`, `language/pasm2/jnint.yaml`, `language/pasm2/jct1.yaml`, `language/pasm2/jnct1.yaml`, `language/pasm2/jct2.yaml`, `language/pasm2/jnct2.yaml`, `language/pasm2/jct3.yaml`, `language/pasm2/jnct3.yaml`, `language/pasm2/jse1.yaml`, `language/pasm2/jnse1.yaml`, `language/pasm2/jse2.yaml`, `language/pasm2/jnse2.yaml`, `language/pasm2/jse3.yaml`, `language/pasm2/jnse3.yaml`, `language/pasm2/jse4.yaml`, `language/pasm2/jnse4.yaml`, `language/pasm2/jpat.yaml`, `language/pasm2/jnpat.yaml`, `language/pasm2/jfbw.yaml`, `language/pasm2/jnfbw.yaml`, `language/pasm2/jxmt.yaml`, `language/pasm2/jnxmt.yaml`, `language/pasm2/jxfi.yaml`, `language/pasm2/jnxfi.yaml`, `language/pasm2/jxro.yaml`, `language/pasm2/jnxro.yaml`, `language/pasm2/jxrl.yaml`, `language/pasm2/jnxrl.yaml`, `language/pasm2/jatn.yaml`, `language/pasm2/jnatn.yaml`, `language/pasm2/jqmt.yaml`, `language/pasm2/jnqmt.yaml`
*How proven:* `test-contract-gaps-p1-instruction-flow` arm B, bare board, no pins. The same pair of words (AUGS, DJNZ) is assembled once in cog RAM and once in hub: a loop of 300 longs ending in `DJNZ x,##top`, x starting at 2, so a landing on the label gives two passes and x = 0. Cog landing as-is is predicted at PC plus the field taken as a positive offset; a hub sled at that address (and a LUT filled with `CALL #\lutsled`) reports any landing there. Controls: a forward `##` DJNZ and a near 9-bit DJNZ, each in cog and in hub. Premises: both words hold the 18-bit instruction count, the handler is in place.
*Result (log `debug_261109-123208`, 2026-11-09; `.bin` 27,654 bytes = the build, source as committed in `e9d2df58`. Since that log the tracked program changed arm D's expected constant and its end-of-session line; re-runs `debug_261109-124537` and `debug_261109-124618`, `.bin` 27,638 bytes, gave the same verdicts for arms A to C and E to H):*
- **Words:** cog AUGS `$FF00_01FF`, DJNZ `$FB6E_6CD1`; hub AUGS `$FF00_01FF`, DJNZ `$FB6E_6CD1`. Field, both: `$0003_FED1` (18-bit count, −303). Cog landing predicted as-is: `$0004_0004`.
- **Controls, cog and hub:** finished; y 1, forward misses 0, near count 2 in both.
- **Cog, backward:** finished; landed in the hub sled (marker 4), sled return `$0004_0008`, so the landing is `$0004_0004`, the predicted address; passes 1, x 1. Rig verdict: MISSES.
- **Hub, backward:** finished; landed on its label (marker 7); passes 2, x 0. Rig verdict: LANDS ON ITS LABEL. The rig shows the landing and the field; it does not separately show the arithmetic behind the hub landing, so why it lands is not established.

**Grounds:** the Silicon Doc shows `DJNZ register,##far_away` as a form (`silicon-doc-text.txt:5575`) and lists DJNZ with the 9-bit relative immediate (`:5566`); the instruction table gives "Decrement D and jump to S** if result is not zero" (instruction CSV line 193). None of these lines says what the augmented field means in cog execution or that the two domains differ. *Limits:* one board. A backward `DJNZ D,##label` of 300 instructions, 18-bit count, one register. Cog execution is the cog-RAM loop at cog address `$004`; hub execution is the same words in hub. Other instructions in the `##` branch family, other distances, and `DJNZ` to a label ahead beyond the control are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p1-instruction-flow.spin2`.

### EF-108 · A pending `SETQ` is consumed by an instruction that is cancelled, by a false condition or by `SKIP`: the next `RDLONG` transfers one long, not four — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`
*How proven:* `test-contract-gaps-p1-instruction-flow` arm C, bare board, no pins, cog execution. Four registers hold a sentinel; `SETQ #3`, one cancelled `MOV x,#n`, then `RDLONG` from four hub longs. Four registers changed = the SETQ survived; one changed = it was consumed. Two cancelled forms: `IF_C MOV` with C cleared by `MODC _CLR WC`, and a `MOV` skipped by `SKIP #%10` issued before the SETQ. Controls: `SETQ #3` adjacent to `RDLONG` changes 4; a plain `RDLONG` changes 1. Premise: the cancelled MOV's x was cleared first and must still be 0.
*Result (log `debug_261109-123208`, 2026-11-09; `.bin` 27,654 bytes = the build, source as committed in `e9d2df58`. Since that log the tracked program changed arm D's expected constant and its end-of-session line; re-runs `debug_261109-124537` and `debug_261109-124618`, `.bin` 27,638 bytes, gave the same verdicts for arms A to C and E to H):*
- **Registers changed (adjacent, plain, false condition, SKIP):** 4, 1, 1, 1. Registers after the false-condition and SKIP cases: `$C0DE_0001` then three sentinels `$5E5E_5E5E`.
- **Cancelled MOV's x, both cases:** 0 (the instruction did not execute).
- Rig verdicts: CONSUMED, for the false condition and for SKIP.

**Grounds:** the Silicon Doc says the value written by SETQ/SETQ2 persists until the events it lists, which do not include a cancelled instruction, and that it "shields the next instruction from interruption" (`silicon-doc-text.txt:1181-1187`, `:1196`); it does not say what a cancelled next instruction does to the block-transfer count. *Limits:* one board. Cog execution; the prefix tested is the `RDLONG` block count (`SETQ #3` then `RDLONG` into registers). The Q register's value after the cancelled instruction was not read; other SETQ consumers (`COGINIT`, `QDIV`, `MUXQ`, `WAITxxx`) and other cancelled instruction kinds are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p1-instruction-flow.spin2`.

### EF-109 · `CALLA`/`RETA`, `CALLB`/`RETB` and `CALLD PA`/`JMP PA` do not suspend a skip pattern; `CALL`/`RET` does — `CONFIRMED`
*KB:* `language/pasm2/concepts/instruction_skipping.yaml`
*How proven:* `test-contract-gaps-p1-instruction-flow` arm E, bare board, no pins, cog execution. `SKIP #%101` issued before a call form: bit 0 cancels an `ADD pre,#1` (pattern in force), bit 1 is the call, bit 2 cancels the next instruction. The subroutine adds 16 then 32 to `sub`; the code after the call adds 1, 2, 4, 8 to `main`. Sums: 48/14 = skipping suspended in the subroutine and resumed after the return; 32/15 = the subroutine's first ADD was skipped and nothing after the return. After the last ADD, `GETBRK D WC` gives the CALL depth since SKIP in D[31:28]. Forms: `CALL #\sub`/`RET` (control), the same instructions inline with no call (control), `CALLA #\sub`/`RETA` (hub stack at PTRA), `CALLB #\sub`/`RETB` (hub stack at PTRB), `CALLD PA,#\sub`/`JMP PA`. Premises: the bit-0 marker is 0; a control with a non-zero depth is a RIG FAIL.
*Result (log `debug_261109-123208`, 2026-11-09; `.bin` 27,654 bytes = the build, source as committed in `e9d2df58`. Since that log the tracked program changed arm D's expected constant and its end-of-session line; re-runs `debug_261109-124537` and `debug_261109-124618`, `.bin` 27,638 bytes, gave the same verdicts for arms A to C and E to H):*

| Form | sub | main | marker | GETBRK D | depth |
|---|---|---|---|---|---|
| CALL/RET (control) | `$30` (48) | `$0E` (14) | 0 | `$0800_000E` | 0 |
| inline (control) | `$20` (32) | `$0F` (15) | 0 | `$0800_000E` | 0 |
| CALLA/RETA | `$20` | `$0F` | 0 | `$0800_000E` | 0 |
| CALLB/RETB | `$20` | `$0F` | 0 | `$0800_000E` | 0 |
| CALLD PA/JMP PA | `$20` | `$0F` | 0 | `$0800_000E` | 0 |

Each of the three forms read as the inline control did. Rig verdicts: NOT SUSPENDED, for all three.

**Grounds:** the Silicon Doc states the rule for the three forms it names: "a CALL/CALLPA/CALLPB that is not skipped will execute all its nested subroutines normally, with the skipping sequence resuming after the returning RET/_RET_" (`silicon-doc-text.txt:791`), and the GETBRK depth field "skipping suspended if not %0000" (`:2563`). It does not name `CALLA`, `CALLB` or `CALLD`. *Limits:* one board. Cog execution; pattern `%101` only, one call per pattern; absolute (`#\`) branch forms; the `CALLA`/`CALLB` stacks in hub. `CALLPA`/`CALLPB`, the subroutine executing a second call, hub execution and `SKIPF` are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p1-instruction-flow.spin2`.

### EF-110 · `ALTD`, `ALTS` and `ALTR` do not apply to the instruction after one that `SKIP` cancels — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`
*How proven:* `test-contract-gaps-p1-instruction-flow` arm F, bare board, no pins, cog execution. For each of ALTD, ALTS, ALTR (index 2, immediate base `#f_b0`, four registers base[0..3] = `$BA5E_0000..3`, x = `$777`, y = `$999`), three layouts: the ALT then its target directly (control); the ALT, an executed `ADD mark,#1`, then the target (control: the ADD takes the ALT, with its own signature); the same layout with `SKIP #%10` issued first, so the ADD is cancelled (the case under test). Targets: `MOV x,#7` (ALTD), `MOV x,y` (ALTS), `ADD x,#7` (ALTR). Premise: in the skip case mark must be 0 and the ADD's signature absent.
*Result (log `debug_261109-123208`, 2026-11-09; `.bin` 27,654 bytes = the build, source as committed in `e9d2df58`. Since that log the tracked program changed arm D's expected constant and its end-of-session line; re-runs `debug_261109-124537` and `debug_261109-124618`, `.bin` 27,638 bytes, gave the same verdicts for arms A to C and E to H):* base[2], x, mark after each layout (nothing between / ADD executed / ADD skipped):
- **ALTD:** `$0000_0007 $0000_0777 $0000_0000` / `$BA5E_0003 $0000_0007 $0000_0000` / `$BA5E_0002 $0000_0007 $0000_0000`. Classes 1, 3, 2.
- **ALTS:** `$BA5E_0002 $BA5E_0002 $0000_0000` / `$BA5E_0002 $0000_0999 $0000_01AE` / `$BA5E_0002 $0000_0999 $0000_0000`. Classes 1, 3, 2.
- **ALTR:** `$0000_077E $0000_0777 $0000_0000` / `$0000_0001 $0000_077E $0000_0000` / `$BA5E_0002 $0000_077E $0000_0000`. Classes 1, 3, 2.
- Class 1 = the ALT applied to the target; 3 = the executed ADD took it; 2 = it did not apply (the target acted on its own fields). Rig verdicts: DOES NOT APPLY past the skipped instruction, for all three.

**Grounds:** the Silicon Doc describes each ALT as substituting into "the next instruction's" field (`silicon-doc-text.txt:513`, `:522-543`); it does not say what happens when the next instruction is cancelled. The executed-ADD layout is a rig control: the ADD takes the ALT. *Limits:* one board. Cog execution; one cancelled instruction between ALT and target; `SKIP` only (not a false condition); the three ALTs with an immediate base. Whether the ALT is consumed by the cancelled instruction or dropped is not distinguished; ALTI, ALTSN/ALTSB/ALTSW/ALTGN/ALTGB/ALTGW and ALTx before a branch are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p1-instruction-flow.spin2`.

### EF-111 · `_RET_ SETQ2 #$A5` at the end of an XBYTE routine leaves Q at `$A5` for the next bytecode's routine — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`; `language/pasm2/concepts/special_registers.yaml`; `architecture/xbyte_engine.yaml`
*How proven:* `test-contract-gaps-p1-instruction-flow` arm G, bare board, no pins, cog execution. XBYTE started with `_RET_ SETQ #$A4` (7-bit index, table at LUT `$080`), a 3-entry bytecode table in LUT, the bytes 0, 1, 2, 2 in hub. Bytecode 0's routine ends `_RET_ SETQ2 #$A5`; bytecode 1's routine begins `MUXQ qx,##$FFFFFFFF` after `MOV qx,#0`, which reads Q; bytecode 2 leaves XBYTE. Controls: adjacent `SETQ #$A5` then `MUXQ` reads `$A5`; `MUXQ` after a `QDIV` with no SETQ reads 0. Premises: both routines ran, the table long XBYTE read for bytecode 1 differs from `$A5` and 0.
*Result (log `debug_261109-123208`, 2026-11-09; `.bin` 27,654 bytes = the build, source as committed in `e9d2df58`. Since that log the tracked program changed arm D's expected constant and its end-of-session line; re-runs `debug_261109-124537` and `debug_261109-124618`, `.bin` 27,638 bytes, gave the same verdicts for arms A to C and E to H):* controls: adjacent MUXQ `$0000_00A5`, after QDIV `$0000_0000`; table long `$0000_012C`. Routines ran: bytecode 0 once, bytecode 1 once. **Next routine's MUXQ read `$0000_00A5`.** Rig verdict: LEFT.

**Grounds:** the Silicon Doc says `_RET_ SETQ2 {#}D` alters the XBYTE mode for the next bytecode only (`silicon-doc-text.txt:969`) and that a SETQ value persists until the events it lists (`:1181-1187`); neither says what Q holds in the routine that follows. *Limits:* one board. XBYTE with the 7-bit-index mode and LUT table `$080`, `SETQ2 #$A5` as the routine's `_RET_` instruction, the next routine's first instruction reading Q; other XBYTE modes, `SETQ` (not `SETQ2`), routines of more than one instruction before the read are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p1-instruction-flow.spin2`.

### EF-112 · `TRGINT1` executed under `STALLI` is held: the interrupt branches only after `ALLOWI`, unlike the instruction table's "regardless of STALLI mode" — `CONFIRMED`
*KB:* `language/pasm2/trgint1.yaml`; `language/pasm2/trgint2.yaml`; `language/pasm2/trgint3.yaml`; `language/pasm2/stalli.yaml`
*How proven:* `test-contract-gaps-p1-instruction-flow` arm H, bare board, no pins, cog execution. INT1 set up with `SETINT1 #0` and an ISR that adds 1 to a counter and ends `RETI1`. Controls: 16 NOP longs with no trigger count 0; `TRGINT1` under ALLOWI then 16 NOP longs counts 1. Test: `STALLI`, `TRGINT1`, `GETBRK D WCZ`, 16 NOP longs, count read; then `ALLOWI`, 16 NOP longs, count read. Premise: `GETBRK` D[1] is 0 in the ALLOWI control and 1 just after `STALLI` and `TRGINT1`.
*Result (log `debug_261109-123208`, 2026-11-09; `.bin` 27,654 bytes = the build, source as committed in `e9d2df58`. Since that log the tracked program changed arm D's expected constant and its end-of-session line; re-runs `debug_261109-124537` and `debug_261109-124618`, `.bin` 27,638 bytes, gave the same verdicts for arms A to C and E to H):* ISR counts (no trigger, ALLOWI trigger, STALLI before ALLOWI, after ALLOWI): `0, 1, 0, 1`. GETBRK D (ALLOWI control, after STALLI and TRGINT1): `$0000_0000`, `$0000_000A` (bit 1 clear, then set). Rig verdict: HELD.

**Grounds:** the instruction table's text for `TRGINT1` is "Trigger INT1, regardless of STALLI mode." (instruction CSV line 328), and the Silicon Doc says STALLI "can be used to hold off INT1, INT2 and INT3 interrupt branches indefinitely" (`silicon-doc-text.txt:2272`). The measured fact: the trigger under STALLI is not lost and does not branch until ALLOWI, within the 16-NOP window sampled. Parallax's documents also give "regardless of STALLI mode"; read as "the trigger is registered", it agrees, read as "the branch happens", it does not. *Limits:* one board. INT1 only (TRGINT2 and TRGINT3 carry the same table wording and are not measured); the count sampled after 16 NOP longs; one trigger. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p1-instruction-flow.spin2`.

### EF-113 · `COGINIT` of a running cog, of a stopped cog and of the cog itself resets DIR, OUT, C, Z, a pending skip pattern and a REP; PA and PB take the loaded image's values; Q reads `$1F7`; the lookup RAM long and the CT1 target survive; the stack is not cleared, and what its eight pops hold is shown, not explained — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`; `architecture/system-registers/complete-system-registers-index.yaml`; `architecture/system-registers/dira-dirb-registers.yaml`
*How proven:* `test-contract-gaps-p2-cog-lifecycle` arm I, bare board, nothing attached, pins P0..P2 only, 200 MHz, built `pnut-ts -d`. One image is both the dirtier and the reader. The reader's first instructions capture: a skip detector (eight `ADD`s of 1..128), C, Z, PA, PB, Q (by `MUXQ`), a REP detector (an `ADD` inside a three-instruction block), DIRA, OUTA, a LUT long, eight `POP`s, and whether CT1 fires within a 5 ms window. Baseline: the reader started in cog 7, never used since boot. Dirty state, set in cog 6: DIR `%011`, OUT `%101`, C = Z = 1, eight pushes `$5A00_0001..8`, PA, PB, Q, one LUT long, CT1 target 2 ms ahead; plus, per variant, a pending skip pattern held by a loop or a REP held over `$010..$012`. Scenarios: cog 0 restarts the running dirty cog (100 µs after it reports ready), cog 0 stops it and then restarts it, and the cog restarts itself. Control: the dirtier jumps into its own reader with no `COGINIT`; every class must read dirty. Premises: skip heartbeat moving and the pending-1 ADD not run; REP count moving and the REP not run out; the self-restart's REP passes twice and the last count is 2.
*Result (log `debug_261109-123239`, 2026-11-09; `.bin` 22,506 bytes = the build):* no gate failed; the plain-jump control read every class dirty.
- **Baseline (never-used cog):** skip detector `$FF`; C 0, Z 0; PA `$1A6E_00A1`, PB `$1A6E_00B1` (the image's longs at `$1F6`, `$1F7`); Q `$0000_01F7`; REP count 1; DIR 0; OUT 0; LUT `$081D_28A8`; pops all `$0000_0000`.
- **Plain jump (control, dirty):** skip detector `$00`; C 1, Z 1; PA `$DA00_00A1`, PB `$DA00_00B1`; Q `$DA00_0051`; REP count `$0A`; DIR `$3`; OUT `$5`; LUT `$DA00_0071`; CT1 fired 18 clocks after the target; pops `$5A00_0008, 07, 06, 05, 04, 03, 02, 01`.
- **Running, stopped, itself (all three alike):** skip detector `$FF` (nothing skipped); C 0, Z 0; PA `$1A6E_00A1`, PB `$1A6E_00B1`; Q `$0000_01F7`; REP count 1; DIR 0; OUT 0; **LUT `$DA00_0071`** (survives); **CT1 fired** 16 (running), 12 (stopped), 8 (itself) clocks after the dirty target (survives). The skip and REP premises held in all three, the REP had not run out.
- **Stack, raw pops 1..8:** running `$C000_0059, $5A00_0008, 07, 06, 05, 04, 03, 02`; stopped `$0000_0000, $C000_0059, $5A00_0008, 07, 06, 05, 04, 03`; itself `$C000_005F, $5A00_0008, 07, 06, 05, 04, 03, 02`. Rig verdict OTHER in all three (not the baseline's zeros, not the eight pushes). Most pushed values remain, displaced. Source of the extra values `$C000_0059`, `$C000_005F` and the leading 0: from the listing (`i_dp` at cog `$041`, held `jmp #$` at `$058`, self `COGINIT` at `$05D`) the image contains no `CALL`, `CALLPA` or `CALLPB`, and no `PUSH` runs between the eight dirty `PUSH`es and the reader's `POP`s, so `$C000_0059`, `$C000_005F` and the 0 come from no instruction in the program. `$C000_0059` reads as C and Z (both 1) with `$059`, just past the held `JMP`; `$C000_005F` as C and Z with `$05F`, two past the `COGINIT`. What writes those entries, and in the stopped case whether `COGSTOP` or `COGINIT` wrote which, is not established. The stack is not cleared.

**Grounds:** the lines of the Silicon Doc on COGINIT (`silicon-doc-text.txt:366-418`, `:1187`) give the start modes, that PTRA takes the SETQ value, and that Q is zeroed when the executing cog has no SETQ; none lists DIR, OUT, C, Z, a skip pattern, a REP, the lookup RAM, the stack or CT1 as reset or kept. `:452-453` list `$1F6`, `$1F7` as PA and PB, cog RAM. *Limits:* one board. A `COGINIT` that loads from hub (D[5] = 0) into cog 6, with an image whose longs at `$1F6`, `$1F7` are known; the baseline is cog 7; pins P0..P2; one LUT long; CT1 only among events; one skip pattern (eight pending 1s) and one REP form. The self-restart's skip case shows the pattern cancelling two instructions before the `COGINIT`; that its later 1-bits were still pending at the `COGINIT` follows from the pattern loaded, not from a measurement. A `COGINIT` that starts without loading, PTRA and PTRB, other events, the LUT beyond one long, and interrupts are not measured. The 8-deep stack wraps, so a surviving pointer cannot be told from surviving RAM. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p2-cog-lifecycle.spin2`.

### EF-114 · A cog's OUT is gated by its own DIR: another cog's DIR does not let it reach a pin, in either direction — `CONFIRMED`
*KB:* `architecture/io_pin_timing.yaml`; `architecture/cog_state.yaml`; `language/pasm2/concepts/basic-io.yaml`; `language/spin2/concepts/basic-io.yaml`; `architecture/smart_pins.yaml`; `architecture/decomposition/resource-ownership.yaml`; `architecture/decomposition/decomposition-glossary.yaml`; `language/pasm2/special-registers.yaml`
*How proven:* `test-contract-gaps-p2-cog-lifecycle` arm J, bare board, pin P0 only, plain pin (`WRPIN P0,0`), nothing attached. Cog 0 reads P0 three times 100 µs apart, with cog 0 and a worker cog each setting DIR and OUT on P0 and reading them back. Controls: cog 0 DIR 1 OUT 0 alone reads 0; a worker DIR 1 OUT 1 alone reads 1; a worker DIR 1 OUT 0 alone reads 0; cog 0 DIR 1 OUT 1 alone reads 1. Measure: cog 0 DIR 1 OUT 0 with a worker DIR 0 OUT 1; then cog 0 DIR 0 OUT 1 with a worker DIR 1 OUT 0. A pin that read 1 would mean DIR and OUT combine across cogs independently.
*Result (log `debug_261109-123239`, 2026-11-09; `.bin` 22,506 bytes = the build):* controls (cog 0 drives 0, worker drives 1, worker drives 0, cog 0 drives 1): `0, 1, 0, 1`. Measure: worker OUT 1 under cog 0's DIR: **0**; cog 0 OUT 1 under the worker's DIR: **0**. Every read agreed across the three samples. Rig verdicts: GATED, both ways.

**Grounds:** the Silicon Doc says "an I/O pin's output enable is controlled by its DIR bit and its output state is controlled by its OUT bit" (`silicon-doc-text.txt:3706`) and that the smart-pin buses are OR'd "in the same way DIR and OUT bits are OR'd before going to the pins" (`:3725`). That wording does not say whether one cog's OUT counts when only another cog's DIR is high; the measurement says it does not. *Limits:* one board. P0, a plain pin with no smart-pin mode, no pull, nothing attached; two cogs; each cog's DIR and OUT set as single bits. Smart-pin modes, three or more cogs, other pins, and a pull-up or pull-down are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p2-cog-lifecycle.spin2`.

### EF-115 · `GETQX` then `GETQX`, and `GETQY` then `GETQY`, each return result 2 on the second read; `GETQX` then `GETQY` returns result 1's Y on the second — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `language/pasm2/getqx.yaml`; `language/pasm2/getqy.yaml`
*How proven:* `test-contract-gaps-p2-cog-lifecycle` arm K, bare board, no pins. `QMUL k,##$FFFF_FFFF` gives X = −k and Y = k − 1, so each value names its k. Two results queued (k = 3 then 5), then two reads. Controls: four `QMUL`s (k 3, 5, 7, 9) then four `GETQX` read k 3, 5, 7, 9 in order; two `QMUL`s then `GETQY`, `GETQX`, `GETQY`, `GETQX` read Y3, X3, Y5, X5.
*Result (log `debug_261109-123239`, 2026-11-09; `.bin` 22,506 bytes = the build):* control X stream `$FFFF_FFFD, $FFFF_FFFB, $FFFF_FFF9, $FFFF_FFF7` (−3, −5, −7, −9); control Y X Y X `$0000_0002, $FFFF_FFFD, $0000_0004, $FFFF_FFFB`. Measured pairs: GETQX, GETQX `$FFFF_FFFD, $FFFF_FFFB` (X of result 1, X of result 2); GETQX, GETQY `$FFFF_FFFD, $0000_0002` (X of result 1, Y of result 1); GETQY, GETQY `$0000_0002, $0000_0004` (Y of result 1, Y of result 2). Rig verdicts: GETQX then GETQX RETIRED; GETQX then GETQY NOT RETIRED; GETQY then GETQY RETIRED.

**Grounds:** the instruction table gives `GETQX` as "Retrieve CORDIC result X into D. Waits, in case result not ready" and `GETQY` likewise (instruction CSV lines 282-283); the Silicon Doc says results "will be available via the GETQX and GETQY instructions" (`silicon-doc-text.txt:3315`). Neither says which read retires a result. *Limits:* one board. Two queued `QMUL` results; the orders GETQX GETQX, GETQY GETQY, GETQX GETQY, and GETQY GETQX GETQY GETQX only. In these orders X and Y advance independently; no claim is made for other orders, for reads interleaved with new commands, or for CORDIC commands other than `QMUL`. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p2-cog-lifecycle.spin2`.

### EF-116 · `QDIV` with a quotient over 32 bits: in two measured cases it returned Q = `$FFFF_FFFE` and a remainder that is not the true remainder; neither the low 32 bits nor `$FFFF_FFFF` — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `language/pasm2/qdiv.yaml`
*How proven:* `test-contract-gaps-p2-cog-lifecycle` arm L, bare board, no pins. `SETQ` supplies the high long of the numerator (`QDIV D,S` divides {Q:D} by S). Controls: 1000 / 3; `SETQ #1` with D = 0 over 4 ({1,0}/4); `SETQ $1234_5678` with D = 7 over 0. Test: `SETQ #3`, D = 7 over 2 (true quotient `$1_8000_0003`, remainder 1); `SETQ #5`, D = 11 over 4 (true quotient `$1_4000_0002`, remainder 3). Premise: neither quotient is 3 or 2, so the SETQ high long is seen.
*Result (log `debug_261109-123239`, 2026-11-09; `.bin` 22,506 bytes = the build):* no premise failed; controls passed.
- **Controls (quotient, remainder):** 1000/3 = `$0000_014D`, `$0000_0001`; {1,0}/4 = `$4000_0000`, `$0000_0000`; {`$1234_5678`,7}/0 = `$EDCB_A987`, `$0000_0007`.
- **{3,7} / 2 (true `$1_8000_0003` r 1):** Q = `$FFFF_FFFE`, R = `$0000_000B`.
- **{5,11} / 4 (true `$1_4000_0002` r 3):** Q = `$FFFF_FFFE`, R = `$0000_0013`.
- Rig verdicts: quotient OTHER, remainder OTHER.

**Grounds:** the Silicon Doc divides "{Q:D} by S" and reads quotient and remainder with `GETQX`/`GETQY` (`silicon-doc-text.txt:3331-3346`); the instruction table gives "{SETQ value or 32'b0, D} / S" (instruction CSV line 236). Neither states what happens when the quotient does not fit in 32 bits. *Limits:* one board. Two cases only, both with a non-zero SETQ high long; no rule is derived from them. Other numerators and divisors, `QFRAC`, and the signed forms are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p2-cog-lifecycle.spin2`.

### EF-117 · `GETQX` with no result pending returns the last result it read, in 2 clocks, and sets the CORDIC-empty flag — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `language/pasm2/getqx.yaml`
*How proven:* `test-contract-gaps-p2-cog-lifecycle` arm M, bare board, no pins. A back-to-back `GETCT` pair gives the overhead (2 clocks). `QMUL 3,##$FFFF_FFFF`, then a `GETQX` timed by `GETCT` before and after (pending read), then a second `GETQX` the same way with nothing pending (empty read), each followed by `POLLQMT WC` (C = the empty flag). The same again with `QMUL 5,...`, so the two empty reads follow different results. Premises: overhead 2; each pending read waits (more than 2 clocks), names its result and leaves the empty flag clear; each empty read sets the flag.
*Result (log `debug_261109-123239`, 2026-11-09; `.bin` 22,506 bytes = the build):* GETCT pair overhead `$0000_0002`. Pending reads: `$FFFF_FFFD` in `$34` (52) clocks, flag 0; `$FFFF_FFFB` in `$34` clocks, flag 0. **Empty reads:** `$FFFF_FFFD` in 2 clocks, flag 1; `$FFFF_FFFB` in 2 clocks, flag 1. Clocks are the timed interval less the 2-clock overhead. Rig verdicts: value STALE; clocks 2.

**Grounds:** the Silicon Doc: "If you ever attempt to read results when none are available and none are in progress, GETQX/GETQY will only take two clocks and the QMT (CORDIC empty) event flag will be set" (`silicon-doc-text.txt:3413`); the clocks and the flag agree. It does not give the value returned. *Limits:* one board. `GETQX` after a `QMUL` result had been read; two different last results; `GETQY` with nothing pending, an empty read after a different CORDIC command, and an empty read before any result are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p2-cog-lifecycle.spin2`.

### EF-118 · `RDLUT`/`WRLUT` with a `PTRA` index or `PTRA++` count lookup-RAM longs, not hub bytes — `CONFIRMED`
*KB:* `language/pasm2/rdlut.yaml`; `language/pasm2/wrlut.yaml`; `architecture/lookup_ram.yaml`
*How proven:* `test-contract-gaps-p2-cog-lifecycle` arm N, bare board, no pins. LUT[i] = `$C0DE_0000` + i for i 0..31, PTRA = 8. Controls: `RDLUT D,#5` reads `$C0DE_0005`; `RDLONG PTRA[2]` and `RDLONG PTRA++` on a hub long array step by 4; `RDBYTE PTRA[2]` and `PTRA++` on a hub byte array step by 1. Measured: `RDLUT D,PTRA[2]` (which LUT index it read), `RDLUT D,PTRA++` (index read and the change in PTRA), `WRLUT mark,PTRA++` (index written, found by scanning LUT 0..31, and the change in PTRA).
*Result (log `debug_261109-123239`, 2026-11-09; `.bin` 22,506 bytes = the build):* controls passed (LUT[5] `$C0DE_0005`; hub long array `$AB00_0002`, `$AB00_0000`, delta 4; hub byte array `$42`, `$40`, delta 1). `RDLUT PTRA[2]` with PTRA 8: value `$C0DE_000A`, index 10. `RDLUT PTRA++`: value `$C0DE_0008`, index 8, PTRA delta 1. `WRLUT PTRA++`: written at index 8, PTRA delta 1. Rig verdicts: LONGS, for all three; LONGS overall.

**Grounds:** the Silicon Doc lists the PTRx scale as 1 for RDBYTE/WRBYTE, 2 for RDWORD/WRWORD and 4 for RDLONG/WRLONG/WMLONG (`silicon-doc-text.txt:3173`) and says "RDLUT/WRLUT can now handle PTRx expressions" (`:66`); the instruction table gives "LUT address {#}S/PTRx" (instruction CSV lines 175, 244). No line gives the scale for RDLUT/WRLUT. *Limits:* one board. PTRA only, `[2]` and `++` with the default step; PTRB, `--`, pre-increment forms and a larger index are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p2-cog-lifecycle.spin2`.

### EF-119 · `CRCNIB` takes Q[31] down to Q[28], the same order as four `CRCBIT`s fed Q[31] first — `CONFIRMED`
*KB:* `language/pasm2/crcnib.yaml`
*How proven:* `test-contract-gaps-p2-cog-lifecycle` arm O, bare board, no pins. CRC register 0, polynomial `$8C`, Q set by `SETQ` to `$8000_0000` and to `$D000_0000` (nibbles `%1000` and `%1101`). `CRCNIB crc,#$8C` is compared with four `CRCBIT`s fed Q[31] down to Q[28], and with four fed Q[28] up to Q[31], each bit loaded into C by `TESTB`. Control: the two `CRCBIT` orders must differ.
*Result (log `debug_261109-123239`, 2026-11-09; `.bin` 22,506 bytes = the build):* for `$8000_0000`: CRCNIB `$9D`, Q[31] down `$9D`, Q[28] up `$8C`. For `$D000_0000`: CRCNIB `$32`, Q[31] down `$32`, Q[28] up `$57`. The control differed in both. Rig verdict: Q[31] FIRST.

**Grounds:** the instruction table gives "Iterate CRC value in D using Q[31:28] and polynomial in S. Like CRCBIT x 4. Q = Q << 4" (instruction CSV line 156); it does not give the bit order. *Limits:* one board. Polynomial `$8C`, CRC register 0, two nibbles; repeated CRCNIBs (Q shifted left by four between them) are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p2-cog-lifecycle.spin2`.

### EF-120 · `COGINIT(COGEXEC_NEW,...)` and `COGSPIN(NEWCOG,...)` used as expressions with all eight cogs busy return `$8000_000F`, not −1 — `CONFIRMED`
*KB:* `language/spin2/methods/coginit.yaml`; `language/spin2/methods/cogspin.yaml`; `language/spin2/constructs/method_definition.yaml`; `language/spin2/patterns/implementation/spin2_cog_management.yaml`; `language/spin2/idioms/cog-operations.yaml`; `architecture/multi_resource_management.yaml`
*How proven:* `test-contract-gaps-p3-coginit-no-free-cog` arms P (COGINIT) and Q (COGSPIN), bare board, no pins, 200 MHz, built `pnut-ts -d`. Every start in an arm goes through one call site. Control: one start before filling returns an ID in 0..7 naming a cog free before and running after (by `COGCHK` on 0..7), and `COGSTOP` returns the running-cog mask to its first value. Fill: one start for each cog the mask shows free (seven), each returning an ID as above, until the mask reads `$FF`. Test: five calls with all eight cogs running, the mask read before and after each. Recovery: stop the last cog filled; the mask shows exactly that cog free; the same call returns its ID; the mask reads `$FF`. The started cogs only hold their cog.
*Result (log `debug_261109-123259`, 2026-11-09; `.bin` 11,240 bytes = the build):* both arms: control ID 1 (mask `$03` on, `$01` off); fill 1..7, masks `$03 .. $FF`; full mask `$FF`; **each of the five calls returned `$8000_000F`** with the mask `$FF` before and after; recovery: cog 7 stopped, mask `$7F`, call returned 7, mask `$FF`. Rig verdicts: P READS `$8000_000F`; Q READS `$8000_000F`.

**Grounds:** the premise is sourced. The Silicon Doc, STARTING AND STOPPING COGS, says that on failure C is set and D is overwritten with `$F` (`engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt:386`). The interpreter listing runs `COGINIT x,y WC` then `_RET_ BITC x,#31` (`Spin2_interpreter.spin2` v55 `:1104-1105`), which gives `$8000_000F` for a failed `COGINIT`; the bench reading matches. The Spin2 document gives "returns cog's ID if used as an expression element, −1 = no cog free" for both `COGSPIN` and `COGINIT` (`spin2-v55-text.txt:516-517`); Parallax's documents also give −1; the measurement is `$8000_000F`, which decides F-643 against the document's −1. A value that is a cog ID is 0..7; `$8000_000F` is negative as a signed long, and −1 (`$FFFF_FFFF`) is a different value. *Limits:* one board. The two expression forms named, the new-cog selector (`COGEXEC_NEW`, `NEWCOG`) only; five calls per arm; the cog count at eight. A named cog, the `HUBEXEC` and pair forms, and whether a failed `COGSPIN` leaves its stack buffer unwritten are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p3-coginit-no-free-cog.spin2`.

### EF-121 · A `REP` block that contains a second `REP` runs the inner one and drops the outer: the inner repeats, and the code after it runs once — `CONFIRMED`
*KB:* `language/pasm2/rep.yaml`; `language/pasm2/concepts/rep_instruction.yaml`
*How proven:* `test-contract-gaps-p4-rep-skipf` arm R, bare board, no pins, 200 MHz, built `pnut-ts -d`. A worker cog runs, in cog RAM (not LUT, not hub), a five-instruction block: site O (`REP #5,#5` or `NOP`), `ADD pre,#1`, site I (`REP #2,#3` or `NOP`), `ADD in1,#1`, `ADD in2,#1`, `ADD post,#1`. The inner REP therefore covers the two ADDs after it, ending before the outer block's last instruction. The two sites are patched in cog RAM before the block runs, so the three cases differ only in those two words. Controls: outer only (site I a NOP): every counter 5; inner only (site O a NOP): pre 1, in1 3, in2 3, post 1. Premise: the site words read back from cog RAM after the run are the case's words, and in the case under test pre and in1 are at least 1. Three repeats of each case.
*Result (log `debug_261109-123319`, 2026-11-09; `.bin` 14,134 bytes = the build):* site words: outer `$FCDC_0A05`, inner `$FCDC_0403`. Counters (pre, in1, in2, post), all three repeats alike: outer only 5, 5, 5, 5; inner only 1, 3, 3, 1; **both 1, 3, 3, 1**. Rig verdict: INNER REPLACES.

**Grounds:** the Silicon Doc describes one REP at a time and says "Any branch within the repeating instruction block will cancel REP activity" (`silicon-doc-text.txt:753-775`); it does not say what a second REP in the block does. *Limits:* one board. REP executed in cog RAM; an inner REP of two instructions inside an outer block of five that ends after the inner block; REP counts 5 and 3. REP in hub or LUT execution, a nested REP that ends on the outer block's last instruction, a nested REP of one instruction and a count of 0 are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p4-rep-skipf.spin2`.

### EF-122 · `SKIPF` executed from hub follows its skip pattern like `SKIP`, in the time of hub `SKIP` (22 clocks) — `CONFIRMED`
*KB:* `language/pasm2/skipf.yaml`
*How proven:* `test-contract-gaps-p4-rep-skipf` arm S, bare board, no pins. A body of one site and nine `ADD s_acc,#1..256`, bracketed by two `GETCT`s, exists once in cog RAM and once in hub; the site word is patched to `SKIP` or `SKIPF` before the body runs. Pattern `%1011_1110` (the first, seventh and ninth ADDs run, sum 321); pattern 0 (sum 511). Six cases, five repeats each: cog SKIP, cog SKIPF, cog SKIPF with pattern 0, hub SKIP, hub SKIP with pattern 0, and hub SKIPF (the case under test). Premises: each run captures its own PC with `CALL`/`POP` (cog runs read the cog address of the POP, hub runs the hub address, at or above `$400`); the site word read back is the case's instruction; cog SKIPF saves more than twice the tolerance (1 clock) over cog SKIP; the five hub SKIP times agree.
*Result (log `debug_261109-123319`, 2026-11-09; `.bin` 14,134 bytes = the build):* the interval between the two `GETCT` reads, as the log prints it. Cog SKIP: sum `$141` (321), 22 clocks (`$16`), all five runs. Cog SKIPF: sum 321, 10 clocks (`$0A`), saving 12 over cog SKIP. Cog SKIPF, pattern 0: sum `$1FF` (511), 22 clocks. Hub SKIP: sum 321, 22 clocks, all five. Hub SKIP, pattern 0: sum 511. **Hub SKIPF, pattern: sum 321 and 22 clocks in all five runs**; PC captures `$0000_1A90` (hub), site word `$FD60_7C32` (SKIPF). Rig verdict: REVERTS TO SKIP.

**Grounds:** the Silicon Doc: "If SKIPF is used in hub exec, it will revert to SKIP behavior, canceling instructions in the pipeline, instead of stepping over them" (`silicon-doc-text.txt:856`); it also states SKIPF-initiated skipping "can only take place in cog/LUT memory" (`:793`). The measurement agrees. The instruction table gives `ILLEGAL` for SKIPF in hub execution (instruction CSV line 350, "2,ILLEGAL,2,ILLEGAL"); Parallax's documents also give that; the instruction ran and followed the pattern. *Limits:* one board. `SKIPF` in hub with pattern `%1011_1110` only, six skipped instructions, from a hub body whose FIFO has run ahead; the 22-clock figure is the `GETCT`-to-`GETCT` interval of that body, not a per-instruction cost. Hub SKIPF with pattern 0, other patterns, a first-instruction skip, `EXECF` and more than seven skipped in a row are not measured. *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p4-rep-skipf.spin2`.

### EF-123 · `AUGS` and `AUGD` survive an instruction cancelled by a false condition or by `SKIP` — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`; `language/pasm2/concepts/instruction_skipping.yaml`
*How proven:* `test-contract-gaps-p1-instruction-flow` arm D, bare board, no pins, cog execution. `AUGS #$12345` augments the next `#` immediate; the assembler keeps bits 31:9 of the operand, so `AUGS #$12345` then `MOV y,#$1FF` gives y = `$0001_23FF`. AUGS cases: control (`AUGS`, `MOV y,#$1FF`) reads the augmented value; control (no `AUGS`) reads `$1FF`; false condition (`MODC _CLR WC`, `AUGS`, `IF_C MOV x,#3`, `MOV y,#$1FF`); SKIP (`SKIP #%10`, `AUGS`, `MOV x,#3`, `MOV y,#$1FF`), so the `AUGS` runs and the `MOV x` is cancelled. In each cancelled case x is cleared first and must still be 0. AUGD cases, through the lookup RAM: control (`AUGD #$12345`, `WRLUT #$1FF,#slot`, `RDLUT y`) reads the augmented value; control without `AUGD` reads `$1FF`; false condition (`AUGD`, `IF_C WRLUT #3,#slot2`, then `WRLUT #$1FF,#slot`, `RDLUT y`); SKIP (`SKIP #%10`, `AUGD`, `WRLUT #3,#slot2`, then the same). LUT[slot2] is cleared first and must still be 0. Premises: both controls read as stated, each cancelled instruction's footprint is 0; a failed premise is a RIG FAIL.
*Result (logs `debug_261109-124537` and `debug_261109-124618`, both 2026-11-09; `.bin` 27,638 bytes = the build, test-contract-gaps-p1-instruction-flow; the two logs give the same arm D lines):*
- **AUGS y (control augmented, control none, false condition, SKIP):** `$0001_23FF $0000_01FF $0001_23FF $0001_23FF`.
- **AUGD y (same four):** `$0001_23FF $0000_01FF $0001_23FF $0001_23FF`.
- **Cancelled footprints (AUGS x false, x SKIP; AUGD LUT false, LUT SKIP):** `$0000_0000 $0000_0000 $0000_0000 $0000_0000`.
- Rig verdicts, all four: SURVIVES, the pending prefix reached the next instruction.
- **First run (log `debug_261109-123208`, `.bin` 27,654 bytes): arm D was a RIG FAIL**, verdict `RIG FAIL, a control did not read the augmented value and $1FF`. The rig's expected constant was `($12345 << 9) | $1FF`; the assembler keeps bits 31:9 of the AUG operand, so the control correctly read `$0001_23FF`. The constant was corrected to `($12345 & !$1FF) | $1FF` and the program re-run; the first run's arm D is not used.

**Grounds:** the Silicon Doc gives the encodings `AUGS #N` and `AUGD #N` (`silicon-doc-text.txt:5427-5428`), says an intervening `ALTx` with an immediate `#S` uses the AUGS value without cancelling it (`:129`), and lists AUGS and AUGD as pending prefixes (`:2350-2351`). None of these says what a cancelled next instruction does to the prefix. *Limits:* one board. Cog execution; these forms: `AUGS` before a `MOV` with `#S`, `AUGD` before a `WRLUT` with `#D`, one cancelled instruction between the prefix and its user, a false condition from `IF_C` and `SKIP #%10`. Hub execution, other instructions in the cancelled slot and other cancel causes are not measured. Extends EF-033 (the augment survives intervening instructions) and EF-091 (a skipped instruction leaves a preceding `AUGS` pending). *Source:* `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p1-instruction-flow.spin2`.

## 2026-11 evidence-trust campaign — Visit 1 (silicon, 2026-11-12, VO-J-056..079)

Campaign [2026-11 — evidence trust](campaigns/2026-11-evidence-trust/README.md); the per-program list, the held and RIG FAIL items and the unexplained observations are in its [RESULTS.md](campaigns/2026-11-evidence-trust/RESULTS.md). Bare Rev C board, 200 MHz from the 20 MHz crystal (`_clkfreq 200_000_000`), `pnut-ts` v1.55.10 `-d`; each run binary equalled a fresh compile of its source when it was run; the programs and the logs are named in each entry, and the raw logs are not versioned. Every entry was derived from the raw log by a first reader and re-derived by a second reader on 2026-11-12, and carries the second reader's wording corrections (claims narrowed to the cases measured). Held, RIG FAIL and no-reading items are not entries here; they are listed in the campaign RESULTS.md and re-run. **Source versions:** the `.spin2` files of P-A, P-B, P-J and P-L in the working tree were changed after the run (fixes for the held items); the source and `.bin` that ran are the ones in commit `5a73787f`, and the `.bin` size and SHA-256 in each entry are the run's. CSV citations: P-A entries cite the instruction table by its row number (column 1); the other entries cite the CSV file line.

### EF-124 · On the 8-cog part, a `COGATN` with any single bit 8..15 set, or with `$0000_FF00`, raises no cog's attention flag; bits 0..7 reach exactly cogs 0..7 — `CONFIRMED`
*KB:* `language/pasm2/cogatn.yaml`; `language/spin2/methods/cogatn.yaml`; `architecture/cog_attention.yaml`
*Kind:* characterization
*Relation to the documents:* silent for bits 8..15 on the 8-cog part. The documents give the operand as 16 bits ("bits 0..15 represent cogs 0..15", `silicon-doc-text.txt:2020`; CSV row 340 "D[15:0]") and as 8 bits ("lower 8 bits", `p2-datasheet-text.txt` Cog Attention; PASM2 manual p.63 "Dest bit positions 7:0"); none says what a bit for an absent cog does. The served wording "bit N selects cog N" (`cog_attention.yaml:24-27`) is true only for N <= 7 here.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 23,423 bytes, SHA-256 `467273d99b4a15d06adcb8b193e918a82b9c1bce69759f855c7aae70797d7ea1`; log `debug_261112-134335`, 2026-11-12.
*Coverage:* masks 0, 1<<0 .. 1<<7, 1<<8 .. 1<<15 and `$0000_FF00`; all eight cogs running and polling their own flag (cog 0 by its own strobe); the flag read 100 us after the strobe. **not tested:** bits 16..31, the immediate (`#`) form, an upper bit combined with lower bits, attention latency, a COGATN issued from a cog other than cog 0, a delayed strobe later than 100 us.
*Controls:* mask 0 reached no cog (negative); mask 1<<n, n = 0..7, reached exactly cog n (positive, per lane; n = 0 is the self strobe of EF-099); eight cogs running (`$FF`). The bits 0..7 lanes used the same 100 us wait and flag read as the upper-bit cases, so a slow read does not explain the upper-bit null.
*Support:* single-run, one case per mask (handshake: clear, acknowledge, strobe, read); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation no cog saw attention for any of the nine upper cases · conformance not applicable (the documents are silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2` arm A mask; log `debug_261112-134335`.
*Result:* `A mask: mask, cogs that saw attention` `$0000_0000` -> `$0000_0000`; `$0000_0001` -> `$0000_0001` ... `$0000_0080` -> `$0000_0080` (l.22-30); `$0000_0100`, `$0000_0200`, `$0000_0400`, `$0000_0800`, `$0000_1000`, `$0000_2000`, `$0000_4000`, `$0000_8000` and `$0000_FF00` -> `$0000_0000` each (l.31-39); `VERDICT A mask: IGNORED` (l.49).

### EF-125 · A cog that strobes itself with `COGATN` while its INT1 is armed on event 14 takes the attention interrupt, exactly as for another cog's strobe, and the attention flag is still set after the interrupt — `CONFIRMED`
*KB:* `language/pasm2/cogatn.yaml`; `architecture/cog_attention.yaml`; `architecture/interrupts.yaml`; `language/pasm2/setint1.yaml`
*Kind:* characterization
*Relation to the documents:* silent on the self case. Event 14 is "requested by another cog or other cogs" (`silicon-doc-text.txt:2053`) and "Attention requested by other cog(s)" (:2290), against the strobe causing "an 'attention' event for POLLATN/WAITATN and interrupt use" (:2020); the "other cog" wording could be read to exclude the issuing cog; measured: it does not. Extends EF-099 (flag only; its interrupt path was not tested).
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 23,423 bytes, SHA-256 `467273d99b4a15d06adcb8b193e918a82b9c1bce69759f855c7aae70797d7ea1`; log `debug_261112-134335`.
*Coverage:* INT1 on event 14 (`SETINT1 #14`) in a fresh cog-1 worker; the ISR increments a counter and `RETI1`; 1,000-pass interruptible `DJNZ` windows; self strobe by `COGATN` of the worker's own bit in PASM. **not tested:** INT2/INT3, the Spin2 `COGATN()` self strobe with an interrupt, a self strobe while the cog sits in a WAIT instruction, more than one strobe per window, a second strobe with the flag left uncleared.
*Controls:* no strobe -> ISR count 0 (negative); another cog's strobe with INT1 armed -> count 1 (positive); self strobe with INT1 off -> count 0 and flag 1 (the EF-099 premise reproduced).
*Support:* repeated (3 fresh workers, identical records); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation self-strobe ISR count 1 = other-cog count 1 in all three; flag after = 1 in both · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2` arm A interrupt; log `debug_261112-134335`.
*Result:* per repeat `n0, c1, f1, c2, f2, c3, f3` = 0, 1, 1, 1, 1, 0, 1 (l.50-61): no strobe ISR count `$0000_0000`; self strobe INT1 armed ISR count `$0000_0001`, flag after `$0000_0001`; other cog's strobe `$0000_0001`, `$0000_0001`; self strobe INT1 off `$0000_0000`, `$0000_0001`; classes 1 1 1 (l.62); `VERDICT A interrupt: INTERRUPTS` (l.63); flag `same` (l.64).

### EF-126 · `COGINIT` writes all 32 bits of S into the new cog's `PTRB`, in the load form (D = `COGEXEC_NEW`) and in the hub-exec form (D = `HUBEXEC_NEW`) — `CONFIRMED`
*KB:* `language/pasm2/coginit.yaml`; `language/spin2/methods/coginit.yaml`
*Kind:* conformance · characterization
*Relation to the documents:* documents-conflict, decided for the width. The Silicon Doc "This 32-bit value will be written into the target cog's PTRB register" (`silicon-doc-text.txt:395-398`) agrees with the measurement; CSV row 234 and the datasheet "S[19:0] sets hub startup address and PTRB of cog" contradict it if read as PTRB = S[19:0] (served in `coginit.yaml` as "Parallax's documents differ").
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 23,423 bytes, SHA-256 `467273d99b4a15d06adcb8b193e918a82b9c1bce69759f855c7aae70797d7ea1`; log `debug_261112-134335`.
*Coverage:* load form with S bits 31..20 = `$A5A`, `$5A5`, bit 20 only, bit 31 only; hub-exec form with `$A5A` and bit 31; image addresses `$1A94` (load) and `$1ABC` (hub exec, >= `$400`); inline PASM `COGINIT D,S WC`. **not tested:** S with bit 19 set, COGINIT of a named cog or a pair, Spin2 `coginit`, S above `$FFFFF` in the LUT-exec form.
*Controls:* S with bits 31..20 clear in each form (cases 0 and 5): PTRB = S; S differs from S[19:0] in every test case so the full-width and low-20-bit readings cannot coincide; distinct S per case so a stale PTRB would read as another value; every started cog reported.
*Support:* single-run, one case per pattern (6 test cases and 2 controls); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation PTRB = S in 6 of 6 · conformance satisfies the Silicon Doc, contradicts the CSV/datasheet wording read as PTRB = S[19:0]
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2` arm B; log `debug_261112-134335`.
*Result:* `B case: S, SETQ, PTRB, PTRA` load `$A5A0_1A94 $C3C3_C3C3 $A5A0_1A94 $C3C3_C3C3`; `$5A50_1A94 $0000_0000 $5A50_1A94 $0000_0000`; `$0010_1A94 $0018_0000 $0010_1A94 $0018_0000`; `$8000_1A94 $8000_1234 $8000_1A94 $8000_1234`; hub exec `$A5A0_1ABC $C3C3_C3C3 $A5A0_1ABC $C3C3_C3C3`; `$8000_1ABC $0000_0000 $8000_1ABC $0000_0000` (l.67-80); `VERDICT B PTRB load form: FULL`, `PTRB hub-exec form: FULL` (l.84-85). Note, an inference and not a verdict: every started cog ran its image from the low-20-bit address although S bits 31..20 were non-zero, which is consistent with S[19:0] being the start address; the rig did not read the start address separately.

### EF-127 · A `SETQ` before `COGINIT` writes all 32 bits of its value into the new cog's `PTRA`; with no `SETQ` the new cog's `PTRA` is 0 — `CONFIRMED`
*KB:* `language/pasm2/coginit.yaml`; `language/pasm2/setq.yaml`; `language/spin2/methods/coginit.yaml`
*Kind:* conformance
*Relation to the documents:* agrees: "If COGINIT is preceded by SETQ, the SETQ value will be written into the target cog's PTRA register ... If no SETQ is used, the target cog's PTRA register will be cleared to zero" (`silicon-doc-text.txt:404`; CSV row 234 "Prior SETQ sets PTRA of cog"). The documents do not state the width; measured: 32 bits.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 23,423 bytes, SHA-256 `467273d99b4a15d06adcb8b193e918a82b9c1bce69759f855c7aae70797d7ea1`; log `debug_261112-134335`.
*Coverage:* SETQ Q = `$C3C3_C3C3` (load and hub exec), `$0018_0000`, `$8000_1234`, `$3C3C_3C3C` (hub exec), with PTRA = Q in all five; no-SETQ in the load form (cases 0, 2) and the hub-exec form (case 7). **not tested:** SETQ2, a SETQ separated from the COGINIT by other instructions, an unrelated earlier SETQ other than via cases 1 -> 2 and 6 -> 7.
*Controls:* the SETQ control (case 8, Q = `$0001_2340`, below bit 20, where the full-width and low-20-bit readings coincide) read PTRA = Q; the two no-SETQ cases that follow SETQ cases (2 after 1, 7 after 6) read 0, so a stale Q is not carried.
*Support:* single-run; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation PTRA = Q in 5 of 5, PTRA = 0 in 3 of 3 no-SETQ cases · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2` arm B; log `debug_261112-134335`.
*Result:* PTRA `$C3C3_C3C3`, `$0018_0000`, `$8000_1234`, `$3C3C_3C3C`, `$C3C3_C3C3` (cases 1, 3, 4, 5, 6); `$0000_0000` for cases 0, 2, 7; control `$0001_2340` (l.65-82); `VERDICT B PTRA after SETQ: FULL`, `VERDICT B PTRA without SETQ: ZERO` (l.86-87).

### EF-128 · In cog execution a taken branch and the instruction after it take 6 clocks together, for `JMP #rel`, `JMP #\abs`, `JMP D`, a taken `TJZ` and a `JMP` into a cancelled instruction; the 6 does not show whether the branch is 4 and the next instruction 2, or the reverse — `CONFIRMED`
*KB:* `architecture/cog.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml`; `language/pasm2/jmp.yaml`; `language/pasm2/tjz.yaml`
*Kind:* conformance · characterization
*Relation to the documents:* documents-conflict on the first instruction after a branch: "at least four" (`silicon-doc-text.txt:286`) against "at least five" (`p2-hardware-manual-text.txt:394, 438`; `p2-datasheet-text.txt:622`); CSV rows 317/402 give JMP 4, row 174 TJZ "2 or 4", row 1 NOP 2. Measured 6 agrees with CSV + SD:286 (a 4-clock JMP plus a normal 2-clock NOP). A first instruction of at least 5 clocks after a branch of at least 2 would total at least 7; totals of 7, 8 and 9 were not seen, so the "at least five" reading is not what a 6-clock total allows (the cancelled form also read 6).
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 23,423 bytes, SHA-256 `467273d99b4a15d06adcb8b193e918a82b9c1bce69759f855c7aae70797d7ea1`; log `debug_261112-134335`.
*Coverage:* a branch to a NOP then `GETCT`, GETCT-bracketed, eight hub-phase passes x 3 fresh-cog repeats per form, flat in all; a not-taken `TJZ` + NOP; a `JMP` to NOP NOP. **not tested:** branches in LUT or hub-to-cog, a first instruction other than NOP or a cancelled one, a relative `JMP` out of range, the split of the 6, DJNZ and other conditional branches.
*Controls:* base 2, NOP NOP 4, WAITX #10 / #11 12 / 13, each flat; the WRLONG sweep reached eight distinct costs in 3 repeats; the not-taken `TJZ` + NOP (4) below every taken form (6); a `JMP` to NOP NOP 8 = 6 + 2.
*Support:* repeated (3 repeats x 8 passes, identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation FOUR (6) for all five forms · conformance satisfies CSV + SD:286; not consistent with a per-instruction "at least five" added to a branch of 2 or more
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2` arm C; log `debug_261112-134335`.
*Result:* `T JMP #rel rep 0 clocks 8 8 8 8 8 8 8 8` and the same for `JMP #\abs`, `JMP D`, `TJZ` taken, `JMP` to cancelled, all three repeats (l.103-117); `C TJZ not taken, JMP to NOP NOP: case costs` `$0000_0004 $0000_0008 $0000_0006` (l.217); `VERDICT C: FOUR` (l.223), `C not taken: 4` (l.224), `C second: NORMAL` (l.225). The 4 + 2 or 2 + 4 split is not shown by these intervals.

### EF-129 · In hub execution, a `JMP D` to a long-aligned hub NOP, with the `GETCT` interval removed, costs 15 clocks at best and 22 at worst over the eight hub phases (branch plus the 2-clock NOP) — `CONFIRMED`
*KB:* `language/pasm2/concepts/cog_hub_execution.yaml`; `architecture/cog.yaml`; `language/pasm2/jmp.yaml`
*Kind:* conformance
*Relation to the documents:* agrees: minimum 13 clocks (`silicon-doc-text.txt:351`; CSV row 317 hub `13...20`) plus the 2-clock NOP = 15...22 observed. The hardware manual's "13 or 14" (`p2-hardware-manual-text.txt:394, 438`) would give a minimum of 16 and was not observed.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 23,423 bytes, SHA-256 `467273d99b4a15d06adcb8b193e918a82b9c1bce69759f855c7aae70797d7ea1`; log `debug_261112-134335`.
*Coverage:* hub-exec `JMP D` (D = a register holding a hub address) from hub exec to the long-aligned target (`$1D54`), eight passes x 3 repeats, lowest and highest each stable. **not tested:** hub `JMP #rel`, cog-to-hub branches, a first instruction other than NOP.
*Controls:* hub base = cog base (2), hub NOP NOP 4, hub WAITX 12 / 13, each flat; the layout premise (aligned target at `$1D54`).
*Support:* repeated (3 x 8, identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation lowest 15 (MIN 13 plus the NOP), highest 22 · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2` arm C hub; log `debug_261112-134335`.
*Result:* `T hub JMP D aligned rep 0 clocks 19 18 17 24 23 22 21 20` (l.136-138); `C hub JMP D aligned: lowest, highest cost` `$0000_000F $0000_0016` (l.226); `VERDICT C hub: MIN 13`, `C hub highest: WITHIN` (l.227-228).

### EF-130 · In cog execution `CALLA`, `CALLB`, `RETA` and `RETB` each cost one more clock, at both the lowest and the highest cost, when `PTRA`/`PTRB` is not long-aligned (offsets +1, +2, +3 for A; +1 for B); `CALLA`'s lowest cost (best of eight hub phases) is one more than the flat `CALL` cost of 6 — `CONFIRMED`
*KB:* `language/pasm2/calla.yaml`; `language/pasm2/callb.yaml`; `language/pasm2/reta.yaml`; `language/pasm2/retb.yaml`; `language/pasm2/call.yaml`
*Kind:* conformance
*Relation to the documents:* agrees: CSV rows 320-323 and 404-405 give CALLA/CALLB `5...12 *` and RETA/RETB `11...18 *`, header "* +1 if crosses hub long" (served `calla.yaml`, `reta.yaml`); `CALL` 4 (CSV row 403). Observed with a 2-clock NOP at the target: CALLA/CALLB 7...14 and RETA/RETB 13...20 aligned, 8...15 and 14...21 at a crossing offset; `CALL #\abs` 6.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 23,423 bytes, SHA-256 `467273d99b4a15d06adcb8b193e918a82b9c1bce69759f855c7aae70797d7ea1`; log `debug_261112-134335`.
*Coverage:* `CALLA #\abs` with PTRA at slot + 0, 1, 2, 3; `CALLB` with PTRB at slot + 0, 1; `RETA`/`RETB` reading a long placed at the same offsets; target in cog RAM; eight hub phases x 3 repeats. **not tested:** hub RETA/RETB, LUT execution, PTRB offsets 2 and 3, `CALLPA`/`CALLPB`, `CALLA` with a register D. CALLA against CALL holds for the lowest pass only: CALLA's highest (14) is 8 above the flat 6.
*Controls:* each call left its return address at its PTRx (cog address `$54` for CALLA, `$58` for CALLB, read back at the unaligned address); `CALL #\abs` flat at 6; the cog controls passed; eight passes cover eight hub phases.
*Support:* repeated (3 x 8, identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation +1 at lowest and highest for every non-aligned offset of all four forms; CALLA lowest 7 against CALL 6 · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2` arm D cog; log `debug_261112-134335`.
*Result:* clocks per pass: `CALLA +0 16 15 14 13 12 11 10 9 ptrx $0000_0054`; `CALLA +1`, `+2`, `+3` `17 16 15 14 13 12 11 10`; `CALLB +0 16 15 14 13 12 11 10 9 ptrx $0000_0058`, `CALLB +1` `17 16 15 14 13 12 11 10`; `RETA +0 20 19 18 17 16 15 22 21`, `RETA +1`, `+2`, `+3` `21 20 19 18 17 16 23 22`; `RETB +0` and `RETB +1` the same lists as RETA; `CALL #\abs` flat 8 (l.145-180); `D CALL #\abs cost, CALLA +0 lowest cost` `$0000_0006 $0000_0007` (l.245); `VERDICT D cog CALLA: STRADDLE +1` (and CALLB, RETA, RETB; l.233, 236, 241, 244), `D over CALL: +1 OVER CALL` (l.246).

### EF-131 · With `SETQ #3` before any of `ALTR`, `ALTB`, `ALTSN`, `ALTSB`, `ALTSW`, `ALTI`, `ALTS`, `ALTGN`, `ALTGB` or `ALTGW` and a following `RDLONG …,ptra++`, all four longs transfer and the pointer that supplies the address steps by the plain expression's +4, not +16 — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/alts.yaml`; `language/pasm2/altr.yaml`; `language/pasm2/altb.yaml`; `language/pasm2/alti.yaml`; `language/pasm2/altsn.yaml`; `language/pasm2/altsb.yaml`; `language/pasm2/altsw.yaml`; `language/pasm2/altgn.yaml`; `language/pasm2/altgb.yaml`; `language/pasm2/altgw.yaml`
*Kind:* erratum-reproduction · boundary-map
*Relation to the documents:* agrees. Silicon Doc lines 197-200 ("Intervening ALTx/AUGS/AUGD instructions between SETQ/SETQ2 and RDLONG/WRLONG/WMLONG-PTRx instructions will cancel the special-case block-size PTRx deltas. The expected number of longs will transfer, but PTRx will only be modified according to normal PTRx expression behavior"); the Silicon Doc example names ALTD only (:201-210); the served `silicon_errata.yaml` names "an ALTx, AUGS or AUGD". ALTD is EF-067 and is reproduced by this entry's control; the ten ALTx are each measured here.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 24,109 bytes, SHA-256 `6349e1277df5dc3272aa195246d0680dbc4df706164ef75bb45883580d4b8dd0`; log `debug_261112-134346`, 2026-11-12.
*Coverage:* one ALTx between `setq #3` and `rdlong …, ptra++`, N field 0, one pointer form, a 4-long block. D-side (ALTR, ALTB, ALTSN, ALTSB, ALTSW, ALTI) aimed at a cog region apart from the literal D. S-side (ALTS, ALTGN, ALTGB, ALTGW) substituted S = `ptrb++` into a transfer written `ptra++`, PTRA at long 16, PTRB at long 32. **not tested:** non-ALTD ALTx with other pointer forms or transfer kinds, an ALTx with an immediate `#S` under a pending AUGS, two instructions between SETQ and the transfer, an N field other than 0, blocks other than 4 longs, WC/WZ, hub execution.
*Controls:* C_EF067 (`setq #3`, `altd`, `rdlong ptra++`) +4, 4 longs at the ALTD target; C_BLK +16; C_ALTS1 (`alts`, no SETQ) shows the rig sees an S substitution (data from long 32, PTRB +4, PTRA 0); all read their documented value in all 3 repeats.
*Support:* single-run, 3 fresh-cog repeats inside the run, identical; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation D-side: 4 longs at the intended region, the literal-D region untouched, pointer +4; S-side: 4 longs from long 32, PTRB +4, PTRA +0; spill 0, dmg 0 · conformance satisfies SD:197-200 for these ten ALTx
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pb-e1-map.spin2`; 60 cases x 3 fresh cogs, no pins; log `debug_261112-134346`.
*Result:* D-side `H_ALTR` fields (delta, ptrbDelta, where, start, n, spill, dmg) `4 0 1 16 4 0 0`, region A `$A5A0_0010 $A5A0_0011 $A5A0_0012 $A5A0_0013` (L74, L75); `H_ALTB`, `H_ALTSN`, `H_ALTSB`, `H_ALTSW`, `H_ALTI` the same `4 0 1 16 4 0 0` (L92, L101, L119, L137, L155). S-side `H_ALTS` `0 4 1 32 4 0 0`, PTRA `$0000_5264 -> $0000_5264`, PTRB `$0000_52A4 -> $0000_52A8`, region A `$A5A0_0020` .. `$A5A0_0023` (L83, L84); `H_ALTGN`, `H_ALTGB`, `H_ALTGW` `0 4 1 32 4 0 0` (L110, L128, L146). The group MAP lines print MIXED because the counters key on two labels for one behaviour (D-side and S-side); the case lines are the result.

### EF-132 · `ALTSN`/`ALTSB`/`ALTSW` (N = 0) after `setq #3` redirect the D of the next `RDLONG`, and `ALTGN`/`ALTGB`/`ALTGW` (N = 0), with and without `setq #3`, replace its S — `CONFIRMED`
*KB:* `language/pasm2/altsn.yaml`; `language/pasm2/altsb.yaml`; `language/pasm2/altsw.yaml`; `language/pasm2/altgn.yaml`; `language/pasm2/altgb.yaml`; `language/pasm2/altgw.yaml`
*Kind:* characterization
*Relation to the documents:* agrees with the served wording and the PASM2 manual statement that the instruction "alters the next instruction regardless of its kind" (`altgn.yaml`, `altsn.yaml`, `altgb.yaml`, `altgw.yaml`, `altsb.yaml`, `altsw.yaml`). The instruction table describes them for SETNIB/SETBYTE/SETWORD and GETNIB/ROLNIB/GETBYTE/ROLBYTE/GETWORD/ROLWORD only (CSV:126-137; SD:1101-1102). Whether the N field reaches an instruction that is not a nibble/byte/word instruction is not documented; this entry measures N = 0 only.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 24,109 bytes, SHA-256 `6349e1277df5dc3272aa195246d0680dbc4df706164ef75bb45883580d4b8dd0`; log `debug_261112-134346`.
*Coverage:* the six instructions followed by `rdlong w_a+2, ptra++`; ALTSN, ALTSB, ALTSW only after `setq #3` (4 longs); ALTGN, ALTGB, ALTGW both after `setq #3` (4 longs) and without a SETQ (1 long). **not tested:** an N field other than 0 and what it does to a RDLONG (bits 21..19 are the opcode's last bit, C, Z), ALTSN/ALTSB/ALTSW without a SETQ, instructions other than RDLONG, WC/WZ on the RDLONG.
*Controls:* C_ALTS1 (ALTS substitutes S, the rig sees it); no `NOT AS RDLONG` outcome occurred in any case.
*Support:* single-run, 3 fresh-cog repeats inside the run, identical; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation ALTS* landed 4 longs at the aimed region (not the literal D); ALTG* took the data from the `ptrb++` substitute (long 32), PTRB +4, PTRA unchanged · conformance satisfies "regardless of its kind" for N = 0
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pb-e1-map.spin2`; log `debug_261112-134346`.
*Result:* `S_ALTGN1` `0 4 1 32 1 0 0` (L164), `S_ALTGB1` (L173), `S_ALTGW1` (L182), each PTRB `$0000_52A4 -> $0000_52A8`, region A slot 2 `$A5A0_0020`; `H_ALTSN` `4 0 1 16 4 0 0` (L101), `H_ALTSB` (L119), `H_ALTSW` (L137).

### EF-133 · With `SETQ #3` then `ALTD` and a block `RDLONG` at `ptra--`, `++ptra`, `--ptra`, `ptrb++`, `ptrb--`, `++ptrb` or `--ptrb`, four longs transfer and the pointer takes the plain step (+-4); the post-modify forms read from the pointer and the pre-modify forms from the plain pre-modified address, not the block form's — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/altd.yaml`
*Kind:* erratum-reproduction · boundary-map
*Relation to the documents:* the step agrees with SD:197-200. The block addresses without ALTD are SD:7254-7257 (`++PTRA`: from PTRA+(x+1)*4) and SD:7263-7266 (`--PTRA`: from PTRA-(x+1)*4), mirrored in `setq_block_ops.yaml`. The documents are silent on the transfer address when an ALTx intervenes (searched SD:197-216, `silicon_errata.yaml`, `setq_block_ops.yaml`, `augd.yaml`): they speak of the step only. This entry measures the address: with ALTD between, the block starts at the plain expression's address. (SD line numbers here are those of `p2-documentation.txt`.)
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 24,109 bytes, SHA-256 `6349e1277df5dc3272aa195246d0680dbc4df706164ef75bb45883580d4b8dd0`; log `debug_261112-134346`.
*Coverage:* ALTD between `setq #3` and RDLONG for the 7 forms; 4-long block; pointer at long 16 (PTRB the same for the PTRB forms). **not tested:** non-ALTD ALTx or AUGS/AUGD with the pre-modify forms, indexed pre-modify forms (`++ptra[n]`), blocks other than 4, WRLONG/WMLONG with the pre-modify forms.
*Controls:* each form's plain and block controls without ALTD read their documented values (block start 16 / 16 / 20 / 12 for post-increment/decrement, `++`, `--`); C_EF067 for `ptra++`.
*Support:* single-run, 3 fresh-cog repeats inside the run, identical; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation delta +-4, n 4, intended region, spill 0, dmg 0 in all 7; start 16 (`ptra--`, `ptrb++`, `ptrb--`), 17 (`++ptra`, `++ptrb`), 15 (`--ptra`, `--ptrb`) · conformance satisfies SD:197-200 on the step; the address behaviour is not documented
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pb-e1-map.spin2`; log `debug_261112-134346`.
*Result:* `H_AMM` `-4 0 1 16 4 0 0` (L209); `H_APP` `4 0 1 17 4 0 0`, A = `$A5A0_0011` .. `$A5A0_0014` (L236, L237); `H_AM` `-4 0 1 15 4 0 0`, A = `$A5A0_000F` .. `$A5A0_0012` (L263, L264); `H_BPP` `4 0 1 16 4 0 0` (L290); `H_BMM` `-4 0 1 16 4 0 0` (L317); `H_BP` `4 0 1 17 4 0 0` (L344); `H_BM` `-4 0 1 15 4 0 0` (L371). Block controls: `P_APP_B` `16 0 1 20 4 0 0` (L227), `P_AM_B` `-16 0 1 12 4 0 0` (L254).

### EF-134 · With `SETQ`/`SETQ2 #3` then `ALTD` and a block `WRLONG` or `WMLONG` (cog), `RDLONG` (LUT), `WRLONG` or `WMLONG` (LUT) at `ptra++`, four longs land at the ALTD target and PTRA steps +4, not +16 — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/setq2.yaml`; `language/pasm2/wmlong.yaml`; `language/pasm2/wrlong.yaml`; `language/pasm2/rdlong.yaml`
*Kind:* erratum-reproduction · boundary-map
*Relation to the documents:* agrees (SD:197-200; CSV:172 WMLONG, CSV:178 RDLONG, CSV:247 WRLONG: "Prior SETQ/SETQ2 invokes cog/LUT block transfer"). EF-067 measured `wrlong` and `setq2 rdlong`; `wmlong` and `setq2 wrlong` / `wmlong` are new here.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 24,109 bytes, SHA-256 `6349e1277df5dc3272aa195246d0680dbc4df706164ef75bb45883580d4b8dd0`; log `debug_261112-134346`.
*Coverage:* the five kinds with ALTD (to the `wsrc` source register or a LUT source at 32+, a trap at `wtrp` / LUT 48+). **not tested:** WMLONG byte masking (every source byte is non-zero, so whole longs are written), other ALTx or AUGS/AUGD with these kinds, blocks other than 4.
*Controls:* CK_WR, CK_WM, CK_Q2RD, CK_Q2WR, CK_Q2WM (no ALTD): +16, 4 longs.
*Support:* single-run, 3 fresh-cog repeats inside the run, identical; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation delta +4, where 1, n 4, spill 0, dmg 0 in all five; the trap sources `$7E7D_7C7x` never reached hub W · conformance satisfies SD:197-200
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pb-e1-map.spin2`; log `debug_261112-134346`.
*Result:* `HK_WR` `4 0 1 2 4 0 0`, hub W slots 2..5 `$C1C2_C3D2` .. `$C1C2_C3D5` (L386, L387); `HK_WM` (L398); `HK_Q2RD` `4 0 1 16 4 0 0`, LUT A `$A5A0_0010` .. `$A5A0_0013` (L413, L414); `HK_Q2WR` (L428); `HK_Q2WM` `4 0 1 2 4 0 0` (L440).

### EF-135 · With `SETQ #3`, an AUGS or an assembler-inserted AUGD between SETQ and the block transfer leaves the four-long count intact: `rdlong …, ptra++[##24]` steps +24 (the plain index), `wrlong ##FILL_V, ptra++` steps +4 and not +16, and `rdlong …, ##H_ABS` transfers four longs — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/augs.yaml`; `language/pasm2/augd.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`
*Kind:* erratum-reproduction · boundary-map
*Relation to the documents:* agrees with SD:197-200 (the known-bugs entry names AUGS and AUGD) and with SD:7220-7222 read as the no-AUGS rule ("the index will be overridden with the number of longs": +16 here; not observed with AUGS between, where the plain index 24 is used). The index-override half is documented; its cancellation by AUGS was not measured before. The served `augs.yaml` records "AUGS and AUGD not tested".
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 24,109 bytes, SHA-256 `6349e1277df5dc3272aa195246d0680dbc4df706164ef75bb45883580d4b8dd0`; log `debug_261112-134346`.
*Coverage:* `rdlong w_a+2, ptra++[##24]`, `rdlong w_a+2, ##H_ABS`, `wrlong ##FILL_V, ptra++`, each directly after `setq #3` with the assembler's AUGS/AUGD between; 4-long block. **not tested:** an explicit hand-written `AUGS` or `AUGD` instruction (the lone-AUGD case is held, see the campaign RESULTS.md), other indices, AUGS with WRLONG/WMLONG-PTRx forms, `##` with pre-modify forms, a pending AUGS that survives the transfer (the probe read `$55` in every case). `H_ABS` has no PTRx, so it measures the count only.
*Controls:* CA_AUGPL (no SETQ, `[##24]`) +24 n1; CA_ABSREG (`setq #3` from a register) 4 longs, pointer untouched; CA_ABS1 (`##H_ABS`, no SETQ) 1 long; CA_FILL9 (`setq #3`, `wrlong #FILL9`) +16 n4; CA_FILL1 (`##FILL_V`) +4 n1.
*Support:* single-run, 3 fresh-cog repeats inside the run, identical; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation `HA_AUG` +24, n 4, start 16; `HA_ABS` 0, n 4, start 16; `HA_FILL` +4, n 4 of FILL_V; spill 0, dmg 0, probes clean · conformance satisfies SD:197-200
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pb-e1-map.spin2`; log `debug_261112-134346`.
*Result:* `HA_AUG` `24 0 1 16 4 0 0`, A = `$A5A0_0010` .. `$A5A0_0013`, PTRA `$0000_5264 -> $0000_527C` (L455, L456); `HA_ABS` `0 0 1 16 4 0 0` (L482, L483); `HA_FILL` `4 0 1 0 4 0 0`, hub W `$9A8B_7C6D` x4 at slots 2..5, PTRA `$0000_52EC -> $0000_52F0` (L503, L506).

### EF-136 · In cog execution a backward `<instr> ...,##label` (AUGS plus the instruction, the compiler's 18-bit count, label 303 longs back) misses its label on 42 S-branch instructions other than `DJNZ` and lands in hub at PC plus the field taken positive, as `DJNZ` does — `CONFIRMED`
*KB:* `language/pasm2/concepts/branch_addressing.yaml`; `language/pasm2/djnz.yaml`; `language/pasm2/djz.yaml`; `language/pasm2/djf.yaml`; `language/pasm2/djnf.yaml`; `language/pasm2/ijz.yaml`; `language/pasm2/ijnz.yaml`; `language/pasm2/tjz.yaml`; `language/pasm2/tjnz.yaml`; `language/pasm2/tjf.yaml`; `language/pasm2/tjnf.yaml`; `language/pasm2/tjs.yaml`; `language/pasm2/tjns.yaml`; `language/pasm2/tjv.yaml`; `language/pasm2/callpa.yaml`; `language/pasm2/callpb.yaml`; `language/pasm2/jint.yaml`; `language/pasm2/jnint.yaml`; `language/pasm2/jct1.yaml`; `language/pasm2/jnct1.yaml`; `language/pasm2/jct2.yaml`; `language/pasm2/jnct2.yaml`; `language/pasm2/jct3.yaml`; `language/pasm2/jnct3.yaml`; `language/pasm2/jse1.yaml`; `language/pasm2/jnse1.yaml`; `language/pasm2/jse2.yaml`; `language/pasm2/jnse2.yaml`; `language/pasm2/jse3.yaml`; `language/pasm2/jnse3.yaml`; `language/pasm2/jse4.yaml`; `language/pasm2/jnse4.yaml`; `language/pasm2/jfbw.yaml`; `language/pasm2/jnfbw.yaml`; `language/pasm2/jxfi.yaml`; `language/pasm2/jnxfi.yaml`; `language/pasm2/jxro.yaml`; `language/pasm2/jnxro.yaml`; `language/pasm2/jxrl.yaml`; `language/pasm2/jnxrl.yaml`; `language/pasm2/jatn.yaml`; `language/pasm2/jnatn.yaml`; `language/pasm2/jqmt.yaml`; `language/pasm2/jnqmt.yaml` (the DJNZ page as the control only)
*Kind:* characterization · boundary-map (positive control: EF-107)
*Relation to the documents:* documents-conflict for the cog result. The PASM2 manual (`pasm2-manual-text.txt:2192, 2209, 2613, 2648, 2673, 2690`, for DJF/DJNF, DJZ/DJNZ, IJZ/IJNZ, JATN/JNATN, JCTx and JFBW/JNFBW) says `##Label` (or a prior AUGS) is "a 20-bit signed offset (-524288 to +524287)" in whole instructions, "added to PC as-is when in Cog/LUT execution mode". The cog result (a backward target lands in hub at PC plus the 18-bit field taken positive) does not match that statement; the manual sentence is about the instruction family and does not state the 18-bit field. The Silicon Doc lists the family as `rel_imm9/ind_reg20` (`silicon-doc-text.txt:5566`) and shows `##` only as `AND address,##$FFFFF` and `DJNZ register,##far_away` (:5571-5575); the instruction table gives "jump to S" (CSV rows 190-236). The served `branch_addressing.yaml` says "Not documented: a backward ##label on any S-branch other than DJNZ ... have not been run"; this fills it for these 42.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 84,425 bytes, SHA-256 `89d9ae18b7ec89333e175f79767311f9c37e05686cd1d5aa31673c84a0ac06c4`; log `debug_261112-134407`, 2026-11-12.
*Coverage:* backward `##label` of 303 longs (field `$0003_FED1`, 18-bit count) executed in cog RAM from `$1EF`, label at cog `$0C0`, on DJZ, DJF, DJNF, IJZ, IJNZ, TJZ, TJNZ, TJF, TJNF, TJS, TJNS, TJV, CALLPA, CALLPB, JINT, JNINT, JCT1, JNCT1, JCT2, JNCT2, JCT3, JNCT3, JSE1, JNSE1, JSE2, JNSE2, JSE3, JNSE3, JSE4, JNSE4, JFBW, JNFBW, JXFI, JNXFI, JXRO, JNXRO, JXRL, JNXRL, JATN, JNATN, JQMT, JNQMT, each under the setup that makes its condition true. **not tested:** JPAT, JNPAT, JXMT, JNXMT (the rig's set-ups did not raise the PAT or XMT flag; held, see the campaign RESULTS.md), any other distance, forward `##`, a register S, LUT execution, the far form with a false condition, the CALLPA/CALLPB return, a second board.
*Controls:* positive: the near form `instr #label` (9 longs back, 9-bit S) under the same taken setup landed on its label in 3 of 3 repeats for each of the 42 (cog sled return `$0000_00C1`); negative: the near form under the not-taken setup fell through to its `JMP` in 3 of 3 for each of the 40 that have one (CALLPA and CALLPB have no not-taken form); EF-107 control: `DJNZ` far form read PC PLUS FIELD (landing `$0004_00C0`) before any other case was read; words checked for every case (AUGS `$FF00_01FF`, the CSV opcode, I = 1, D = `c_x` or the event number, field = the label's distance as an 18-bit count, near form = the same word with S = -9, fall-through = the `$1EF` JMP); the hub sled handler and the case words unchanged after every case.
*Support:* single-run, 3 fresh-cog repeats of every form, agreeing in class, value, reporter and D-after; re-derived by a second reader 2026-11-12 (all 96 verdict lines)
*Verdicts:* execution completed · observation the far form's pushed return address is `$0004_00C4` in a hub sled long, i.e. landing `$0004_00C0` = `$1EF + $3FED1`, for every one of the 42 · conformance violates the PASM2 manual's "signed offset added to PC as-is" for these 42 in cog execution
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pi-sbranch-aug.spin2`; each case runs in a fresh worker cog (near taken, near not taken, far taken; 3 repeats) with cog `$0B0..$1EE` filled with `CALL #\c_csled`, the LUT with `CALL #\c_lsled`, hub `$3F000..$43FFF` with `CALL #\HANDLER` (`JMP #\c_hsled`); the landing is read from the CALL's pushed return address; log `debug_261112-134407`.
*Result:* the far-taken (T) line of each case: class 2, value `$0004_00C0`, kind 3, return `$0004_00C4` in all three repeats (DJNZ control log:29-33, DJZ log:38-40, JNQMT log:472-474); field line `$0003_FED1 $0003_FED1 $0000_01F7 $0000_01F7`; `SUMMARY cog [LABEL PC+FIELD OFF NOTTAKEN OTHER NOREADING] of 46: 0 42 0 0 0 4` (log:935) and `DJNZ control reproduced EF-107 (1 yes) 1`; the 4 in the last column are JPAT, JNPAT, JXMT, JNXMT, which are not part of this entry.

### EF-137 · In hub execution a backward `<instr> ...,##label` (AUGS plus the instruction, the compiler's 18-bit count, label 303 longs back) lands on its label on 42 S-branch instructions other than `DJNZ`, as `DJNZ` does — `CONFIRMED`
*KB:* `language/pasm2/concepts/branch_addressing.yaml`; `language/pasm2/djnz.yaml`; `language/pasm2/djz.yaml`; `language/pasm2/djf.yaml`; `language/pasm2/djnf.yaml`; `language/pasm2/ijz.yaml`; `language/pasm2/ijnz.yaml`; `language/pasm2/tjz.yaml`; `language/pasm2/tjnz.yaml`; `language/pasm2/tjf.yaml`; `language/pasm2/tjnf.yaml`; `language/pasm2/tjs.yaml`; `language/pasm2/tjns.yaml`; `language/pasm2/tjv.yaml`; `language/pasm2/callpa.yaml`; `language/pasm2/callpb.yaml`; `language/pasm2/jint.yaml`; `language/pasm2/jnint.yaml`; `language/pasm2/jct1.yaml`; `language/pasm2/jnct1.yaml`; `language/pasm2/jct2.yaml`; `language/pasm2/jnct2.yaml`; `language/pasm2/jct3.yaml`; `language/pasm2/jnct3.yaml`; `language/pasm2/jse1.yaml`; `language/pasm2/jnse1.yaml`; `language/pasm2/jse2.yaml`; `language/pasm2/jnse2.yaml`; `language/pasm2/jse3.yaml`; `language/pasm2/jnse3.yaml`; `language/pasm2/jse4.yaml`; `language/pasm2/jnse4.yaml`; `language/pasm2/jfbw.yaml`; `language/pasm2/jnfbw.yaml`; `language/pasm2/jxfi.yaml`; `language/pasm2/jnxfi.yaml`; `language/pasm2/jxro.yaml`; `language/pasm2/jnxro.yaml`; `language/pasm2/jxrl.yaml`; `language/pasm2/jnxrl.yaml`; `language/pasm2/jatn.yaml`; `language/pasm2/jnatn.yaml`; `language/pasm2/jqmt.yaml`; `language/pasm2/jnqmt.yaml` (the DJNZ page as the control only)
*Kind:* characterization · boundary-map (positive control: EF-107)
*Relation to the documents:* agrees for the hub case: the PASM2 manual (`pasm2-manual-text.txt:2192, 2209, 2613, 2648, 2673, 2690`) says the `##Label` offset is "multiplied by 4 then added to PC when in Hub execution mode", and a backward target landing on its label is what that gives. The Silicon Doc and CSV rows are as in EF-136 (no statement of the augmented field in cog execution); the served `branch_addressing.yaml` "have not been run" is filled for these 42.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 84,425 bytes, SHA-256 `89d9ae18b7ec89333e175f79767311f9c37e05686cd1d5aa31673c84a0ac06c4`; log `debug_261112-134407`.
*Coverage:* the same 42 instructions executed in place in hub RAM, each in its own 320-long block (16 sled longs, the label, 300 sled longs, AUGS, the instruction, `JMP`), the pair 1,340 bytes after the block start and the label 136 bytes after it (field `$0003_FED1`). **not tested:** JPAT, JNPAT, JXMT, JNXMT (held), odd-byte landings (the sled word repeats only at 2-byte offsets, so a miss by an odd count would read OTHER or HUNG; none occurred), other distances, forward `##`, a register S, the far form with a false condition, the CALLPA/CALLPB return, a second board.
*Controls:* positive: the near form under the taken setup landed on its label (hub sled return = near label + 4) in 3 of 3 for each of the 42; negative: the near form under the not-taken setup fell through in 3 of 3 for each of the 40 that have one; the condition survives the `JMP D` entry into hub (the near controls show it, including JFBW/JNFBW, which the run sheet flagged as at risk); EF-107 control: the `DJNZ` far form in hub landed on its label (return `$2B20` = label `$2B1C` + 4); each hub far pair equals the cog template's word for word; words and handler checked and unchanged.
*Support:* single-run, 3 fresh-cog repeats of every form, agreeing; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation the far form's pushed return address is the block's label + 4 for each of the 42 (DJZ `$25D8` for label `$25D4`; JNQMT `$0001_18C8` for label `$0001_18C4`) · conformance satisfies the PASM2 manual's hub statement
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pi-sbranch-aug.spin2` (the hub half of the same run); log `debug_261112-134407`.
*Result:* the far-taken (T) line of each case: kind 3, return = label + 4 in all three repeats (DJNZ control log:481-485, DJZ log:490-492, JNQMT log:930-932); successive cases' returns differ by `$548` (the block stride); `SUMMARY hub [LABEL PC+FIELD OFF NOTTAKEN OTHER NOREADING] of 46: 42 0 0 0 0 4` (log:938) and `DJNZ control reproduced EF-107 (1 yes) 1`; the 4 in the last column are JPAT, JNPAT, JXMT, JNXMT, which are not part of this entry.

### EF-138 · A `SETQ #3` followed by one, two or four executed `ADD`s, by a cancelled `ADD` or by a `SKIP`-skipped `ADD`, then a `DIRx`/`OUTx`/`FLTx`/`DRVx`/`BITx`/`WRPIN`/`WXPIN`/`WYPIN`/`AKPIN` with an immediate operand, is not applied: the span covers one pin or bit (44 of 44 instructions), and Q still reads 3 afterwards — `CONFIRMED`
*KB:* `language/pasm2/dirl.yaml`; `language/pasm2/dirh.yaml`; `language/pasm2/dirc.yaml`; `language/pasm2/dirnc.yaml`; `language/pasm2/dirz.yaml`; `language/pasm2/dirnz.yaml`; `language/pasm2/dirrnd.yaml`; `language/pasm2/dirnot.yaml`; `language/pasm2/outl.yaml`; `language/pasm2/outh.yaml`; `language/pasm2/outc.yaml`; `language/pasm2/outnc.yaml`; `language/pasm2/outz.yaml`; `language/pasm2/outnz.yaml`; `language/pasm2/outrnd.yaml`; `language/pasm2/outnot.yaml`; `language/pasm2/fltl.yaml`; `language/pasm2/flth.yaml`; `language/pasm2/fltc.yaml`; `language/pasm2/fltnc.yaml`; `language/pasm2/fltz.yaml`; `language/pasm2/fltnz.yaml`; `language/pasm2/fltrnd.yaml`; `language/pasm2/fltnot.yaml`; `language/pasm2/drvl.yaml`; `language/pasm2/drvh.yaml`; `language/pasm2/drvc.yaml`; `language/pasm2/drvnc.yaml`; `language/pasm2/drvz.yaml`; `language/pasm2/drvnz.yaml`; `language/pasm2/drvrnd.yaml`; `language/pasm2/drvnot.yaml`; `language/pasm2/bitl.yaml`; `language/pasm2/bith.yaml`; `language/pasm2/bitc.yaml`; `language/pasm2/bitnc.yaml`; `language/pasm2/bitz.yaml`; `language/pasm2/bitnz.yaml`; `language/pasm2/bitrnd.yaml`; `language/pasm2/bitnot.yaml`; `language/pasm2/wrpin.yaml`; `language/pasm2/wxpin.yaml`; `language/pasm2/wypin.yaml`; `language/pasm2/akpin.yaml`; `language/pasm2/concepts/special_registers.yaml`; `language/pasm2/setq.yaml`
*Kind:* boundary-map
*Relation to the documents:* consistent with the PASM2 manual's "unless a SETQ instruction immediately precedes the DIRH / DIRL instruction" (`pasm2-manual-text.txt:2115`, the same sentence at :951, :1503-1579, :2094-2535, :3197-3271), extended from the register form, for which those sentences are written ("When Dest is a register"), to the immediate form; the instruction table says "Prior SETQ overrides D[10:6]" and does not say how far before (CSV:373-404, :240-243, :66-73). It does not support reading SD:1181-1187 ("The value written to the Q register by SETQ/SETQ2 will persist until ...") as "the span uses Q while Q persists": Q persists (MUXQ reads 3) but is not applied. The served pages say "a SETQ separated from X by other instructions is not documented" (e.g. `dirh.yaml`); this result documents it for the cases below. An ALTx between SETQ and a span is not measured here: EF-067 shows an intervening ALTD does not consume a SETQ for a block RDLONG, and the served pages state that an ALTx keeps the override for the spans.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,897 bytes, SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a`; log `debug_261112-134418`, 2026-11-12; pins P0-P7 and P32-P39 only, nothing attached.
*Coverage:* 44 instructions (DIRL DIRH DIRC DIRNC DIRZ DIRNZ DIRRND DIRNOT, the same 8 for OUT, FLT, DRV and BIT, then WRPIN, WXPIN, WYPIN, AKPIN), cog execution, immediate operand (`#0` pin base, BITx base bit 4, `#32` smart-pin base), `SETQ #3` (Q = 3) then 1, 2 or 4 `ADD f_n,#1`, or an `IF_C_AND_Z ADD` (C and Z never both set), or `SKIP #%10` + SETQ + a skipped `ADD`, then the span instruction; every C/Z variant as its set-up; 32 trials x 3 fresh-cog repeats per case; 359 cases. **not tested:** the register operand form, `ALTx`/`AUGS`/`AUGD` between SETQ and the span, `SETQ2` before a span, other intervening instruction kinds (only `ADD`, the cancelled `ADD`, the skipped `ADD`), other Q values, a separation of 3 or of more than 4, hub execution, span wrap past P31/P63.
*Controls:* probe (RDLUT, MODCZ, MUXQ read, no span): Q = 2, c_n = 0 in every repeat (45 PROBE lines); S0 (adjacent `SETQ #3`): TAKEN, 4 pins/bits, 45 of 45; NOSQ (Q = 2 left by RDLUT, no SETQ): NOT TAKEN, 45 of 45; FIELD (count 3 in the span's own field): TAKEN, 44 of 44; EF-108 on RDLONG: CANC and SKIP read one long (lines 41-48); c_n = 1 / 2 / 4 / 0 / 0 in S1 / S2 / S4 / CANC / SKIP (the intervening instructions ran, or did not, as laid out).
*Support:* single-run, 3 fresh-cog repeats x 32 trials, all agreeing; re-derived by a second reader 2026-11-12 (297 verdict lines, 359 cases)
*Verdicts:* execution completed · observation NOT TAKEN in S1, S2, S4, CANC and SKIP for 44 of 44 span instructions (RDLONG: EF-139) · conformance consistent with PM:2115 extended to the immediate form; not applicable to SD persistence as an override
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2` F02 arm; slots composed in hub from compiler-assembled words and run from cog `$1D0`; the mask read as DIRA/OUTA bits (DIRx/OUTx/FLTx/DRVx), the D register (BITx), IN of P32..P39 (WRPIN/WYPIN/AKPIN) or Z of P32..P39 by RQPIN (WXPIN); log `debug_261112-134418`.
*Result:* `CASE DIRL S1 class 2 mask $0000_0001 ...` per repeat `$0000_0002 $0000_0001 $0000_0001 $0000_0003` x3, DIRA `$0000_00FF -> $0000_00FE` (lines 59-60); `CASE DIRL S0 class 1 mask $0000_000F`, DIRA `-> $0000_00F0` (57-58); `CASE DIRL FIELD class 1 mask $0000_000F` (55); `CASE BITL S1 class 2 mask $0000_0010`, register `$FFFF_FFFF -> $FFFF_FFEF` (BITL lines 788-805); WRPIN S1 INB `$3FFF_FFFF -> $3FFF_FFFE`, S0 `-> $3FFF_FFF0` (982-983, 979-980); WXPIN S1 Z of P32 `$C3C3_0000`, P33..P39 `$5A00_000k` (1013-1015). SUMMARY S1 / S2 / S4 / CANC / SKIP `[TAKEN NOTTAKEN TAKEN-QALWAYS OTHER NOREADING] of 44: 0 44 0 0 0` (lines 1097, 1114, 1131, 1148, 1163). Q after the span (MUXQ) `$0000_0003` in S0/S1/S2/S4/CANC/SKIP, `$0000_0002` in NOSQ/FIELD.

### EF-139 · `RDLONG` after a `SETQ #3` separated by one, two or four executed `ADD`s transfers one long, and Q still reads 3 afterwards — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`; `language/pasm2/rdlong.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`
*Kind:* boundary-map
*Relation to the documents:* silent for the executed-instruction case (the same search as EF-108: SD:1181-1187 says the SETQ value persists until the listed events, none of which is an executed `ADD`); agrees with EF-108 for the cancelled and skipped cases and extends it.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,897 bytes, SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a`; log `debug_261112-134418`.
*Coverage:* `SETQ #3`, then 1, 2 or 4 `ADD f_n,#1`, then `RDLONG f_r0, f_hp` (hub pattern), plus the cancelled and skipped cases as in EF-108; hub source, cog destination f_r0..f_r7 (sentinel `$5E5E_5E5E`), cog execution, 32 trials x 3 repeats. **not tested:** WRLONG/WMLONG, SETQ2, the PTRx forms, ALTx between, other registers beyond f_r0..f_r7.
*Controls:* adjacent `SETQ #3` + RDLONG: 4 registers (f_r0..f_r3 = hub pattern, f_r4..f_r7 sentinel; line 31); a plain RDLONG after RDLUT with no SETQ: 1 register; c_n = 1 / 2 / 4 in S1 / S2 / S4; EF-108 reproduced (cancelled and skipped: 1 register, lines 41-48).
*Support:* single-run, 3 repeats x 32 trials agree; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation 1 long in S1, S2, S4, CANC, SKIP · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2`, family RDLONG; log `debug_261112-134418`, lines 25-51.
*Result:* `CASE RDLONG S1 class 2 mask $0000_0001 ...` per repeat `$0000_0002 $0000_0001 $0000_0001 $0000_0003` x3, f_r0..f_r7 after `$0000_0000 $5E5E_5E5E` x7 (lines 32-34); S2 c_n 2, S4 c_n 4 (35-40); S0 `class 1 mask $0000_000F` (29). Q after every layout with a SETQ `$0000_0003` (EF-108's "Q after was not read" is answered: it is 3).

### EF-140 · A block count above 511 does not stop or mask: `SETQ2`/`SETQ` with x = 512 and x = 600 before a LUT read, a LUT write and a cog write move x+1 longs, and the LUT or cog address wraps from `$1FF` to `$000` — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/setq2.yaml`; `architecture/hub.yaml`; `architecture/lookup_ram.yaml`
*Kind:* boundary-map
*Relation to the documents:* silent for x > 511 (SD:3261-3281 "x = number of longs, minus 1"; SD:153-154 512 longs); the served pages say the maximum is not documented. Agrees with the Silicon Doc for x = 511 (512 longs).
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,897 bytes, SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a`; log `debug_261112-134418`.
*Coverage:* x = 511, 512, 600 in a register (`SETQ2 x, RDLONG 0,hub`; `SETQ2 x, WRLONG 0,hub`; `SETQ x, WRLONG 0,hub` from cog `$000`); hub pattern 1024 longs `$A500_0000|i`, LUT pattern `$B600_0000|j`, hub destination 1040 sentinel longs. **not tested:** x > 600, cog `RDLONG` (would write `$1F8..` registers), WMLONG, a hub source or destination near the top of hub RAM, a start address other than 0 / `$000`.
*Controls:* x = 511 reads FULL for all three ops (512 longs, hub[512] stays sentinel / LUT[0..511] = hub[0..511]); GETCT pair = 2 and 8 NOPs = 16 held (line 1336); the whole-LUT dump is by scalar RDLUT/WRLONG, independent of the op.
*Support:* single-run, 3 fresh-cog repeats per cell agreeing; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation WRAP at x = 512 and x = 600 for each of the three ops (6 of 6) · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2` F14 count arm; the destination compared to four predictions (FULL, WRAP, STOP, MASK9); log `debug_261112-134418`, lines 1178-1198.
*Result:* op 0 x 512: LUT `[0 1 88 89 511] = $A500_0200 $A500_0001 $A500_0058 $A500_0059 $A500_01FF`; x 600: `$A500_0200 $A500_0201 $A500_0258 $A500_0059 $A500_01FF` (1181, 1183). Op 1 x 512: hub `[511 512 513] = $B600_01FF $B600_0000 $5E5E_5E5E`, 513 not-sentinel (1187); x 600: hub `[512 513 x x+1] = $B600_0000 $B600_0001 $B600_0058 $5E5E_5E5E`, 601 not-sentinel (1189). Op 2 x 512: hub `[512 513] = $F602_11F8 $5E5E_5E5E` (image long 0) (1195); x 600: `[512 513 x x+1] = $F602_11F8 $FB06_1301 $FC63_F90C $5E5E_5E5E` (1197). Clocks = (x+1) + 12 / 8 / 4 for ops 0 / 1 / 2.

### EF-141 · A `SETQ2 #7` block whose first LUT address is `$1FC` wraps: the read puts hub longs 0..3 at LUT `$1FC..$1FF` and 4..7 at `$000..$003`, and the write takes LUT `$1FC..$1FF` then `$000..$003` — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml`; `architecture/lookup_ram.yaml`; `language/pasm2/setq2.yaml`
*Kind:* boundary-map
*Relation to the documents:* silent (no source states the behaviour of a block that runs past `$1FF`; SD:153-154 gives 512 longs); consistent with EF-140, the same wrap.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,897 bytes, SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a`; log `debug_261112-134418`.
*Coverage:* `SETQ2 #7` with `RDLONG $1FC,hub` and `WRLONG $1FC,hub`; control first `$100`. **not tested:** other starts or counts, start addresses reached through a register or `PTRx`.
*Controls:* first `$100` reads FULL for read and write (LUT `$100..$107` = `$A500_0000..07`; hub `[0..7] = $B600_0100..07`).
*Support:* single-run, 3 repeats agree; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation WRAP, read and write · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2` F14 `$1FC` arm; log `debug_261112-134418`, lines 1199-1207.
*Result:* read: `LUT[$1FC..$1FF] $A500_0000 $A500_0001 $A500_0002 $A500_0003`, `LUT[0..3] $A500_0004 $A500_0005 $A500_0006 $A500_0007`; write: `hub[0..9] $B600_01FC $B600_01FD $B600_01FE $B600_01FF $B600_0000 $B600_0001 $B600_0002 $B600_0003 $5E5E_5E5E $5E5E_5E5E`.

### EF-142 · `ALTD` with a register holding `$204`, before a `SETQ2 #3` block `RDLONG 0,PTRA`, puts the block at LUT `$004..$007`: the D field is taken as D[8:0] — `CONFIRMED`
*KB:* `language/pasm2/altd.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/setq.yaml`
*Kind:* characterization
*Relation to the documents:* agrees with CSV:141 ("Alter D field of next instruction to D[8:0]"); EF-067's block-moves-whole result extends to this value.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,897 bytes, SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a`; log `debug_261112-134418`.
*Coverage:* one value, D register = `$204`, `SETQ2 #3`, `ALTD k_ix`, `RDLONG 0,PTRA` (no `++`). **not tested:** other values above `$1FF`, WRLONG, SETQ (cog), a `++` form.
*Controls:* the EF-067 control reproduced: `SETQ2 #3` + `RDLONG $040,PTRA++` moves the block to LUT `$040` with PTRA +16; with `ALTD` (D = `$040`) the block is at `$040` with PTRA +4 (lines 1209-1212).
*Support:* single-run, 3 repeats agree; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation TRUNC9 (block at `$004`) · conformance satisfies CSV:141
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2` F14 EF-067/ALTD arm; log `debug_261112-134418`, lines 1208-1214.
*Result:* `RAW op 7 PTRA delta 0 LUT[0..7] $5E5E_5E5E $5E5E_5E5E $5E5E_5E5E $5E5E_5E5E $A500_0000 $A500_0001 $A500_0002 $A500_0003 LUT[$1FC..$1FF] $5E5E_5E5E x4 not-SENT 4`.

### EF-143 · With the streamer pulling the FIFO (`RDFAST #0` + `RFLONG` at one long per 2 clocks), a 64-long `SETQ RDLONG`, `SETQ WRLONG` and `SETQ2 WRLONG` block takes 48..72 clocks longer than idle, at every FIFO start phase 0..7 — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml`; `architecture/hub.yaml`; `language/pasm2/wrlong.yaml`
*Kind:* characterization
*Relation to the documents:* agrees with SD:3257 for the block read ("the FIFO gets priority access and the block move must wait"), which the served text limits to RDLONG; extends it to block writes, for which the documents are silent.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,897 bytes, SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a`; log `debug_261112-134418`.
*Coverage:* 64-long block, CT-aligned, 8 trials per phase; FIFO start `hub + 4f`, f = 0..7; streamer `$B001_FFFF` (RFLONG to 32 pins, no DAC), SETXFRQ `$4000_0000`; ops `SETQ RDLONG` (cog), `SETQ WRLONG` (cog), `SETQ2 WRLONG` (LUT); block times as GETCT-to-GETCT minus the GETCT pair. **not tested:** other FIFO rates, other block lengths, SETQ2 RDLONG, WMLONG, the op's phase relative to the FIFO (uncontrolled: loaded min differs from max), a formula for the delay.
*Controls:* idle min = max in all 8 phases for every op (self-calibrated); the `SETQ RDLONG` block read is DELAYED (SD:3257); GETCT pair 2, 8 NOPs 16 (line 1336).
*Support:* repeated (2 runs per op, identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation DELAYED in all three ops · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2` F14 FIFO arm; log `debug_261112-134418`, lines 1215-1224.
*Result:* per phase `[idle min, idle max, loaded min, loaded max]`: op 0 `81 81 145 153`, `81 81 145 153`, `81 81 145 153`, `81 81 145 153`, `81 81 145 153`, `81 81 129 145`, `81 81 153 153`, `81 81 145 153`; op 1 `75 75 139 147` (phases 0-4), `75 75 123 139`, `75 75 147 147`, `75 75 139 147`; op 3 identical to op 1 (lines 1216, 1219, 1222).

### EF-144 · `SETQ`/`SETQ2` block `RDLONG`/`WRLONG` of N = 1, 3..10, 16 and 64 longs takes N + c clocks (GETCT pair removed, the SETQ included), c in 10..17 (hub-to-cog and hub-to-LUT read), 4..11 (cog-to-hub write) and 5..12 (LUT-to-hub write): one clock per long, with c depending only on (first-long slice - CT phase) mod 8 — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml`; `architecture/hub.yaml`; `language/pasm2/rdlong.yaml`; `language/pasm2/wrlong.yaml`
*Kind:* characterization
*Relation to the documents:* agrees with SD:3257 ("one long per clock") and the hardware manual statement cited in `setq_block_ops.yaml`; fills "Not documented: ... the clocks a block transfer spends before its first long moves". Reproduces EF-034's `setq8` = 2 clk/long as the average over an 8-long block (floor(t/8) = 2 in 48 of the 64 cells, 3 in the other 16) and decomposes it into a rate of 1 clock per long plus a phase-dependent start-up of 10..17; it does not refute EF-034's figure, it shows that figure is not a streaming rate (EF-INDEX row EF-034).
*Applicability:* Rev C P2, one board, bare, 200 MHz (EF-034's rig ran at 100 MHz; both count system clocks); `pnut-ts` v1.55.10 `-d`; `.bin` 26,897 bytes, SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a`; log `debug_261112-134418`.
*Coverage:* 4 ops (`SETQ RDLONG` cog `$180`, `SETQ WRLONG` cog `$180`, `SETQ2 RDLONG` LUT, `SETQ2 WRLONG` LUT), N = 1, 3, 4, 5, 6, 7, 8, 9, 10, 16, 64; first-long slice a = 0..7 (32-byte-aligned hub base + 4a); CT phase p = 0..7 at the GETCT before the op; 4 trials min and max per cell (equal in every cell), two runs per op equal. **not tested:** N above 64, hub addresses other than the aligned base + 4a, the op after other hub traffic, execution from hub, the register-count form's extra cost, other clock frequencies.
*Controls:* GETCT pair = 2 and 8 NOPs = 16 in every run (`F14 rulers held in every run (1 yes) 1`, line 1336); every cell filled, no clamped cell, two runs equal (lines 1237-1238, 1266-1267, 1293-1294, 1320-1321).
*Support:* repeated (2 runs per op; all 704 cells per op, 2,816 over the four ops, equal); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation rate r = 1 (t(64) - t(16) = 48 in all 64 (a,p) cells for each op); N = 3..10 linear with r' = 1; phase dependence class 1 · conformance satisfies SD:3257
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2` F14 sweep arm; log `debug_261112-134418`, lines 1225-1335.
*Result:* `VERDICT F14 SWEEP op 0: RATE ... 1`; `3..10 LINEAR ... r', c min, c max 1 10 17` (op 0, op 2), `1 4 11` (op 1), `1 5 12` (op 3); `PHASE op 0 N 64 dependence ... 1 profile 75 76 77 78 79 80 81 74`; `PHASE op 1 N 64 ... 69 70 71 72 73 74 75 68`; `PHASE op 3 N 64 ... 69 70 71 72 73 74 75 76`; EF-034 check `t 18..25`, 48 of 64 cells in 16..23 (line 1253). Per op and N, t(a, p) = profile[(a - p) mod 8].

### EF-145 · After `COGINIT` with D[5] = 0 and with D[5] = 1, of a running cog, a stopped cog, a cog stopped twice, the cog itself and a running cog with no `SETQ`, DIRA, OUTA, DIRB, OUTB, C, Z, the STALLI mode and the INT1..3 selectors read as in a never-used cog (0, 0, 0, 0, 0, 0, ALLOWI, selectors 0); a pending skip pattern and a REP count read as in a never-used cog (no pattern, REP count 1) after a running, a stopped and the cog itself — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`; `architecture/system-registers/dira-dirb-registers.yaml`; `architecture/system-registers/complete-system-registers-index.yaml`; `language/spin2/methods/cogstop.yaml`
*Kind:* characterization (extends EF-113 from D[5] = 0 to D[5] = 1, to DIRB/OUTB, STALLI and the INT selectors, to a twice-stopped cog and to a COGINIT without a SETQ)
*Relation to the documents:* silent for D[5] = 1 and for these items after COGINIT. The INT selectors default 0 and ALLOWI is the default "on cog start" (`silicon-doc-text.txt:2276`, :2343); the documents do not say that a COGINIT of a running or stopped cog is a cog start for them (`cog_state.yaml` "Not documented"); agrees with the load case of EF-113.
*Applicability:* Rev C P2, one board, nothing attached, pins P0..P2 and P32..P34 only, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,638 bytes, SHA-256 `cca06ab978590cb770b155375691278b24af54a9d003bbcd7e44bffe9c9ac3f0`; log `debug_261112-134124`, 2026-11-12; test cog 6, never-used baselines cogs 7 and 5.
*Coverage:* scenarios RUN, STOP, STOP2, SELF and NSQ (no SETQ), D[5] = 0 and D[5] = 1, sub-variants C = Z = 1 (sub 0) and C = Z = 0 (sub 1) for the DIR, OUT, DIRB, OUTB, STALLI and selector items, 2 repeats each (4 runs per cell); C and Z read on sub 0 only; the skip pattern and REP variants only for RUN, STOP and SELF, 2 repeats. **not tested:** a start at an address other than `$000`, `COGINIT` of a never-used cog without a load, other cogs than 6, other skip patterns or REP forms, pending ALT; the skip pattern and REP after a cog stopped twice or after a COGINIT with no SETQ.
*Controls:* a plain jump into the reader reads every item dirty (DIR 3, OUT 5, DIRB 6, OUTB 3, C 1, Z 1, STALLI 1, selectors `$654`, skip `$00`, REP `$0A`); never-used cogs 7 and 5 agree on all (0, 0, 0, 0, 0, 0, 0, 0, skip `$FF`, REP 1); the EF-113 gate reproduced.
*Support:* single-run, n = 2 repeats x 2 sub-variants per cell; re-derived by a second reader 2026-11-12 (all 342 F03/F04 readings)
*Verdicts:* execution completed · observation CLEARED, equal to the never-used cogs · conformance not applicable (no documented claim)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-134124`, lines 173-202, 238-253, 316-345, 381-396.
*Result:* `VERDICT F03 DIR P0..P2 running no load (D[5]=1): CLEARED, the never-used cogs' value $0000_0000` and the same line for each item and scenario; raw fields 35-38 all `$0000_0000`, 22-23 `$0000_0000`, 33 `$0000_0000`, GETBRK selector field `$0000_0000` (load) or `$0000_0001` (no load, the selector bits 0), skip `$FF`, REP 1.

### EF-146 · `COGINIT` with D[5] = 1 keeps PA, PB, Q, a lookup-RAM long and the CT1, CT2 and CT3 targets; with D[5] = 0 the CT1..CT3 targets and the lookup-RAM long also survive; the SETQ value goes to PTRA and not into the target's Q — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`; `language/pasm2/coginit.yaml`
*Kind:* characterization
*Relation to the documents:* silent on PA/PB/Q/LUT/CT after `COGINIT` with D[5] = 1 (`cog_state.yaml` "Not documented"); consistent with SD:404 (SETQ value into PTRA; cleared without a SETQ) and with `silicon-doc-text.txt:395-398` (S into PTRB: PTRB read `$0000_19B0` = S after a load and `$0000_0000` = S after a start at 0 with D[5] = 1).
*Applicability:* Rev C P2, one board, nothing attached, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,638 bytes, SHA-256 `cca06ab978590cb770b155375691278b24af54a9d003bbcd7e44bffe9c9ac3f0`; log `debug_261112-134124`; test cog 6.
*Coverage:* D[5] = 1: PA `$DA00_00A1`, PB `$DA00_00B1`, Q `$DA00_0051`, LUT `$DA00_0071`, CT1..3 firing 7..39 clocks after targets set 2.0, 2.5, 3.0 ms ahead, RUN, STOP, STOP2, NSQ (SELF: Q equals the SETQ value as well as the value set, so not separable); D[5] = 0: CT1..3 firing 15..37 clocks after target and LUT `$DA00_0071` (RUN, STOP, STOP2, SELF, NSQ), PA/PB taking the image's `$1A6E_00A1` / `$1A6E_00B1` and Q reading `$0000_01F7` (also with no SETQ, NSQ). **not tested:** LUT beyond one long, CT after more than 3 ms, the no-load start of a never-used cog, PTRA/PTRB beyond one value each, other cogs.
*Controls:* the plain-jump control reads all dirty; never-used cogs read PA `$1A6E_00A1`, PB `$1A6E_00B1`, Q `$0000_01F7`, LUT `$FDA7_C4F9` / `$FD63_A81A`, CT1..3 flags already set at start (event word `$0E`); the dirty values equal neither.
*Support:* single-run, 4 runs per cell; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation KEPT / IMAGE / `$1F7` as stated · conformance agrees with SD:404
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-134124`, lines 203-237, 346-380 (rows 28-51 and 100-123).
*Result:* `VERDICT F03 Q running no load (D[5]=1): KEPT, the value set before the COGINIT $DA00_0051` (the SETQ value in PTRA was `$0000_5A40`); `VERDICT F03 Q running, no SETQ no load (D[5]=1): KEPT ... $DA00_0051`; `VERDICT F03 Q running, no SETQ load (D[5]=0): $1F7, as with a load (EF-113) $0000_01F7`; `VERDICT F03 PTRA, no SETQ load (D[5]=0): ZERO, as SD:404 says`; raw PTRB `$0000_19B0` (load) / `$0000_0000` (D[5] = 1, S = 0).

### EF-147 · A cog's hardware stack is not cleared by `COGSTOP` or `COGINIT`: one `COGINIT` of a running cog or of the cog itself adds one entry, `COGSTOP` then `COGINIT` adds two, two `COGSTOP`s then `COGINIT` adds three; the first added entry holds the cog's C and Z and an address 0 to 2 longs from the hold or COGINIT site, the rest read 0 — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`
*Kind:* characterization (explains the extra entries EF-113 left open)
*Relation to the documents:* silent (the Silicon Doc names the 8-level stack, `silicon-doc-text.txt:166`, nothing about COGSTOP/COGINIT); extends EF-113 (its `$C000_0059`, `$C000_005F` and the leading 0).
*Applicability:* Rev C P2, one board, nothing attached, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,638 bytes, SHA-256 `cca06ab978590cb770b155375691278b24af54a9d003bbcd7e44bffe9c9ac3f0`; log `debug_261112-134124`; test cog 6.
*Coverage:* eight pushes (`$5A00_0001..8`), then RUN (1 entry), STOP (2), STOP2 (3), SELF (1), NSQ (1), D[5] = 0 and D[5] = 1, sub 0 (C = Z = 1) and sub 1 (C = Z = 0), 2 repeats: the pops read k added entries ahead of the newest remaining pushes; the entry next to the pushes: sub 0 `$C000_00A9` (C 1, Z 1, bits 29..20 0, address = hold site `$0A8` + 1), sub 1 `$0000_00AB` (C 0, Z 0, address = hold site `$0AB` + 0), self `$C000_00B2` / `$0000_00B5` (COGINIT site + 2); the entries after it read 0. **not tested:** which of COGSTOP and COGINIT pushes a given entry (only the counts and the STOP2 - STOP difference are measured), other hold instructions, depth beyond 3 added entries, interrupt cases, why the held-JMP offset is 1 at one site and 0 at the other (unexplained), other cogs.
*Controls:* the plain jump reads the eight pushes with no added entry; never-used cogs read all 0.
*Support:* single-run, 4 runs per cell, identical in both modes; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation counts 1 / 2 / 3 / 1 / 1; C and Z match the flags at the hold (jointly), bits 29..20 zero, address minus site NOT CONSTANT (hold: +1 at site A, +0 at site B; itself: +2) · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-134124`, lines 272-313 and 415-456 (rows 28-51 and 100-123).
*Result:* `VERDICT F03 stack stopped twice load (D[5]=0): KEPT, ... this many added entries 3`; pops for stopped twice `$0000_0000 $0000_0000 $C000_00A9 $5A00_0008 ... $5A00_0004`; `VERDICT F03 stack, two COGSTOPs against one load (D[5]=0): ONE MORE added entry: the second COGSTOP of a stopped cog adds one`; `VERDICT F03 stack cause, C and Z (jointly) running: MATCH the flags at the hold in every run`; `... bits 29..20 running: ZERO in every run`; `... address minus site running: NOT CONSTANT`; `... itself: CONSTANT at both sites, offset 2`.

### EF-148 · After `COGINIT` with D[5] = 1 (a start at S = 0), the Goertzel accumulators keep their running totals across a running, a stopped, a twice-stopped, the cog-itself and a no-SETQ restart (24 of 24 rows) — `CONFIRMED`
*KB:* `architecture/cog_state.yaml`; `language/pasm2/getxacc.yaml`; `architecture/streamer/dds-goertzel.yaml`
*Kind:* characterization (extends EF-069 and EF-056: the idle-streamer no-clear is theirs; this entry claims only the D[5] = 1 restart)
*Relation to the documents:* the accumulator-clearing part contradicts `silicon-doc-text.txt:1604` and the instruction table (CSV:289, "clear accumulators") for the idle streamer, as EF-069 already records (agrees with EF-069 and `getxacc.yaml`); the `COGINIT` part is silent (`cog_state.yaml`).
*Applicability:* Rev C P2, one board, nothing attached, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,638 bytes, SHA-256 `cca06ab978590cb770b155375691278b24af54a9d003bbcd7e44bffe9c9ac3f0`; log `debug_261112-134124`; test cog 6.
*Coverage:* SINC1 DDS/Goertzel, 3 commands of 64, 64 and 128 clocks, input P0 driven high, base+0 summed, sine/cosine bytes `$10`/`$20`, reads between them; the reader reads after RUN, STOP, STOP2, SELF, NSQ with D[5] = 1, 24 rows: the reader's X accumulator = c2x + `$1000` and Y = c2y + `$800` in every row. The same running totals ran on in cog 6 across the whole program (c0 of a row = the previous row's accumulator). **not tested:** D[5] = 0 (its model premise failed on the first burst; held), a different cog (all commands ran in cog 6, so a per-cog accumulator cannot be told from one the hardware keeps across cogs; never-used cogs 7 and 5 read 0 before any Goertzel use), a non-idle streamer at the COGINIT, SINC2, XZERO.
*Controls:* the plain jump reads KEPT; never-used cogs read 0.
*Support:* single-run, 24 rows; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation RUNNING TOTALS, KEPT · conformance violates the documented "clear accumulators" for the idle streamer (known: EF-069)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-134124`, lines 403-414 (rows 100-123).
*Result:* `VERDICT F03 Goertzel X model no load (D[5]=1): RUNNING TOTALS: a read does not clear them, against CSV:289`; `... Goertzel X (cosine) stopped no load (D[5]=1): KEPT ... $0003_9FE0`; row 1: c0x `$0002_FFE0`, c1x `$0003_07E0`, c2x `$0003_0FE0`, reader X accumulator `$0003_1FE0`.

### EF-149 · After `COGINIT` of a running cog, of a stopped cog and of the cog itself, with D[5] = 0 and with D[5] = 1, the INT, XRL, ATN and QMT event flags read cleared, and the SE1..SE4, FBW, XFI and XRO flags read as they were set before the restart — `CONFIRMED`
*KB:* `architecture/event_system.yaml`; `architecture/cog_state.yaml`
*Kind:* characterization and conformance (the four documented flags)
*Relation to the documents:* agrees with "Cleared on cog start" for INT, XRL, ATN, QMT (`silicon-doc-text.txt:2129`, :2195, :2202, :2209) and shows that `COGINIT` of a running cog and of the cog itself count as a start for them; the documents are silent on the other twelve and on whether they clear (`event_system.yaml`).
*Applicability:* Rev C P2, one board, nothing attached, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,638 bytes, SHA-256 `cca06ab978590cb770b155375691278b24af54a9d003bbcd7e44bffe9c9ac3f0`; log `debug_261112-134124`; test cog 6.
*Coverage:* each flag set before the restart by its own route (INT: TRGINT1 into a counting ISR, ISR count 1; SE1..4: SETSEn reading LUT `$1FC..$1FF` then RDLUT; FBW: RDFAST + 17 RFLONG; XFI, XRO: `XINIT $4000_0004,#0`; XRL: `XINIT $300F_0004,$1F1F_1F1F`; ATN: its own COGATN; QMT: GETQX with no CORDIC command), restart by cog 0 100 us later (RUN, STOP) or by the cog itself (SELF), D[5] = 0 and 1, 2 repeats. **not tested:** CT1, CT2, CT3 (level flags set again by their sensor: no reading), PAT and XMT (the control did not read set: RIG FAIL, held), other set-up routes, restart delays other than 100 us, other cogs.
*Controls:* the plain jump's pass 1 reads the flag set (event word `$0000_FAFF`; 14 of 16 flags); pass 2 about 5 ms later reads it clear except CT1..3 (`$0000_000E`), so the sensors of the 12 non-CT flags do not set them again; V_NONE (the same start, nothing set) reads 0 for every flag (`$0000_0000` in all 12 rows); STOP reads the four documented flags cleared.
*Support:* single-run, 2 repeats per cell, identical in all 12 event restart rows; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed (PAT and XMT excluded) · observation as stated · conformance satisfies for the four documented flags
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-134124`, lines 459-565 (rows 84-99 and 156-171).
*Result:* restart rows event word `$0000_1AFE` (12 of 12), JMP pass 1 `$0000_FAFF`, pass 2 `$0000_000E`; `VERDICT F04 the four documented flags running: COUNTS as a cog start: all four CLEARED`; `MAP F04 running load (D[5]=0) ... 2 15 15 15 1 1 1 1 9 1 9 1 1 2 2 2` (the 15s are CT1..3 and the 9s are PAT and XMT, not part of this entry).

### EF-150 · In hub execution, 64 additional straight-line `NOP`s or `ADD acc,#1` cost 128 clocks in every one of eight hub phases (2 clocks per instruction), and a 32-instruction run costs exactly 64 — `CONFIRMED`
*KB:* `language/pasm2/hubexec.yaml`; `language/pasm2/concepts/execution_modes.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml`; `architecture/cog.yaml`; `architecture/fifo.yaml`; `language/spin2/constructs/inline_pasm.yaml`; `language/spin2/integration/spin2-pasm2-integration.yaml`; `guides/pasm2-getting-started.yaml`
*Kind:* characterization
*Relation to the documents:* agrees with the instruction table's hub column "same" for NOP and ADD (CSV:25, CSV:34); silent on a general rule (`hubexec.yaml` records "Not documented"); the measured rule is stated for these two instructions only.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`, 2026-11-12. Every case ran in 3 fresh worker cogs x 8 passes (pass k = a hub read, then `WAITX k`, k = 0..7, so the cog's place in the hub rotation sweeps); intervals are GETCT-to-GETCT less the 2-clock base (EF-035).
*Coverage:* 32 and 96 `NOP`s and 32 and 96 `ADD acc,#1` in hub, eight hub phases; cog and LUT 32/96 NOP sleds as controls. **not tested:** other instructions, runs outside 32..96, other cogs loading the hub, a streamer or FIFO client active, a branch into the run at other alignments.
*Controls:* cog and LUT sleds cost 64 and 192 flat (lines 88-99); GETCT pair 2; hub NOP NOP 4.
*Support:* single-run, 24 passes per case, all equal; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation 128 per 64 instructions in every pass; start cost 0 · conformance satisfies the table's "same"
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm H1; log `debug_261112-134433`.
*Result:* dt (base 2 included), every pass and repeat: hub 32 NOPs 66, 96 NOPs 194; hub 32 ADDs 66, 96 ADDs 194 (lines 100-111); `64 more instructions lowest, highest; start cost lowest, highest` `128 128 0 0` (lines 1889, 1891).

### EF-151 · A `REP` over one or four `NOP`s executed from hub costs, per extra iteration, the same as the same body as a `DJNZ` loop: 16 clocks for a one-`NOP` body and 24 for a four-`NOP` body, so the hidden jump costs 14 and 16 clocks — `CONFIRMED`
*KB:* `language/pasm2/hubexec.yaml`; `language/pasm2/concepts/execution_modes.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml`; `language/pasm2/concepts/rep_instruction.yaml`; `language/pasm2/rep.yaml`; `language/pasm2/idioms/loop-control.yaml`; `language/pasm2/djnz.yaml`
*Kind:* characterization
*Relation to the documents:* silent on the cost (SD:773 says only "a hidden jump to get back to the top"); the 14 and 16 measured lie inside the taken hub `DJNZ` range "2 or 13...20" (CSV:193). The cog form has no cost (SD:755 "without branching delays"): cog REP 8 -> 16 iterations adds 16 and 128 clocks (2 per `NOP`).
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes per case.
*Coverage:* `REP #1,#8`/`#16` over one `NOP` and `REP #4,#8`/`#16` over four `NOP`s, and `DJNZ` loops of the same bodies, in hub at the program's two paired routine addresses (equal modulo 32 bytes), eight hub phases; cog REP as controls. **not tested:** other bodies, lengths other than 1 and 4, counts other than 8 and 16, other alignments, `REP` with a register count or count 0, the first iteration's cost.
*Controls:* cog REP costs 18, 34, 66, 130 flat (lines 112-123); the hub `DJNZ` loops give the difference per pass.
*Support:* single-run, 24 passes per case; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation REP difference = DJNZ difference in all 16 (case, pass) cells · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm H2; log `debug_261112-134433`.
*Result:* 8 more iterations: hub REP 1 x 16 less 1 x 8 = 128 and hub DJNZ 1 x 16 less 1 x 8 = 128 in every pass; REP 4 and DJNZ 4 = 192 in every pass; J = 128 - 16 = 112 and 192 - 64 = 128 (lines 1893-1898). Totals dt: hub REP 1 x 8 `115 122 121 120 119 118 117 116`; hub DJNZ 1 x 8 `123 122 121 120 119 118 117 124`; hub REP 4 x 16 `369 368 367 374 373 372 371 370`; hub DJNZ 4 x 16 `369 376 375 374 373 372 371 370`.

### EF-152 · `JMP #\` from hub code to a cog or LUT target takes 4 clocks in every hub phase, as from cog; hub to hub takes 13..20 — `CONFIRMED`
*KB:* `language/pasm2/concepts/branch_addressing.yaml`; `language/pasm2/jmp.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml`; `language/pasm2/concepts/execution_modes.yaml`; `language/pasm2/hubexec.yaml`
*Kind:* characterization
*Relation to the documents:* the instruction table's hub column gives `13...20` for `JMP #\A` with no target qualifier (CSV:426; cog/LUT 4); `execution_modes.yaml` says "13...20 clocks for a branch instruction executed from hub. Not documented: a separate figure for a branch whose target is in cog or LUT". The measurement answers that: a hub-executed branch to a cog or LUT target is 4; 13..20 is the hub-to-hub figure. A refinement of the table's reading, not a contradiction of the hub-to-hub range (SD:743 gives hub-to-cog as always absolute, no clock count).
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes per case.
*Coverage:* `JMP #\` to a `GETCT` target: cog-to-cog, cog-to-LUT, hub-to-cog, hub-to-LUT (flat), hub-to-hub (context). **not tested:** relative forms, other source or target addresses, conditional jumps.
*Controls:* cog-to-cog and cog-to-LUT flat (lines 148-153).
*Support:* single-run, 24 passes per case; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation 4 and 4 flat; 13..20 over the phases · conformance refines the table's hub column (4 to a cog or LUT target)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm H3; log `debug_261112-134433`.
*Result:* dt 6 in all 8 passes for cog to cog, cog to LUT, hub to cog, hub to LUT (lines 148-159); hub to hub `17 16 15 22 21 20 19 18` (line 160), `13 20` (line 1901).

### EF-153 · A `TRGINT1` interrupt branch taken one instruction after the trigger costs 4 clocks to a cog ISR and 13..20 to a hub ISR, the same figures as an explicit `CALLD reg,reg WCZ` to the same place, whether the main code runs from cog or from hub; an explicit `CALLD` from hub to a cog target costs 4 — `CONFIRMED`
*KB:* `architecture/interrupts.yaml`; `language/pasm2/trgint1.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`; `architecture/event_system.yaml`; `language/pasm2/reti1.yaml`
*Kind:* characterization
*Relation to the documents:* the clock count of the interrupt branch is silent (`interrupts.yaml` "Not documented: a clock count for the interrupt branch"); agrees with SD:2359 that the branch is an inserted `CALLD IRETx,IJMPx WCZ` and with CSV:181 (CALLD 4 cog/LUT, 13...20 hub) for the hub-ISR range. The served `interrupts.yaml` and `event_interrupt_config.yaml` say "CALLD takes 13...20 in hub execution"; the measured explicit `CALLD` from hub to a cog target is 4 (log 181-198), and 13..20 applies to a hub target.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes per placement. **Premise:** `TRGINT1` costs under ALLOWI what its STALLI ruler measured (2); supported (three independent branch figures agree, and a 20-fold amplifier gives h = 4), not isolated.
*Coverage:* INT1 by `TRGINT1`, 16 `ADD acc,#1` after it; main code in cog and in hub (ADD 2 clocks, EF-150), ISR in cog and in hub; one `TRGINT1`, one ISR. For the hub ISR only the range 13..20 equals the explicit `CALLD`'s; pass by pass the two differ by a phase offset, each covering 13..20 once. **not tested:** INT2/INT3, an ISR in LUT, other trigger sources here (see EF-154), `TRGINT1` immediately before a multi-clock instruction other than WAITX, an ISR's return time.
*Controls:* the explicit `CALLD reg,reg WCZ` to the ISR's first instruction (self-calibrated; no interrupt); rulers: 32 cog ADDs 64, TRGINT1 under STALLI 2 in cog and hub, ADDCT1 2.
*Support:* single-run, 24 passes per placement; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation cog ISR: branch 4 = the explicit CALLD's 4 in every pass; hub ISR: branch range 13..20 = the explicit CALLD's range · conformance satisfies SD:2359 and CSV:181
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm I1; log `debug_261112-134433`.
*Result:* ADDs before the branch k = 1 in every pass. `TRGINT1` start to the ISR's first instruction: 8, 8 (cog ISR; main in cog and in hub), 17..24 (hub ISR; both mains). Branch B = (g - t0 - 2) - 2 - 2k: 4 (cog ISR), 13..20 (hub ISR, every value once over the eight phases). Explicit CALLD Bx: 4 (cog and hub main to cog), 13..20 (to hub). Lines 1913-1936; raw g - t0: cog main, cog ISR `10` x 8 (236); hub ISR, cog main `20 19 26 25 24 23 22 21` (272); explicit CALLD cog to hub `22 21 20 19 18 17 16 15` (200). IRET1 `$8A` = the 2nd ADD (line 238).

### EF-154 · A `CT1` event reaches a cog ISR 8 or 9 clocks after its target, with the branch costing the same 4 clocks as the `TRGINT1` branch, whether the main code runs from cog or hub — `CONFIRMED`
*KB:* `architecture/interrupts.yaml`; `architecture/event_system.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`; `language/pasm2/addct1.yaml`
*Kind:* characterization
*Relation to the documents:* silent on a clock count (`event_system.yaml` "Not documented as a clock count").
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes. Premise as EF-153 (a TRGINT1-free branch figure agrees).
*Coverage:* `ADDCT1` to D = 16..23 clocks after its `GETCT`, 32 ADDs, INT1 on CT-passed-CT1, ISR in cog, main in cog and in hub (ADD-aligned targets). **not tested:** CT2/CT3, other event sources, an ISR in hub, D beyond 23, an event during a multi-clock instruction.
*Controls:* ADDCT1 ruler 2 (cog and hub), ADD ruler 64 per 32.
*Support:* single-run, 24 passes per placement; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation latency 8..9; branch 4 in every pass · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm I2; log `debug_261112-134433`.
*Result:* L = g - target = `8 9 8 9 8 9 8 9` (D = 16..23); ADDs before the branch n = `8 9 9 10 10 11 11 12`; B = 4 in all passes; `RANGE ... 8 9`, `SAME BRANCH AS TRGINT1 ... 4` for both mains (lines 1937-1944; raw g - t0 `24 26 26 28 28 30 30 32`, n `8 9 9 10 10 11 11 12`, lines 317-318).

### EF-155 · In an INT1 ISR entered on the attention event (event 14) the attention flag still reads 1 and the INT flag reads 1; in an ISR entered on a `CT1` event the INT flag reads 1; and `POLLCT1` read twice with CT past CT1 and INT1 off reads 1 both times — `CONFIRMED`
*KB:* `architecture/interrupts.yaml`; `architecture/event_system.yaml`; `language/pasm2/pollatn.yaml`; `language/pasm2/pollint.yaml`; `language/pasm2/pollct1.yaml`; `architecture/cog_attention.yaml`
*Kind:* characterization
*Relation to the documents:* silent on the branch and the ATN flag (`interrupts.yaml` "Not documented: whether an interrupt branch clears its source's event flag"); agrees with SD:2130 (the INT flag is set whenever interrupt 1, 2 or 3 occurs) and with SD:2137's level definition for CT1 ("MSB of CT minus CT1 is 0"). The CT1 control reads are not a branch result: the CT1 flag is a level, so whether the branch clears it cannot be separated.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; two cogs for the attention arm.
*Coverage:* ATN as the INT1 source (24 passes), CT1 as the INT1 source (48 passes), TRGINT1 (arm S); the control polls CT1 twice with INT1 off. **not tested:** other flags or sources, INT2/INT3, whether the flag clears later in the ISR, a CT1 clear, the attention latency (held).
*Controls:* in the poll form a single `POLLATN` clears the flag and 20 or more later polls read 0, so a 1 in the ISR is the flag still set; CT1: first poll 1, second 1.
*Support:* single-run; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation ATN flag 1 in 24 of 24; INT flag 1 in all; CT1 control 1, 1 · conformance satisfies SD:2130 and SD:2137
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arms I3 and I4; log `debug_261112-134433`.
*Result:* `ATN flag: NOT CLEARED` (line 1953); ISR flag word 8,195 = `$0000_2003` (bit 0 attention flag 1, bit 1 INT flag 1, accumulator 32 in the upper byte); `I flags: control first poll lowest, highest; second poll lowest, highest` `1 1 1 1`; `CT1 ISR passes read, CT1 flag set in, INT flag set in` `48 48 48` (lines 1945-1946); `INT flag: SET` (1948).

### EF-156 · A `CT1` interrupt branch, with INT1 on CT1, ISR and sleds in cog, is not taken between `SETQ` and the instruction after it, between `AUGS` and the instruction after it, between `ALTD` and its target, or between `GETCT ... WC` and the next `GETCT` — `CONFIRMED`
*KB:* `architecture/interrupts.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/augs.yaml`; `language/pasm2/altd.yaml`; `language/pasm2/getct.yaml`; `architecture/event_system.yaml`; `language/pasm2/concepts/special_registers.yaml`
*Kind:* conformance
*Relation to the documents:* agrees with SD:2349-2351 and the CSV shield column (CSV:337 SETQ, CSV:432 AUGS, CSV:141 ALTD, CSV:284 GETCT with WC).
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes.
*Coverage:* CT1 event, INT1, ISR and sleds in cog RAM, eight event alignments D = 16..23, 16-pair sleds; the plain `NOP` sled lands on both parities. **not tested:** main in hub, other sources, an ISR in hub, an in-flight state (not reachable: the branch never came inside a pair), `CRCNIB`/`SCA`/`SCAS`/`GETXACC`/`XORO32`/`XBYTE`, `AUGD`.
*Controls:* the `NOP` sled: 12 even and 12 odd landings, 0 bad.
*Support:* single-run, 24 passes per shield; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation 24 of 24 landings on pair boundaries per shield · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm I5; log `debug_261112-134433`.
*Result:* landing slot = IRET1 - sled base: NOP `8 9 9 10 10 11 11 12` (IRET1 153..157, line 384); SETQ `8 10 10 10 10 12 12 12` (402); AUGS (420), ALTD (438), GETCT WC (456) the same; ISR start after the CT1 target: NOP `8 9 8 9 8 9 8 9`, shielded `8 11 10 9 8 11 10 9`; `DEFERS` x 4 (1959, 1964, 1969, 1974). The three "in flight NOT REACHABLE" lines are not readings.

### EF-157 · An interrupt raised by 20 `TRGINT1`s inside a `REP #2,#20` block, in cog or in hub, is held to the end of the block and not lost: one ISR starts 4 clocks after the block's end with IRET1 at the first instruction after it; a `CT1` target inside a cog `REP #1,#60` gives no ISR inside the block and one ISR 4 clocks after it — `CONFIRMED`
*KB:* `language/pasm2/rep.yaml`; `language/pasm2/concepts/rep_instruction.yaml`; `architecture/cog_state.yaml`; `language/pasm2/idioms/loop-control.yaml`; `architecture/interrupts.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`
*Kind:* conformance
*Relation to the documents:* agrees with SD:2352 ("REP must not be executing or active ... before the interrupt branch can happen; ... any pending interrupt is allowed to branch"; the quoted text splices SD:2347, :2352, :2357); the literal reading of SD:775 "Interrupts will be ignored during REP looping" (an interrupt during the REP is lost) is contradicted. The served YAML carries both sentences (`rep.yaml`).
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes. **Premise** as EF-153; the 20-fold amplifier in this arm supports it.
*Coverage:* `TRGINT1` x 20 inside `REP #2,#20` in cog and in hub; a CT1 target 30 clocks into `REP #1,#60` over `NOP`s (cog); ISR in cog; cog main. "Held, not lost" is shown by the TRGINT1 forms (cog and hub: 20 triggers, one ISR, h = 4); the CT1 form cannot separate held from raised again by the level flag (EF-155), so it shows no ISR inside and one after. **not tested:** the debug interrupt (the served YAML says non-stallable debug interrupts too), hub CT1, INT2/INT3, other REP forms, an interrupt at the REP's first or last iteration.
*Controls:* the same blocks with no branch possible (STALLI, or INT1 off): cog REP 82, CT1 REP 124, hub REP self-calibrated pass by pass; ISRs inside 0.
*Support:* single-run, 24 passes per case; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation TRGINT1 forms 24 of 24 held, 0 lost, 0 broke in; CT1 form one ISR after the block · conformance agrees with SD:2352, violates the literal SD:775
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm I6; log `debug_261112-134433`.
*Result:* `passes held, lost, broke in, other` `24 0 0 0`; `the ISR's start less the block's end ...` `4 4 0 0` for cog TRGINT1, cog CT1, hub TRGINT1 (lines 1978-1979, 1983-1984, 1987-1988); IRET1 268 (`i_rtg_a`), 332 (`i_rct_a`), 15,428 (`hi_rtg_a`); ISR count 1 for the 20 triggers.

### EF-158 · A `TRGINT1` executed immediately before a `WAITX #200` is not cut into the wait: the ISR runs once, 4 clocks after the wait ends, with IRET1 at the first instruction after the `WAITX` — `CONFIRMED`
*KB:* `architecture/interrupts.yaml`; `language/pasm2/waitx.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`
*Kind:* conformance
*Relation to the documents:* agrees with SD:2354 ("The cog must not be stalled in any WAITx instruction").
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes. **Premise** as EF-153.
*Coverage:* cog main, cog ISR, `WAITX #200`; the `TRGINT1` immediately before it (EF-153's k = 1: the instruction after `TRGINT1` always runs first, so this shows that a 200-clock WAITX is not cut short, not that WAITX adds a hold-off beyond that). **not tested:** hub main, `WAITX` of other lengths, `WAITx` other than `WAITX`, `WAITSEx`/`WAITCT`/`WAITATN`, a CT1 event during the wait (held as unexplained, see the campaign RESULTS.md).
*Controls:* `ADDCT1` + `WAITX #200` 204; `TRGINT1` + `WAITX #200` under STALLI 204, ISRs inside 0.
*Support:* single-run, 24 passes; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation ISR once, h = 4, IRET1 = the first instruction after the wait · conformance satisfies SD:2354
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm I6; log `debug_261112-134433`.
*Result:* TRGINT1 before WAITX: g - t0 210, IRET1 374 (= `i_wtg_a`), ISR count 1, `HELD TO THE END` (lines 586-591, 1996-1998); control dt 206.

### EF-159 · An INT1 branch starts the ISR with C and Z taken from IJMP1 bits 31 and 30, stores the main code's C, Z and the address of the next instruction in IRET1 as `{C, Z, 10'b0, PC[19:0]}` (a hub address when the main code runs from hub), and `RETI1` restores C and Z — `CONFIRMED`
*KB:* `architecture/interrupts.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`; `language/pasm2/reti1.yaml`; `language/pasm2/special-registers.yaml`; `architecture/debug_interrupt.yaml`
*Kind:* conformance
*Relation to the documents:* agrees with CSV:181 (CALLD writes `{C, Z, 10'b0, PC[19:0]}`, C = S[31], Z = S[30]), SD:2294 and SD:2359; the sources are silent on whether the PC takes S[19:0] only, and the ISR was reached with IJMP1 bit 30 or 31 set, so those bits did not disturb the branch.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes per variant.
*Coverage:* TRGINT1, INT1, ISR in cog; main code in cog and in hub; variant A (main C 1, Z 0, IJMP1 bit 30) and B (main C 0, Z 1, IJMP1 bit 31). **not tested:** INT2/INT3, an ISR in hub, IJMP1 with both bits set, bits above 19 of the PC field set in IJMP1.
*Controls:* NOP-at-the-site controls with each variant's flags read every value the main code set, C and Z included (lines 604-657, 712-765).
*Support:* single-run, 24 passes per variant; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation entry C,Z = IJMP1's; IRET1 C,Z = the main code's; bits 29..20 zero; PC = the next ADD; after RETI1 C,Z = the main code's · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm S; log `debug_261112-134433`.
*Result:* variant A, cog main: entry C 0, Z 1; IRET1 `$8000_0096`; after C 1, Z 0. Variant B: entry C 1, Z 0; IRET1 `$4000_0096`; after C 0, Z 1 (lines 664-665, 691-692). Hub main IRET1 `$8000_3CA0`, `$4000_3CA0`. Verdicts at lines 2001-2005, 2017-2021.

### EF-160 · Over the items tested (Q, PA, PB, PTRA, PTRB, one cog register, the 8-level stack, a QMUL started before the branch, the INT flag, and the FIFO read position in cog main), the INT1 branch and `RETI1` save and restore only C, Z and PC: the ISR sees the main code's values and its changes persist, the branch pushes nothing, and a `QMUL` started before the branch returns its product after `RETI1` — `CONFIRMED`
*KB:* `architecture/interrupts.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`; `architecture/cog_state.yaml`; `language/pasm2/concepts/special_registers.yaml`; `language/pasm2/muxq.yaml`; `architecture/fifo.yaml`; `architecture/cordic.yaml`
*Kind:* characterization
*Relation to the documents:* silent beyond "C/Z flags and return address" (`interrupts.yaml` "Not documented: any other automatic save"); consistent with SD:2359 (an inserted `CALLD`, which saves only C, Z and PC).
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes per variant and memory.
*Coverage:* TRGINT1, INT1, ISR in cog; main in cog (FIFO items) and in hub (FIFO not measured); items: Q (`SETQ` then `MUXQ`), PA, PB, PTRA, PTRB, one cog register, the hardware stack (main pushes three, the ISR pops one and pushes it back and pushes one more), the FIFO (`RDFAST`, two `RFLONG`, the ISR reads one), a `QMUL` issued about 14 clocks before the trigger (the figure derived from the instruction list, not measured), the INT flag. Two readings are weak: the FIFO pointer reads the same because no FIFO read lay between the two GETPTRs, and the CORDIC result survives only because the ISR issues no CORDIC operation. **not tested:** INT2/INT3, an ISR that issues CORDIC or FIFO operations of its own, nested interrupts, the debug interrupt, an interrupt landing at any other instruction boundary, hub-main FIFO.
*Controls:* NOP at the site: every item read the main code's value back (both flag variants).
*Support:* single-run, 24 passes per variant and memory; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation each ISR value persisted; the ISR saw each main value first · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm S; log `debug_261112-134433`.
*Result:* the ISR saw Q `$5A5A_0001`, PA `$A5A5_0002`, PB `$5A5A_0003`, PTRA `$0003_4561`, PTRB `$0006_789A`, register `$C0DE_0007`, stack top `$6000_0003`; main saw after RETI1 Q `$0000_01A5`, PA `$1111_0002`, PB `$2222_0003`, PTRA `$0001_1111`, PTRB `$0002_2222`, register `$15A0_0007`; stack pops `$6000_0004 $6000_0003 $6000_0002 $6000_0001` (4 pops to the guard); FIFO: the ISR read `$F1F0_0002`, main after `$F1F0_0003`; GETQX `$04FE_D79D`, QMT 0; INT flag 1 (lines 664-665; verdicts 2006-2016, 2022-2032).

### EF-161 · A skip pattern in force when an INT1 branch lands resumes after `RETI1` at the slots it would have skipped, and the ISR runs unskipped, for `SKIP` and `SKIPF` in cog and in hub — `CONFIRMED`
*KB:* `language/pasm2/concepts/instruction_skipping.yaml`; `language/pasm2/concepts/skipf_branching.yaml`; `language/pasm2/skip.yaml`; `language/pasm2/skipf.yaml`; `language/pasm2/getbrk.yaml`; `architecture/interrupts.yaml`
*Kind:* conformance
*Relation to the documents:* agrees with SD:791 ("an interrupt service routine will execute normally during a skipping sequence, with the skipping sequence resuming upon its completion") and with SD:780 read as "the ISR's own instructions are not skipped"; hub `SKIPF` follows SKIP (SD:793, EF-122).
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes.
*Coverage:* pattern `$3406` over 16 `BITH` slots (slots 1, 2, 10, 12, 13 skipped), TRGINT1 at slot 3, landing at slot 5, ISR in cog; `SKIP` and `SKIPF`, cog and hub bodies. **not tested:** other patterns or landing slots, `EXECF`/`XBYTE`, an ISR containing calls, an ISR in hub, a landing between skipped slots.
*Controls:* NOP at slot 3: mask `$CBF1`, no ISR.
*Support:* single-run, 24 passes per case; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation mask `$CBF1` (not `$FFF1`); ISR markers 15 · conformance satisfies SD:791
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm S skip; log `debug_261112-134433`.
*Result:* `S skip: control mask, its ISR markers; GETBRK WZ in the ISR lowest, highest` `52_209 0 416 416`; `passes resume, lost, ISR skipped, not separable` `24 0 0 0` x 4 (lines 2033-2044); IRET1 257 (cog), 15,576 (hub): slot 5; `GETBRK D WZ` in the ISR = 416 = `$3406 >> 5`.

### EF-162 · A `REP` block that contains a second `REP` runs the inner one and drops the outer, in hub and in LUT as in cog, also when the inner block ends on the outer's last instruction and when the inner block is one instruction — `CONFIRMED`
*KB:* `language/pasm2/rep.yaml`; `language/pasm2/concepts/rep_instruction.yaml`; `architecture/cog_state.yaml`
*Kind:* characterization (extends EF-121)
*Relation to the documents:* silent (SD:753-775 describe one REP at a time).
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes.
*Coverage:* EF-121's block in cog, hub and LUT; plus (outer `REP #4,#5`, inner `REP #2,#3` ending on the outer's last instruction) and (inner `REP #1,#3`). **not tested:** nesting deeper than two, a count 0, other counts, the inner REP in the outer's first instruction.
*Controls:* outer only `5 5 5 5` and inner only `1 3 3 1` in all three memories.
*Support:* single-run, 24 passes per case; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation both = inner only (9 of 9) · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm F1; log `debug_261112-134433`.
*Result:* both `1 3 3 1` (cog, hub, LUT: lines 2047, 2055, 2063); ends on outer's last `1 3 3 1`; one-instruction inner `1 3 1 1` (2049-2052, 2057-2060, 2065-2068). The hub and LUT verdict lines print "(EF-121 in cog)", a print defect in the rig's shared string, not a cog measurement.

### EF-163 · `REP #0,#5` repeats nothing; `REP #3,#0` repeats until a taken `JMP` leaves it, and a conditional `JMP` that is not taken does not end it; a `JMP` to the next instruction inside a `REP` ends the `REP`; in cog, hub and LUT as listed — `CONFIRMED`
*KB:* `language/pasm2/rep.yaml`; `language/pasm2/concepts/rep_instruction.yaml`; `language/pasm2/idioms/loop-control.yaml`; `architecture/cog_state.yaml`
*Kind:* conformance
*Relation to the documents:* agrees with SD:759 (D = 0 repeats nothing; S = 0 repeats indefinitely) and SD:775 ("Any branch within the repeating instruction block will cancel REP activity").
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes.
*Coverage:* `REP #0,#5` in cog and hub; `REP #3,#0` over (ADD, CMP, `IF_Z JMP`) left on the 7th pass in cog, hub, LUT; `JMP` to the next instruction inside `REP #3,#5` in cog, hub, LUT. **not tested:** `REP #0,#0`, a register count, a `CALL`/`RET` or a skip inside, an interrupt inside (EF-157).
*Controls:* none beyond the program's own gates (the nested-REP controls must pass).
*Support:* single-run, 24 passes per case; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation `REP #0,#5` `1 1`; `REP #3,#0` `7 1 0`; JMP in REP `1 1 1` · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm F2; log `debug_261112-134433`.
*Result:* lines 2094-2109 and raw 1369-1383, 1399-1413, 1444-1458 (JMP inside REP f1 1, f2 1, f3 1).

### EF-164 · A `SKIP` pattern started before a `REP #2,#4` is consumed one bit per instruction encountered, in cog and in hub, and a `SKIP #1` inside the block applies on every pass — `CONFIRMED`
*KB:* `language/pasm2/concepts/instruction_skipping.yaml`; `language/pasm2/rep.yaml`; `language/pasm2/skip.yaml`
*Kind:* characterization
*Relation to the documents:* agrees with SD:883 ("SKIP is fully compatible with REP, since SKIP only cancels instructions").
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes.
*Coverage:* `SKIP $148` before `REP #2,#4` over three ADDs (A, B in the block, C after) in cog and hub; `SKIP #1` inside `REP #3,#4` in cog and hub. **not tested:** other patterns, other REP shapes, LUT. (`SKIPF` before the same `REP` read a count that matches none of the models and is recorded as an unexplained observation in the campaign RESULTS.md, not here.)
*Controls:* the nested-REP and SKIP controls gate.
*Support:* single-run, 24 passes per case; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation SKIP counts `3 2 1`, SKIP inside `0 4 1` · conformance satisfies SD:883
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm F3; log `debug_261112-134433`.
*Result:* A, B, C: cog SKIP `3 2 1` (line 2110), hub SKIP `3 2 1` (2112), cog SKIP inside REP `0 4 1` (2116), hub `0 4 1` (2118); raw SKIP `$148` across `REP #2,#4` cog 1489-1493, hub 1504-1508; SKIP `#1` inside 1534-1548.

### EF-165 · Under `SKIP`, `SKIPF` and `EXECF` with pattern `%1001`, a not-skipped `CALL`, `CALLPA` or `CALLPB` suspends the pattern for its subroutine and `CALLA`, `CALLB` and `CALLD PA` do not — `CONFIRMED`
*KB:* `language/pasm2/concepts/instruction_skipping.yaml`; `language/pasm2/concepts/skipf_branching.yaml`; `language/pasm2/skip.yaml`; `language/pasm2/skipf.yaml`; `language/pasm2/execf.yaml`; `language/pasm2/getbrk.yaml`; `language/pasm2/call.yaml`; `language/pasm2/calla.yaml`; `language/pasm2/callb.yaml`; `language/pasm2/callpa.yaml`; `language/pasm2/callpb.yaml`; `language/pasm2/calld.yaml`
*Kind:* conformance (CALL, CALLPA, CALLPB) · characterization (CALLA, CALLB, CALLD PA)
*Relation to the documents:* agrees with SD:791, which names only CALL, CALLPA, CALLPB; extends EF-109 (CALLA, CALLB, CALLD PA under SKIP, pattern `%101`) to SKIPF and EXECF, to pattern `%1001`, and to `CALLPA`/`CALLPB`.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes.
*Coverage:* cog execution; absolute forms (`CALL #\`, `CALLA #\`, `CALLB #\`, `CALLD PA,#\`), `CALLPA`/`CALLPB` with a register target; one call per pattern; each form under the three initiators (15 cells). **not tested:** hub or LUT execution, relative call forms, a second call in the subroutine, other patterns, other CALLD registers.
*Controls:* inline (no call) sub 16, main 15, and CALL sub 48, main 13, marker 0, for each initiator.
*Support:* single-run, 24 passes per case; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation `48 13` for CALL, CALLPA, CALLPB; `16 15` for CALLA, CALLB, CALLD · conformance satisfies SD:791
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm F4; log `debug_261112-134433`.
*Result:* lines 2120-2155; depth D[31:28] 0 in all; D `$0800_000C` (SKIP), `$0000_000C` (SKIPF, EXECF); D[27] = SKIP mode (SD:2563).

### EF-166 · `SKIPF` costs 26, 14, 20, 12 and 14 clocks in cog under five 12-slot patterns and `SKIP` 26 in cog and hub; `SKIPF` in hub follows its pattern exactly like hub `SKIP`, at 26 clocks for every pattern — `CONFIRMED`
*KB:* `language/pasm2/skipf.yaml`; `language/pasm2/skip.yaml`; `language/pasm2/execf.yaml`; `language/pasm2/concepts/skipf_branching.yaml`; `language/pasm2/concepts/instruction_skipping.yaml`
*Kind:* conformance
*Relation to the documents:* agrees with SD:856 ("If SKIPF is used in hub exec, it will revert to SKIP behavior") and SD:876-881 (the first-instruction skip and the 8th skip in a row are cancelled, 2 clocks each) and with EF-122; the instruction table gives `ILLEGAL` for SKIPF in hub execution (CSV:350), yet it ran and followed the pattern.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes.
*Coverage:* 12 `BITH` after the site; patterns 0, `%1011_1110`, `%0101_0101` (first skipped), `%11_1111_1100` (8 in a row), `%1010_1010_1010`; `SKIP` and `SKIPF`, cog and hub; hub placement in 8 phases. **not tested:** `EXECF` timing, LUT execution, other lengths, more than 12 slots.
*Controls:* cog `SKIP` leaves the mask `!pattern & $FFF` and costs 26 for every pattern; hub `SKIP` stable; the site read-back shows each case's own instruction.
*Support:* single-run, 24 passes per case; re-derived by a second reader 2026-11-12 (the five costs re-derived independently from SD:856, :876-881)
*Verdicts:* execution completed · observation cog SKIPF equals the five costs derived from the Silicon Doc; hub SKIPF = hub SKIP · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm F5; log `debug_261112-134433`.
*Result:* masks `4,095 / 3,905 / 4,010 / 3,075 / 1,365` for cog SKIP, cog SKIPF, hub SKIP, hub SKIPF alike; cog SKIP 26 for all; cog SKIPF `26 14 20 12 14`; hub SKIP and SKIPF `26 26` (lowest, highest) for every pattern (lines 2069-2093).

### EF-167 · `TRGINT1` under `STALLI` costs 2 clocks and is held in hub execution as in cog: no ISR inside the interval, one after `ALLOWI` — `CONFIRMED`
*KB:* `language/pasm2/trgint1.yaml`; `language/pasm2/stalli.yaml`; `language/pasm2/allowi.yaml`
*Kind:* conformance (extends EF-112 to hub)
*Relation to the documents:* agrees with EF-112 and SD:2272; CSV:328 gives 2 for every mode.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,526 bytes, SHA-256 `23e3183c4f586dd83153537630f75ebbedf173e67f495f51167a216aba44abfb`; log `debug_261112-134433`; 3 fresh cogs x 8 passes.
*Coverage:* one `TRGINT1` under `STALLI`, main in cog and in hub, `ALLOWI` then four NOPs; the evidence is the first possible boundary and the next two instructions (EF-112 observed a 16-NOP window). **not tested:** INT2/INT3, more than one trigger, a longer hold window in hub.
*Controls:* `STALLI` and `ALLOWI` each run once in the set-up so the costs match.
*Support:* single-run, 24 passes per placement; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation 0 ISRs inside the interval, 1 after `ALLOWI`; cost 2 · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm I rulers; log `debug_261112-134433`.
*Result:* dt 4 (cost 2); ISRs inside 0, after `ALLOWI` 1 (lines 64-87; summary 1904-1907, 1910, 1912).

### EF-168 · `XORO32` performs two xoroshiro32++ [13,5,10,9] steps on 16-bit words (state {s1,s0} = D[31:16],D[15:0]; result {second step, first step}); the "xoroshiro32+ [14,2,7]" form reproduces none of 128 values — `CONFIRMED`
*KB:* `language/pasm2/xoro32.yaml`; `language/spin2/operators/op_rand.yaml`; `language/spin2/concepts/random_generation.yaml`
*Kind:* characterization · conformance (a documented algorithm name)
*Relation to the documents:* documents-conflict: the instruction CSV (`P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:413`), the PASM2 manual (`pasm2-manual-text.txt:681`, :4875) and the datasheet (`p2-datasheet-text.txt:1557`) name "xoroshiro32+"; the Silicon Doc says only "XORO32 improved" (`silicon-doc-text.txt:69`). The measured values contradict the "+" [14,2,7] form (0 of 128) and fit the "++" form; none of the documents gives constants. Settles register finding F-651 for xoroshiro32++.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`, 2026-11-12.
*Coverage:* PASM `XORO32 x` then `MOV r,x`, 8 seeds x 8 steps = 64 executions, result and new state each (128 values): seeds `$0000_0001`, `$DEAD_BEEF`, `$0001_0000` (EF-101's), `$8000_0000`, `$1234_5678`, `$0000_FFFF`, `$FFFF_FFFF`, `$5555_AAAA`. **not tested:** seed 0 here (EF-101 covers it), any other seed, XORO32 as the target of a non-`MOV` next instruction, a non-DEBUG build.
*Controls:* the program's model reproduces EF-101's 48 logged values (48/48) before any run and the hardware reproduces the same 48; eight candidate models (constants ++ or +, result halves straight or swapped, state halves straight or swapped) compared on all 128 values.
*Support:* single-run (each seed run twice in fresh cogs, identical; the three EF-101 seeds also equal EF-101's separate earlier run); re-derived by a second reader 2026-11-12 (128 of 128; the five out-of-sample seeds 80 of 80)
*Verdicts:* execution completed · observation variant 0 (++, result {second, first}, state {s1,s0}) 128 of 128; every "+" variant 0 of 128; the result-halves-swapped variant 64 of 128 (the states only) · conformance violates the CSV/PASM2 manual/datasheet name "xoroshiro32+"; consistent with the Silicon Doc "XORO32 improved"
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm X `x_xoro`; step: r = rotl16(s0+s1, 9) + s0, s1 ^= s0, s0' = rotl16(s0,13) ^ s1 ^ (s1 << 5), s1' = rotl16(s1,10); XORO32 = two steps, result = (second r << 16) | first r, state = (s1 << 16) | s0; log `debug_261112-134447`.
*Result:* seed `$0000_0001` (`$6269_0201 $8490_8405 $12A2_AE16 $DFDA_9401 ...`), seed `$8000_0000` (`$8104_0100 $0208_D200 $DD25_E3A8 $23A0_F061 ...`), seed `$0000_FFFF` (`$BFDF_FFFE $7C00_1C03 ...`); `X model variant ... 0 128 128`, `... 1 0 128`, `... 2 64 128`, `... 4 8 128`; `X variant 0, out-of-sample seeds 3..7: matched, of 80  80 80`; `X EF-101 control ... 48 $0000_0030` (log lines 29-47).

### EF-169 · Spin2 `??` on a long local returns XORO32's 32-bit result and leaves its new state; on a DAT byte and a DAT word it uses the zero-extended variable and the variable keeps the new state's low byte or low word — `CONFIRMED`
*KB:* `language/spin2/operators/op_rand.yaml`; `language/spin2/concepts/random_generation.yaml`; `language/pasm2/xoro32.yaml`
*Kind:* characterization
*Relation to the documents:* silent: the served `op_rand.yaml` says "Not documented: the width of the ?? result"; the Spin2 v55 source for `??` says only "iterate long var per XORO32". EF-101 ran `??` on a method local and an object VAR for three non-zero seeds.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* `??` on a long local against the PASM pairs of EF-168 (128 of 128: result and state); `??` on a DAT byte with `$01`, `$EF`, `$80`; on a DAT word with `$0001`, `$BEEF`, `$8000`, neighbours fenced. **not tested:** `??` on a signed or other-sized local, in a cog other than cog 0, with the result discarded.
*Controls:* the neighbour bytes and words read back unchanged (`$C1` .. `$C7`, `$C8C9`, `$CACB`, `$CCCD`); the PASM XORO32 of the same zero-extended value is the oracle.
*Support:* single-run (n = 3 per width); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation 128 of 128 on the long; byte results `$6269_0201`, `$2884_DEF0`, `$34B1_0081` with the byte left `$05`, `$93`, `$C0`; word results `$6269_0201`, `$2F79_9E6C`, `$9124_8100` with the word left `$8405`, `$3D93`, `$C000` · conformance not applicable (nothing stated)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm X `x_qq`; log `debug_261112-134447`, lines 48-63.
*Result:* `X ?? on a long local ... matched, of 128 128`; `X ?? on a DAT byte: start, ?? result, PASM XORO32 result ..., byte after` `$0000_0001 $6269_0201 $6269_0201 $0000_0005`; word `$0000_0001 $6269_0201 $6269_0201 $0000_8405`.

### EF-170 · `SEUSSF` and `SEUSSR` are affine permutations of the 32 bits, inverse to each other, each returning `$1234_5678` to itself on the 32nd iteration — `CONFIRMED`
*KB:* `language/pasm2/seussf.yaml`; `language/pasm2/seussr.yaml`
*Kind:* characterization · conformance (CSV:409-410 "returns to original value on 32nd iteration")
*Relation to the documents:* agrees for the period (CSV:409-410 and the two served pages' description); silent for the bit permutation (both pages: "Not documented: the bit permutation, and which bits are inverted on which iteration"). "Inverse" follows the CSV's "Forward pattern" / "Reverse pattern".
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* 0, each single bit (32), `$FFFF_FFFF` and 16 further inputs per instruction; 50 inputs for the inverse test both ways; the period from `$1234_5678` over 64 applications, per instruction. SEUSSF(x) = P(x) XOR `$354D_AE51`, P moving input bit i to bit p(i): p = 11 5 18 24 27 19 20 30 28 26 21 25 3 8 7 23 13 12 16 2 15 1 9 31 0 29 17 10 14 4 6 22 (i = 0..31). SEUSSR(x) = P'(x) XOR `$EB55_032D`, p' = 24 21 19 12 29 1 30 14 13 22 27 0 17 16 28 20 18 26 2 5 6 10 31 15 3 11 9 4 8 25 7 23. **not tested:** the full 2^32 input space (the affine form rests on 33 measurements and 16 independent predictions per instruction), the iteration count at which other values first repeat, the iterates between. (From the printed maps each is a single 32-cycle, so the period holds for every input by derivation, not measurement.)
*Controls:* the derived map must be 32 distinct single-bit targets and predict the 16 further inputs plus all-ones: 17/17 each; the inverse and period are separate runs.
*Support:* single-run (each step run twice, identical); re-derived by a second reader 2026-11-12 (maps, 17/17, 50/50 and period 32 reproduced)
*Verdicts:* execution completed · observation 17/17 and 17/17; SEUSSR(SEUSSF(x)) = x and SEUSSF(SEUSSR(x)) = x for 50 of 50; first return of `$1234_5678` at iteration 32 for both · conformance satisfies (period)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm X `x_seuss`; log `debug_261112-134447`, lines 64-112.
*Result:* SEUSSF(0) `$354D_AE51`, SEUSSR(0) `$EB55_032D`; `X checks equal to the prediction (of 17) ... 17 1` twice; `... 50 50`; `... 32 32`.

### EF-171 · `RGBSQZ` writes D = {15'b0, D[31:27], D[23:18], D[15:11]} and the result's bit 31 is 0 — `CONFIRMED`
*KB:* `language/pasm2/rgbsqz.yaml`
*Kind:* conformance · characterization (bit 31)
*Relation to the documents:* agrees for D[30:0] (CSV:411 and `rgbsqz.yaml`); silent for D[31] (`rgbsqz.yaml` "Not documented: the value written to D[31], because the listed fields total 31 bits").
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* 32 single-bit inputs and 8 patterns (`$FFFF_FFFF`, `$8000_0000`, `$7FFF_FFFF`, 0, `$A5C3_96FF`, `$5A3C_6900`, `$FFFF_FF00`, `$8000_00FF`). **not tested:** any other input (the 40 cover each input bit alone).
*Controls:* the expected value computed in the program from CSV:411 and compared on all 40; recomputed by hand for the single bits and the 8 patterns.
*Support:* single-run (twice, identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation D[30:0] equal in 40 of 40; result bit 31 = 0 for every input, including the six whose input D[31] is set (bit 31, `$FFFF_FFFF`, `$8000_0000`, `$A5C3_96FF`, `$FFFF_FF00`, `$8000_00FF`) · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm X `x_rgb`; log `debug_261112-134447`, lines 113-119.
*Result:* `X RGBSQZ D[30:0] equal to CSV:411 (of 40) ... 40 0 -1` (40 equal, 0 single-bit inputs set D[31]); e.g. `$A5C3_96FF` -> `$0000_A612`, `$8000_0000` -> `$0000_8000`.

### EF-172 · `ALTI` does not use the template's Dest[18] (I) outside %RRR = %101, in the four configurations tested — `CONFIRMED`
*KB:* `language/pasm2/alti.yaml`
*Kind:* characterization
*Relation to the documents:* silent: `alti.yaml` "Dest[18] ... under %RRR = %101 it is substituted ... Not documented: what Dest[18] does under any other %RRR value."
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* (a) %RRR = 000, %SSS = 100, template I = 1, next instruction a register-S `MOV`; (b) %SSS = 100, I = 0, next instruction an immediate-S `MOV`; (c) %RRR = 100, %SSS = 100, I = 1, register-S `MOV`; (d) %DDD = 100 alone, I = 1, register-S `MOV`. In all four the next instruction kept its own I. **not tested:** I = 0 for (c) and (d), %RRR values 001..011, 110, 111, other %SSS/%DDD values, the Src mask-size fields.
*Controls:* %RRR = %101 (execute the template) with I set executes `MOV xa_r,#5` (r = 5); with I cleared it executes `MOV xa_r,5` (r = the register's value `$F601_64A9`): both held.
*Support:* single-run (twice, identical); re-derived by a second reader 2026-11-12 (hand-traced from `xw_alti`)
*Verdicts:* execution completed · observation NOT SUBSTITUTED in 4 of 4 · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm X `x_alti`, worker `xw_alti`; log `debug_261112-134447`, lines 120-143.
*Result:* case 0 r `$1234_5678` (the register's value, not the address `$BD`); case 1 r `$BD`; case 2 r2 `$1234_5678`; case 3 d `$0000_0ABC`; controls r `$0000_0005`, `$F601_64A9`.

### EF-173 · A second `AUGS` (or `AUGD`) before the first is used replaces it; an `AUGD` then an `AUGS` are independent — `CONFIRMED`
*KB:* `language/pasm2/augs.yaml`; `language/pasm2/augd.yaml`
*Kind:* characterization
*Relation to the documents:* silent: `augs.yaml` and `augd.yaml` "Not documented: what happens when a second AUGS (AUGD) executes before the first ...". Extends EF-033 (an augment survives intervening instructions) and EF-123.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* `AUGS A, AUGS B, MOV r1,#5, MOV r2,#7`; `AUGD A, AUGD B, WRLUT #5,#$10, WRLUT #7,#$11`; `AUGD A, AUGS B, MOV r1,#5, WRLUT #7,#$13`, with A = `$A5A5_A000`, B = `$5A5A_4000`. **not tested:** a second augment after an intervening instruction, AUGS then AUGD, three augments, an augment before a non-immediate target.
*Controls:* with no augment the result is 5; one AUGS gives `$A5A5_A005`; one AUGD gives `$A5A5_A005` (EF-033's behaviour): held.
*Support:* single-run (twice, identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation AUGS pair r1 `$5A5A_4005`, r2 7; AUGD pair LUT[`$10`] `$5A5A_4005`, LUT[`$11`] 7; AUGD + AUGS r1 `$5A5A_4005`, LUT[`$13`] `$A5A5_A007` · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm X `x_aug`, worker `xw_aug`; log `debug_261112-134447`, lines 144-153.
*Result:* L146 `$5A5A_4005 $0000_0007`; L148 `... $5A5A_4005 $0000_0007`; L149 `$5A5A_4005 ... $A5A5_A007`; controls L144-L147 `5`, `$A5A5_A005`, `$A5A5_A005`.

### EF-174 · `RDLUT`/`WRLUT` with PTRA, PTRB, an augmented index or a PTRx value outside 0..511 count lookup-RAM longs (scale 1) and use the low 9 bits of the address — `CONFIRMED`
*KB:* `language/pasm2/rdlut.yaml`; `language/pasm2/wrlut.yaml`; `architecture/lookup_ram.yaml`
*Kind:* characterization · conformance (the SD:3184-3205 table with scale 1); extends EF-118
*Relation to the documents:* agrees with the Silicon Doc PTRx expression table (`silicon-doc-text.txt:3184-3205`) read with scale 1; the scale for RDLUT/WRLUT is not stated (:3173 lists byte, word, long only); `rdlut.yaml` "Not documented: the PTRB, pre-increment and -- forms ...".
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* LUT[i] = `$C0DE_0000` + i, i = 0..511, PTRA 8 and PTRB 20 unless stated. RDLUT: PTRA[2], PTRA++, PTRA--, ++PTRA, --PTRA, PTRA[-3], PTRA++[3], ++PTRA[3], --PTRA[3], PTRA--[3], PTRA[31], PTRA[-32] (at 40), PTRA++[16]; PTRB, [2], ++, --, ++PTRB, --PTRB, [-3], ++[5], --[4]; PTRA[##40], ++PTRA[##100], PTRA++[##300]; PTRA = `$205`, PTRA++ at `$1FF`, PTRA[5] at `$1FE`, PTRA[-5] at 2. WRLUT: PTRA++, [2], --, ++PTRA, --PTRA, [-3]; PTRB, ++, [2], --PTRB, ++PTRB[3]; PTRA[##40]. All 38 cases of these families, and the 5 control cases, read the predicted index and the predicted PTR change (index = PTR + n, update = n LUT longs; PTRx after = before +- n unwrapped, e.g. PTRA++ at `$1FF` read 511 and left PTRA +1; the index taken modulo 512: PTRA[5] at `$1FE` read 3). **not tested:** index and PTR combinations beyond those listed, forms inside REP or SKIP; the scale-4 and "augment ignored" alternatives were read in no case.
*Controls:* fill and dump read back 512 of 512; RDLUT #5 and WRLUT #7; EF-118's three forms reproduced (PTRA[2] 10, PTRA++ 8/+1, WRLUT PTRA++ 8/+1); each case run twice and repeated; a write is found by whole-LUT comparison (exactly one changed long holding the case's mark).
*Support:* single-run (each case twice, identical); re-derived by a second reader 2026-11-12 (family counts 14 / 14 / 4 / 4 / 2)
*Verdicts:* execution completed · observation 38 of 38 AS PREDICTED in the families PTRA (14), PTRB (14), augmented index (4), PTRx bits (4), WRLUT with an index (2); none as the named alternative, none OTHER · conformance satisfies (scale 1 assumed)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm L; log `debug_261112-134447`, lines 157-224.
*Result:* e.g. `L 11 RDLUT PTRA[31] ... index 39 dPTRA 0`; `L 25 RDLUT PTRA++[##300] ... index 8 dPTRA 300`; `L 31 RDLUT PTRA++, PTRA $1FF ... index 511 dPTRA 1`; `L 33 RDLUT PTRA[-5], PTRA 2 ... index 509`.

### EF-175 · `RDLUT`/`WRLUT` with a register S use S[8:0] as the address and ignore the bits above; an augmented immediate (`##`) address uses its low 9 bits — `CONFIRMED`
*KB:* `language/pasm2/rdlut.yaml`; `language/pasm2/wrlut.yaml`; `architecture/lookup_ram.yaml`
*Kind:* characterization
*Relation to the documents:* silent: `rdlut.yaml` "Not documented: which bits of the register form ..." and "RDLUT D,##256 assembles. Not documented: what RDLUT does with an augmented S"; SD:486 gives addresses `$000..$1FF`.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* RDLUT register S = `$205`, `$FFFF_FE05` (both read 5), `$8000_01F3` (499), `$100` (256); WRLUT register `$205`, `$FFFF_FE05` (5), `$1F3` (499); RDLUT `##$105` and `##$2105` (both read 261 = `$105`, not PTRA[5] = 305), WRLUT `##$105` (261), with PTRA 300. **not tested:** other bit patterns above bit 8, augmented values with bit 8 or the PTR-expression pattern set in the upper field.
*Controls:* as EF-174 (512/512, plain forms, EF-118).
*Support:* single-run (twice, identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation 7 of 7 register-S cases and 3 of 3 augmented-immediate cases AS PREDICTED · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm L; log `debug_261112-134447`, lines 183-186, 191-192, 206-209.
*Result:* `L 28 RDLUT register $8000_01F3 (pred $1F3): index 499`; `L 35 RDLUT ##$2105, PTRA 300 ...: index 261`.

### EF-176 · A partner's `WRLUT` arrives in an enabled lookup RAM exactly when it starts 2 or more clocks after `SETLUTS #1` starts, and exactly when it starts fewer than 2 clocks after `SETLUTS #0` starts (+-1 clock) — `CONFIRMED`
*KB:* `language/pasm2/setluts.yaml`; `architecture/lookup_ram.yaml`
*Kind:* boundary-map (extends EF-096)
*Relation to the documents:* silent: `setluts.yaml` "Not documented: the timing of a write against a concurrent enable"; `lookup_ram.yaml` the same.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`; even/odd pair cogs 2 and 3 (`COGEXEC_NEW_PAIR`), even = sender, odd = receiver.
*Coverage:* offsets d = sender GETCT stamp minus receiver GETCT stamp (each taken directly before its instruction) swept -20..+20 in 1-clock steps (k = 0..40), 3 repeats each mode; enable boundary d0 = 2 and disable boundary d1 = 2 in every repeat; highest earlier-side d 1, lowest later-side d 2, adjacent. **not tested:** odd to even, other starting phases of the two cogs relative to the hub window, offsets beyond +-20, hub-exec senders.
*Controls:* a cross-cog counter control (COGATN round trip, 16 rounds, starters alternating): leg 1 = leg 2 = 6 clocks, 2o = 0 in all rounds, no timeout or pending request, so d0 and d1 carry +-1 clock (a counter offset and unequal legs are not separable); wake difference e = d - (k - 20) = 0 in all rounds; k = 0 and k = 40 on opposite sides in every repeat; handshakes ok; 0 LUT longs changed outside the written addresses.
*Support:* repeated (3) inside the run (one deterministic sweep; the sweep over d is the coverage); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation arrives for d >= 2 after SETLUTS #1; arrives for d < 2 after SETLUTS #0 · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm S; log `debug_261112-134447`, lines 699-738.
*Result:* L734 `d0 ... = 2`; L738 `d1 ... = 2`; L717 `0 0 0`; L733, L737 `0 0 0`; arrays L718-L729: non-arrival d = -20..1 and arrival d = 2..20 (enable), the reverse (disable).

### EF-177 · `SETQ2` + `RDLONG` block loads of 1, 2, 3, 255, 256 and 512 longs, at starts 0, 5, `$100`, `$1F0` and `$1FF`, arrive whole in an enabled partner's lookup RAM and change nothing else — `CONFIRMED`
*KB:* `architecture/lookup_ram.yaml`; `language/pasm2/setluts.yaml`
*Kind:* characterization (extends EF-096)
*Relation to the documents:* silent: `lookup_ram.yaml` "Not documented: other block sizes".
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`; cogs 2 and 3.
*Coverage:* (start, longs) = (0,1), (0,2), (5,3), (0,255), (0,256), (0,512), (`$100`,256), (`$1F0`,16), (`$1FF`,1), plus controls (0,128), (`$100`,64). **not tested:** blocks that run past LUT address 511, the receiver enabled mid-block, SETQ2 with RDLONG from other hub alignments.
*Controls:* receiver disabled, 128 longs: 0 arrived (NONE); EF-096's (0,128) and (`$100`,64) arrived whole.
*Support:* single-run; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation ALL ARRIVED in 9 of 9 new blocks (arrived = block size, unchanged = 512 - size, other 0; disabled receiver 0 of 128) · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm S blocks; log `debug_261112-134447`, lines 740-773.
*Result:* `arrived ...` `$0000_0200 $0000_0000 $0000_0000 $0000_0001` for (0,512); `$0000_0001 $0000_01FF` ... for (`$1FF`,1).

### EF-178 · CORDIC results are held one per channel: each of the X and Y channels keeps only the latest result that arrived, and an unread result is overwritten by the next arrival (QMUL, cog execution) — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `language/pasm2/getqx.yaml`; `language/pasm2/getqy.yaml`
*Kind:* characterization · conformance (HM:655 / DS:925 "overwritten by the following result, if any")
*Relation to the documents:* agrees with the Hardware Manual (`p2-hardware-manual-text.txt:655`) and the Datasheet (`p2-datasheet-text.txt:925`) hidden X and Y registers; contradicts the reading in `cordic.yaml` that the X and Y reads "advance independently" if that is read as independent queues (EF-115's four orders do not separate the two models; this run's orders do). Settles register finding F-652 for one held result per channel. EF-053 sweeps the fill only to 7 results; the loss at N = 8 and beyond is new here.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* `QMUL k,$FFFF_FFFF` (X = -k, Y = k - 1), k = 3, 5, 7 ..., back to back. Orders over N = 2 and 3 with no delay: X X Y Y reads X3 X5 Y5 Y5; Y Y X X reads Y3 Y5 X5 X5; X X X Y Y Y (N = 3) reads X3 X5 X7 Y7 Y7 Y7; Y Y Y X X X reads Y3 Y5 Y7 X7 X7 X7; the orders that cannot separate the models (X Y Y X, Y X X Y, X Y X Y, EF-115's four, an empty X) read as both models predict. After `WAITX #400`, N = 2, 3, 4, 6, 8: only the last result is read (X5, X7, X9, X13, X17) then repeated; N = 2 Y Y Y: Y5 x3; N = 4 Y x5: Y9 (value 8) x5; N = 2 X Y X Y: X5 Y5 X5 Y5; hold depth h = 1 only (h = 2..8 each predicted and each not fitting). Fill sweep (REP QMUL/ADD back to back, then REP drain): N = 1..7 read X3.. in order; N = 8..12 lose the first N-7 results (N = 8 first value X5, N = 12 first value X13); the fill-loss clocks were not derived. **not tested:** CORDIC commands other than QMUL queued between QMULs, reads interleaved with new commands, interrupts enabled, other fill spacing, hub operations other than as in EF-182.
*Controls:* GETCT pair = 2 in every run (EF-035); EF-115's X X X X and Y X Y X reproduced; EF-115's three pairs reproduced; EF-117's empty read reproduced (first read waited 50 clocks vs 6 for the delayed N = 1 read, second read 2 clocks, QMT set); X X X X reads 2..4 took 6 clocks each (the arrival-spacing premise); N = 1..7 of the fill clean (EF-053).
*Support:* single-run (each sequence twice in fresh cogs, identical); re-derived by a second reader 2026-11-12 (the four separating orders re-derived from the values)
*Verdicts:* execution completed · observation of cases 6-13, only the four orders 7, 8, 12 and 13 separate the models: all four read ONE HELD (0 independent, 0 neither); the other four read as both models predict; delayed cases 15-22 all ONE HELD · conformance satisfies HM:655 / DS:925
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm C `c_seqs`, `c_fills`; log `debug_261112-134447`, lines 226-385.
*Result:* case 7 values `$FFFF_FFFD $FFFF_FFFB $0000_0004 $0000_0004`; case 12 `$FFFF_FFFD $FFFF_FFFB $FFFF_FFF9 $0000_0006 $0000_0006 $0000_0006`; case 19 `$FFFF_FFEF` x9; `C delayed cases 15..22: ... that fit every case (bit h-1 set) 1 $0000_0001`.

### EF-179 · An empty `GETQY` after a `QMUL` result was read, an empty `GETQX` after `QDIV` and an empty `GETQX` after `QSQRT` each return the last value read, in 2 clocks, with QMT set — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `language/pasm2/getqx.yaml`; `language/pasm2/getqy.yaml`
*Kind:* characterization (extends EF-117)
*Relation to the documents:* agrees on 2 clocks and QMT (SD:3413); the value is silent: `getqx.yaml` "Not documented: the value of an empty read before any result, or after a different CORDIC command"; `cordic.yaml` `empty_read` adds "or by GETQY".
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* `GETQY` after `QMUL 3` (X then Y read, then a second GETQY): Y3 = 2 again; `GETQX` after `QDIV 1000,3` (X 333, Y 1 read): `$14D` again; `GETQX` after `QSQRT 144` (root 12 read): `$C` again. **not tested:** GETQY after QDIV or QVECTOR, GETQX after QVECTOR/QROTATE/QLOG/QEXP, an empty read before any result since power-up.
*Controls:* GETCT pair 2; each case required 2 clocks and QMT set (L270-L271, L604-L605, L610-L611); EF-117's GETQX reproduced.
*Support:* single-run (twice for the sequence case; once each for the QDIV and QSQRT sub-cases); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation stale value, 2 clocks, QMT 1 in all three · conformance satisfies SD:3413 (clocks and flag)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm C `c_seqs` case 6 and `c_emps`; log `debug_261112-134447`, lines 262-267, 604-606, 610-612.
*Result:* case 6 `$FFFF_FFFD $0000_0002 $0000_0002`, clocks `50 2 2`; QDIV sub-case read `$0000_014D`, clocks 2, QMT 1; QSQRT sub-case read `$0000_000C`, 2, 1.

### EF-180 · After `QMUL`, `QSQRT 144` and a `GETQX` that read the root, `GETQY` returns 0 in 2 clocks with QMT clear (not an empty read, not the earlier QMUL's Y) — `CONFIRMED`
*KB:* `language/pasm2/qsqrt.yaml`; `language/pasm2/getqy.yaml`; `architecture/cordic.yaml`
*Kind:* characterization
*Relation to the documents:* silent: `cordic.yaml` `square_root.result` names only the X root (SD:3353 says only "Compute square root of {S:D}" and names neither register).
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* one operand, `QSQRT D=144, S=0` after a `QMUL 3,$FFFF_FFFF` whose X and Y had been read (Y = 2). 144 is a perfect square, so the 0 cannot be told apart from a remainder or from a constant 0. **not tested:** any other radicand, S non-zero, GETQY before GETQX.
*Controls:* GETQX read the root 12 first; the earlier QMUL's Y (2) differs from the value read, so it is not a stale value.
*Support:* single-run (n = 1); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation value `$0000_0000`, 2 clocks, QMT 0 · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm C `c_emp1` sub-case 4; log `debug_261112-134447`, lines 607-609.
*Result:* `C empty sub-case ...` `$FFFF_FFFF $0000_000C $0000_0002 $0000_0000`; `clocks, QMT after the read` `2 0`.

### EF-181 · The CORDIC's last X and Y results survive a `COGSTOP` and `COGINIT` of the same cog: the first `GETQX` and `GETQY` in the restarted cog are empty reads returning the previous program's last X and Y — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `language/pasm2/getqx.yaml`; `language/pasm2/getqy.yaml`
*Kind:* characterization
*Relation to the documents:* silent: `getqx.yaml` "Not documented: the value of an empty read before any result".
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`; the marker ran in cog 1.
*Coverage:* marker `QMUL 11,$FFFF_FFFF` (X `$FFFF_FFF5` = -11, Y 10) read in cog 1, the cog stopped, the same cog restarted with `COGINIT`; QMT clear at start; first `GETQX` and `GETQY`. **not tested:** a different cog id for the restart, a power-up or reset baseline, a restart after other CORDIC commands, a different marker.
*Controls:* each read took 2 clocks and set QMT (empty reads); QMT 0 at the start of the restarted program.
*Support:* single-run (n = 1, one marker); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation X `$FFFF_FFF5` in 2 clocks, Y 10 in 2 clocks · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm C `c_emps`; log `debug_261112-134447`, lines 600-603.
*Result:* `C empty: marker run in cog ...` `$0000_0001 $FFFF_FFFF $FFFF_FFF5 $0000_000A`; `first reads after COGINIT ...` `$FFFF_FFFF $0000_0000 $FFFF_FFF5 $0000_0002`, `$0000_0001 $0000_000A $0000_0002 $0000_0001`.

### EF-182 · In a CORDIC drain or fill, the results lost with a hub operation in the loop match those lost with a `WAITX` of the same mean period (7 of 9 operations); in the wait position none of six hub operations lost a result — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `application-notes/p2an002-cordic-for-real-work.yaml`
*Kind:* characterization (extends EF-053, which "measures where results are lost, not why")
*Relation to the documents:* agrees with HM:655 / DS:925 (a result not retrieved on time is overwritten); silent on hub operations.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* WAIT (4 QMULs, op, then 4 reads): NOP, RDLONG, WRLONG, RDBYTE, WRBYTE, COGID, SETQ+RDLONG x4 all clean (op intervals 4, 14, 8, 14, 8, 6, 17 clocks); `WAITX #8` (12) clean; `WAITX #40` (44) lost (all four reads the last result); nothing between 17 and 44 clocks was run in the wait position, so "undisturbed" there says only that an operation of up to 17 clocks lost no result, as a WAITX of 17 would not either. DRAIN (6 results, GETQX/GETQ/op each): NOP period 8 clean; RDLONG 16, WRLONG 15, RDBYTE 16, WRBYTE 15, COGID 14 all lost, as every WAITX rung (periods 10..30) lost. FILL (4 results, QMUL/ADD/GETCT/op each): NOP 16 clean; RDLONG 24 and RDBYTE 24 lost; WRLONG 16 and WRBYTE 16 clean; rungs of period 16 clean, 24 and 32 lost. Seven of nine DRAIN/FILL operations read AS THE WAITX OF EQUAL PERIOD (equality of the mean period only: the RDLONG DRAIN's largest interval is 18 against the rung's 16); WRLONG and WRBYTE in DRAIN (period 15) have no rung of that period: not separable, no reading. **not tested:** other hub ops, other fill or drain counts, longer or other op mixes, hub-exec code.
*Controls:* NOP clean at each position; `WAITX #8` clean and `WAITX #40` lost in WAIT.
*Support:* single-run (each case twice in fresh cogs, identical); re-derived by a second reader 2026-11-12 (the drain and fill part reproduced)
*Verdicts:* execution completed · observation WAIT 6 of 6 UNDISTURBED (no loss to explain); DRAIN/FILL 7 AS WAITX, 2 NOT SEPARABLE, 0 DIFFERS · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm C `c_hubs`; log `debug_261112-134447`, lines 386-516.
*Result:* e.g. L410-411 `WAITX #40` `$0000_0000 ... $FFFF_FFF7` x4, period 44; L416-418 DRAIN RDLONG clean 0, `$FFFF_FFFD $FFFF_FFF9 $FFFF_FFF5 $FFFF_FFF3 $FFFF_FFF3 $FFFF_FFF3`, period 16; L467-469 FILL WRLONG clean -1, period 16.

### EF-183 · `QDIV` with a numerator high long at or above the divisor follows none of WRAP, SATURATE or the EF-116 pattern across 13 cases; in all 24 divides measured, Q*S + R = the numerator's low long (mod 2^32) — `CONFIRMED`
*KB:* `language/pasm2/qdiv.yaml`; `architecture/cordic.yaml`
*Kind:* characterization (extends EF-116 and EF-089)
*Relation to the documents:* silent for over-range quotients (`qdiv.yaml` "Not documented: the result for any other dividend whose quotient exceeds 32 bits"). Agrees with EF-116 (its two cases reproduced) and EF-089 (divide by zero reproduced).
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* `SETQ hi` + `QDIV lo,S`: {2,7}/2 -> Q `$FFFF_FFFF` R 9; {2,0}/2 -> `$FFFF_FFFF`, 2; {4,0}/2 -> `$FFFF_FFFD`, 6; {1,0}/1 -> `$FFFF_FFFF`, 1; {7,5}/1 -> `$FFFF_FFF9`, `$C`; {`$8000_0000`,0}/`$8000_0000` -> `$FFFF_FFFF`, `$8000_0000`; {`$FFFF_FFFF`,`$FFFF_FFFF`}/1 -> 0, `$FFFF_FFFF`; {`$FFFF_FFFF`,`$FFFF_FFFF`}/`$FFFF_FFFF` -> 0, `$FFFF_FFFF`; {100,0}/3 -> `$FFFF_FF9E`, `$126`; {`$1234_5678`,`$9ABC_DEF0`}/`$1000` -> `$EDCB_B864`, `$DF36_9EF0`; {3,7}/3 -> `$FFFF_FFFF`, `$A`; {6,1}/5 -> `$FFFF_FFFE`, `$B`; {9,9}/8 -> `$FFFF_FFFE`, `$19`. Classes: 5 give Q = `$FFFF_FFFF` (the SATURATE shape, but R = low long + S in all five, not the true remainder), 2 give `$FFFF_FFFE` with R = low long + 2S (the EF-116 shape), 6 are neither, none is the low long of the true quotient (the true low long is `$FFFF_FFFF` only in {-1,-1}/1, which did not read it). Post-hoc, not tested: Q = (S - 1 - hi) mod 2^32 fits 10 of the 13 new cases and both EF-116 controls, and fails 3. **not tested:** signed forms, other numerators, interrupts.
*Controls:* the 64/32 long division was checked against EF-116's stated true quotients and 1000/3 before use; EF-116's {3,7}/2 and {5,11}/4 and EF-089's {`$1234_5678`,7}/0 reproduced; 1000/3 and {1,0}/4 exact.
*Support:* single-run (twice, identical); re-derived by a second reader 2026-11-12 (true quotients recomputed for all 24 divides)
*Verdicts:* execution completed · observation NO ONE RULE (WRAP 0, SATURATE-shape 5, EF-116 pattern 2, OTHER 6) · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm C `c_divs`; log `debug_261112-134447`, lines 517-593.
*Result:* L591 `$0000_0000 $0000_0005 $0000_0002 $0000_0006` (WRAP, SATURATE, EF-116 PATTERN, OTHER), L592 `... $0000_0000`.

### EF-184 · `QDIV` {1,7}/2 and {`$FFFF_FFFE`,`$FFFF_FFFF`}/`$FFFF_FFFF` and `QFRAC` {0,1000}/3 are exact; `QFRAC` over 32 bits returns the same Q and R as `QDIV` in three cases — `CONFIRMED`
*KB:* `language/pasm2/qdiv.yaml`; `language/pasm2/qfrac.yaml`; `architecture/cordic.yaml`
*Kind:* conformance · characterization
*Relation to the documents:* agrees with SD:3331-3341 ("Divide {Q:D} by S", QFRAC "{D:Q}"); extends EF-116.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* QDIV {1,7}/2 = `$8000_0003` r 1; QDIV {`$FFFF_FFFE`,`$FFFF_FFFF`}/`$FFFF_FFFF` = `$FFFF_FFFF` r `$FFFF_FFFE`; QFRAC {0,1000}/3 (D = 0, Q = 1000) = 333 r 1; QFRAC {3,7}/2, {5,11}/4, {1,0}/1 equal QDIV of the same numerator and divisor ({3,7}/2 and {5,11}/4: Q `$FFFF_FFFE`, R `$B`, `$13`; {1,0}/1: `$FFFF_FFFF`, 1). **not tested:** QFRAC with D >= S across other operands, signed forms.
*Controls:* the measured controls of EF-183.
*Support:* single-run; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation exact x3, QFRAC over-range SAME x3 · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm C `c_divs`; log `debug_261112-134447`, lines 524-529, 578-589, 594-599.
*Result:* L525 `$8000_0003 r 1`; L528 `$FFFF_FFFF r $FFFF_FFFE`; L588 `$0000_014D r 1`.

### EF-185 · `QVECTOR`'s angle uses `QROTATE`'s unit (`$0000_0000..$FFFF_FFFF` = 0..360 degrees, counter-clockwise from +X) — `CONFIRMED`
*KB:* `language/pasm2/qvector.yaml`; `architecture/cordic.yaml`
*Kind:* characterization
*Relation to the documents:* silent for QVECTOR: `qvector.yaml` "the angle unit of the QVECTOR result is not stated (the Silicon Doc gives an angle unit only for the QROTATE input)"; the QROTATE unit is SD:3362.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* QVECTOR (1000,0), (0,1000), (-1000,0), (0,-1000), (1000,1000), (-1000,-1000): angles `$0000_0000`, `$4000_0000`, `$8000_0000`, `$C000_0000`, `$2000_0000`, `$A000_0000` (exact), lengths 1000, 1000, 1000, 1000, 1414 (`$586`), 1414; round trip QVECTOR (300,400) -> length 500, angle `$25C8_0A3B` -> QROTATE -> (300, 400) exactly. **not tested:** accuracy (no source states it; only the unit is read), other points, large magnitudes.
*Controls:* QROTATE (1000,0) by `$4000_0000` -> (0, 1000) and by `$2000_0000` -> (707, 707), each coordinate within 16 of expected: held; Y positive (counter-clockwise).
*Support:* single-run (twice, identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation 6 of 6 within 2^16 of QROTATE's unit, counter-clockwise · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm C `c_vecs`; log `debug_261112-134447`, lines 613-635.
*Result:* L616 `$0000_03E8 $4000_0000`; L622 `$0000_0586 $2000_0000`; L630 `$0000_01F4 $25C8_0A3B $0000_012C $0000_0190`.

### EF-186 · For cog-executed `RDLONG` and `WRLONG` at long offsets 1, 2 and 3 and `RDWORD` and `WRWORD` at word offset 3, the access that crosses a long boundary costs one more clock than the aligned access, in all eight hub phases — `CONFIRMED`
*KB:* `architecture/p2-architecture-mental-model.yaml`
*Kind:* conformance
*Relation to the documents:* agrees: CSV:14 and CSV:20 "+1 if crosses hub long" (`p2-architecture-mental-model.yaml` repeats it).
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; log `debug_261112-134447`.
*Coverage:* WRLONG and RDLONG at offsets 0..3, WRWORD and RDWORD at 2 and 3, each over 8 hub phases (RDLONG sync, `WAITX k`, GETCT, op, GETCT). **not tested:** RDBYTE/WRBYTE (cannot cross), FIFO-based accesses, hub-exec fetches, forms other than the cog-executed ones listed.
*Controls:* aligned offset 0 (long) and offset 2 (word) are the references.
*Support:* single-run; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation +1 in all 8 phases for all 8 crossing forms · conformance satisfies
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm A timing; log `debug_261112-134447`, lines 775-802.
*Result:* WRLONG aligned `9 8 7 6 5 4 3 10`, offset 1 `10 9 8 7 6 5 4 11` (the aligned costs 3..10 and the crossing costs 4..11); RDLONG aligned 9..16 and crossing 10..17 in the same phase order (lines 775-802).

### EF-187 · In two builds (debugger in cog 2, then in cog 1), a measuring cog with the debugger enabled whose only debug interrupt was the INIT one at `COGINIT`, and that executed no `BRK` during a measurement, read the same Goertzel values as a cog without the debugger: 518 of 518 compared values per build — `CONFIRMED`
*KB:* `architecture/debug_interrupt.yaml`; `architecture/streamer/overview.yaml`; `language/spin2/debug-commands/debug-strategy-guide.yaml`
*Kind:* characterization · regression (EF-057's 1,000,000-7,000,000 is not reproduced, and its cause is not established)
*Relation to the documents:* agrees: the Silicon Doc has a debug-enabled cog take a debug interrupt at each COGINIT and leave only by BRK/COGBRK (`silicon-doc-text.txt:2397`, :2498-2517), and nothing in the served YAML says that interrupt alters a read; `debug_interrupt.yaml` and `overview.yaml` state the EF-057 effect without a mechanism ("Not documented: the mechanism"). Silent on whether the INIT interrupt itself perturbs a streamer. EF-057's launched cog ran under the default mask with a probe that "crashed into the single-step debugger's memory dump", an unrecorded program; this run neither reproduces nor explains its 1,000,000-7,000,000 (absolute reads in these logs reach -526,110 and -1,415,139 with no debugger involvement: history carried across bursts and cogs).
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; debug serial 2,000,000 baud; pin P3 only (driven by the measuring cog, nothing attached); build a `test-evidence-trust-pd-goertzel-a.bin` 20,121 bytes, SHA-256 `9eaac145fd5a519e6247c862111a559474e54b8207a5dc49f0ffe735c0b2ebc2` (log `debug_261112-134311`, `DEBUG_COGS` 5, debug cog 2); build b `test-evidence-trust-pd-goertzel-b.bin` 20,121 bytes, SHA-256 `bdaacbf65b06f7abc920fcc617c293dc58b5b3d4217f667e027e2a5de92a7769` (log `debug_261112-134323`, `DEBUG_COGS` 3, debug cog 1); RAM download, 2026-11-12. The two sources differ only on line 178.
*Coverage:* per build 3 plain trials per cog and 2 BRK trials per cog (NOP runs compared); SINC1 and SINC2 Goertzel reads, 7 non-Goertzel classes, CAL, S = `$8000`, C = -19 / -37; N = 8, 64, 65, 256. The debug cog took one INIT debug interrupt at COGINIT (COGINIT to the first GETCT 42,333 / 42,326 clocks against 707 / 706 without), finished before the first GETCT; no message from cog 0 was in flight during any read. **not tested:** a debug interrupt inside the measurement other than the BRK control of EF-188, message traffic during a read, `DEBUG()`/`BRK` statements executed in the measuring cog outside the control, COGBRK, `DEBUG_COGS` bits for cogs other than 0, 1, 2, cogs 3-7 as the measuring cog, other serial rates, XCONT loops, other Goertzel configurations.
*Controls:* the BRK control (EF-188): the debug cog's read moved past the burst, XM 1; the non-debug cog's BRK a 2-clock no-op; SINC1 run B, the `$4000` class and the SINC1 sequences reproduce EF-069/EF-070 (`1 1 1`); the non-debug cog's own three trials repeat in every compared cell; CAL +-64 C; BASE 2; LUT 512 of 512; P3 level and XFI at every check.
*Support:* single-run per build (builds a and b, crossover); 3 repeats of each plain trial per cog inside a build; re-derived by a second reader 2026-11-12 (518 values per build recompared outside the rig)
*Verdicts:* execution completed · observation NOT PERTURBED (count 0, A:172, B:172) · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pd-goertzel-a.spin2` and `test-evidence-trust-pd-goertzel-b.spin2`; logs `debug_261112-134311` (A) and `debug_261112-134323` (B); `CogN INIT` x5 and `CogN  BRK` x2 for the debug cog per build (A:30,31,42,43,66,101,136; B:25,26,37,38,49,84,119).
*Result:* `VERDICT EF-057 the debugger in the measuring cog, no BRK: NOT PERTURBED: every compared value of the debug cog equals the other cog's; debug cog 2` (A:172) and `... debug cog 1` (B:172). Equal in the debug and the other cog: class lines e.g. `cls imm-pins -3_135 -6_105 ... 0 1`, sequence `SINC2 N64 -6_498 -12_654 -6_498 -12_654 -44_802 -87_246 ...`, run2 `-106_533 -207_459 -726_693 -1_415_139 ...`; per-trial deltas RA-P -4,845 / -9,435 (SINC1), -620,160 / -1,207,680 (SINC2).

### EF-188 · A `BRK` executed inside a Goertzel read window in a debug-enabled cog delays the read past the end of the burst (RUL 13,331 and 13,323 clocks at 2,000,000 baud) without changing the accumulator; the same `BRK` in a cog without the debugger is a 2-clock no-op — `CONFIRMED`
*KB:* `language/pasm2/brk.yaml`; `architecture/debug_interrupt.yaml`
*Kind:* characterization · conformance
*Relation to the documents:* agrees: `brk.yaml` requires debug interrupts enabled; SD:2491 says BRK in a normal program needs the interrupt enabled from a prior debug ISR (the non-debug no-op and the interrupt in the debug cog both fit); `debug_interrupt.yaml` "Not documented: a clock count for the debug interrupt branch": this adds a whole-ISR measurement, message transmission included. Silent on a streamer's state across the ISR.
*Applicability:* as EF-187 (builds a and b; the ISR contains the message's serial transmission at 2,000,000 baud).
*Coverage:* the BRK word of a PASM `debug("BRK")` copied into a 4-clock GETCT-bracketed site, a SINC1 256-clock burst, a read 30 clocks into the burst; 2 trials per cog per build. The delay is the ISR with its message at this baud rate, not a constant (about 11 bytes for the BRK message and 39 for INIT at roughly 1,000 clocks a byte is arithmetic, not measured). **not tested:** other baud rates, BRK codes other than the one `debug("BRK")` emits, a BRK before the burst begins, hub execution, whether the ISR's length depends on the message, other burst lengths.
*Controls:* the same site holding a NOP in the same trial (NOP twin; RUL 4, XM 0, R1-P -665); RA-P -4,845 from the unread run A in the same trial.
*Support:* single-run per build; 2 BRK trials per cog; crossover; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation debug cog: RUL 13,331 (cog 2, A:36, 48) and 13,323 (cog 1, B:31, 43), XM 1, R1-P = RA-P = -4,845 (Y -9,435), R2 = R1; non-debug cog: RUL 4, XM 0, R1-P = -665 as its NOP twin (A:29, 41; B:36, 48) · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pd-goertzel-a.spin2` and `-b.spin2`; `CONTROL BRK` lines A:163-170 and B:163-170 (readings 1 / 2 / 1 / 2 in A and 2 / 1 / 2 / 1 in B); logs `debug_261112-134311` and `debug_261112-134323`.
*Result:* `CONTROL BRK t, ... 1 1 2` (A:165), `NOP run RUL, BRK run RUL, BRK run XM` `4 13_331 1` (A:166); `... 0 1 2` (B:163), `4 13_323 1` (B:164); non-debug `0 0 1` (A:163), `4 4 0` (A:164).

### EF-189 · A fresh cog's first `GETXACC` returns the last value the previous run in that cog read, in a debug-enabled cog as well as in one without: 8 of 8 same-cog pairs per build, both channels — `CONFIRMED`
*KB:* `language/pasm2/getxacc.yaml`; `architecture/streamer/dds-goertzel.yaml`
*Kind:* characterization
*Relation to the documents:* silent (searched `getxacc.yaml`, `dds-goertzel.yaml`, and the Silicon Doc GETXACC passages SD:1285, SD:1604, SD:1608: nothing on state across COGSTOP/COGINIT); extends EF-056 (a fresh cog's first read equalled the previous cog's last read, five times).
*Applicability:* as EF-187 (builds a and b).
*Coverage:* per build, 4 pairs per cog (t2..t9 against t0..t7), both channels, last reads from runs ending in a SINC1 or a SINC2 256-clock burst, one fresh COGINIT each. **not tested:** a different cog between runs (the pair is same-cog only), a power-cycle or chip reset between, a long idle between runs, cogs 3-7, a run whose last read was 0 (not scored).
*Controls:* the debug cog and the other cog; the BRK trials (the debug cog's last read was the whole-burst value -9,196, carried).
*Support:* single-run per build; 4 of 4 pairs per cog, 8 of 8 per build; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation CARRIED, both cogs, both builds (A:181, 190; B:181, 190) · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pd-goertzel-a.spin2` and `-b.spin2`; `RESIDUE` lines A:173-189 and B:173-189; logs `debug_261112-134311` and `debug_261112-134323`.
*Result:* `RESIDUE t, first read X, last read of the trial before in this cog X, Y` `3 -9_196 -9_196 -17_908` (A:173); `7 -526_110 -526_110 -1_024_530` (A:177); `2 -4_180 -4_180 -8_140` (A:182). Print-only and not part of the claim: the gain of the first SINC1 zero burst of a fresh cog was -19 after SINC1-ended runs and -4,864 (= 256 C) after SINC2-ended runs (A:174..189), recorded in the campaign RESULTS.md as an unexplained observation.

### EF-190 · `GETXACC` clears nothing in any of the seven non-Goertzel streamer command classes: read idle, in the instruction after `XINIT`, about 100 clocks in, and after the command, the reading is unchanged — `CONFIRMED`
*KB:* `language/pasm2/getxacc.yaml`; `architecture/streamer/dds-goertzel.yaml`
*Kind:* conformance · characterization (boundary-map of EF-069)
*Relation to the documents:* contradicts SD:1604 "captured into holding registers and cleared using the GETXACC instruction ... Subsequent GETXACC instructions will return the same values until a new streamer command executes" and SD:1285 / CSV:289 "clear X and Y"; agrees with EF-069 and `getxacc.yaml`. The equality of the four reads alone does not contradict SD:1604's "same values" (a holding-register reread would look the same); the contradiction rests on the cross-class ladder: the baseline B falls by 8 C per class (-3,135, -3,287, -3,439, -3,591, -3,743, -3,895, -4,047, the 8-term preamble each time), so the accumulator was carried through each class's command and three reads and not cleared; CSV:289 ("clear accumulators") is the plainer contradiction. Extends EF-069 from one non-Goertzel mode (`$4000`) to the seven classes of SD:1316-1391.
*Applicability:* as EF-187 (builds a and b).
*Coverage:* one command per class, count `$400`, S = 0, D[27:23] cleared at run time: imm->LUT `$0000_0400`, imm->pins `$4000_0400`, RDFAST->LUT `$7002_0400`, RDFAST->pins `$8000_0400`, RDFAST->RGB `$B006_0400`, pins->DACs/WRFAST `$C000_0400`, ADC->DACs/WRFAST `$F002_0400`; B non-zero per class (-3,135 .. -4,047); reads G1 idle, G2 next instruction, G2L at 100 clocks, G3 after; both channels; 3 trials per build in the cog without the debugger (the debug cog's three trials print the same). **not tested:** other mode words in a class (DAC, pin-output or hub-write enables are cleared by the rig), non-zero S, other counts, whether each class's data path produced its output (not observed: the command is evidenced by the XFI flag and its duration only), `XCONT`/`XZERO` forms, GETXACC in the same cycle as a command boundary.
*Controls:* `$4000` UNCHANGED as EF-069; XMID 0 and XEND 1 each class, each trial (the command ran its count); B non-zero so a clear would show; the SINC1 control held.
*Support:* single-run per build; 3 repeats per build per cog; two builds; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation UNCHANGED in 7 of 7 classes (A:191-197, B:191-197): G1 = G2 = G2L = G3 = B, X and Y · conformance violates SD:1604 and CSV:289 for the non-Goertzel classes
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pd-goertzel-a.spin2` and `-b.spin2`; `RAW tN cls ...` lines (A:54-60, B:55-61 and the later trials); logs `debug_261112-134311` and `debug_261112-134323`.
*Result:* `cls imm-pins -3_135 -6_105 -3_135 -6_105 -3_135 -6_105 -3_135 -6_105 -3_135 -6_105 0 1`; `cls imm-LUT -3_287 -6_401` x5 `0 1`; `cls RDFAST-LUT -3_439 -6_697 ...`; `cls RDFAST-pins -3_591 -6_993`; `cls RDFAST-RGB -3_743 -7_289`; `cls pins-DAC -3_895 -7_585`; `cls ADC-DAC -4_047 -7_881` (each followed by XMID 0 XEND 1).

### EF-191 · After a SINC2 Goertzel burst of N clocks the second stage holds C N(N-1)/2, an idle read keeps it, and a SINC2-mode zero-term burst adds the first stage N C on every clock; the next SINC1-mode zero burst adds it once and zeroes it — `CONFIRMED`
*KB:* `language/pasm2/getxacc.yaml`; `architecture/streamer/dds-goertzel.yaml`
*Kind:* characterization · boundary-map (scopes EF-070's zero-burst workaround to SINC1)
*Relation to the documents:* agrees with the accumulation table, SD:1608-1617 (SINC2 `SIN_MUL += ...`, `SIN_ACC += SIN_MUL`); agrees with EF-072's carry model and resolves its scope note ("in SINC2 the E5 zero-burst workaround does not flush the first stage", untested); contradicts the unscoped "A short zero-term burst (same mode ...) after the burst delivers it: the reading then holds all N terms" if applied to SINC2 (`getxacc.yaml`): for SINC2 the reading does not hold N terms and a same-mode zero burst is not a delivery.
*Applicability:* as EF-187 (builds a and b).
*Coverage:* N = 64 and 65; sequence: SINC1 zero burst, SINC1 zero burst, SINC2 burst N, 1,000 clocks, idle read, two SINC2 zero bursts (4 clocks, S[15:12] = 0), two SINC1 zero bursts; P3 low, C = -19 (X) and -37 (Y); fixed LUT, NCO `$8000_0000`; 3 trials per build in the cog without the debugger (identical in the debug cog). **not tested:** other N, P3 high, a non-zero first stage at burst start in this rig (EF-072 covers it in streams), XCONT streams, zero bursts of another length, SINC2 with a non-constant term.
*Controls:* the SINC1 sequences reproduce EF-070 (d1 = (N-1)C, R1b = R1, d2 = C, d3 = d4 = d5 = 0, B = B0s) (`CONTROL ... 1 1 1`); CAL +-64 C.
*Support:* single-run per build; 3 repeats per build; two builds; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation LAG (d1 -38,304 / -39,520; Y -74,592 / -76,960), HOLDS (R1b = R1), NOT FLUSHED (d2 = d3 = -4,864 / -4,940 = 4 N C; Y -9,472 / -9,620), SINC1 flushes once (d4 = -1,216 / -1,235 = N C, d5 = 0) (A:198-201, B:198-201) · conformance agrees with the accumulation table
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pd-goertzel-a.spin2` and `-b.spin2`; `seq SINC2 N64` / `seq SINC2 N65` lines (A:63-64, B:64-65 and the later trials); logs `debug_261112-134311` and `debug_261112-134323`.
*Result:* `seq SINC2 N64 -6_498 -12_654 -6_498 -12_654 -44_802 -87_246 -44_802 -87_246 -49_666 -96_718 -54_530 -106_190 -55_746 -108_558 -55_746 -108_558`; `seq SINC2 N65 -55_746 -108_558 -55_746 -108_558 -95_266 -185_518 -95_266 -185_518 -100_206 -195_138 -105_146 -204_758 -106_381 -207_163 -106_381 -207_163`.

### EF-192 · A `GETXACC` inside a running SINC2 Goertzel burst zeroes the second stage and leaves the first stage running: the read plus the next read equal one unread burst — `CONFIRMED`
*KB:* `language/pasm2/getxacc.yaml`
*Kind:* characterization · regression (extends EF-069 half B to SINC2)
*Relation to the documents:* agrees with `getxacc.yaml` (a read inside a Goertzel burst clears and partitions, shown for SINC1) and supplies by direct measurement the premise of its SINC2 constraint ("SINC2's first stage is a running integral GETXACC does not clear"); SD:1608 says ACC is read and cleared, silent on the first stage.
*Applicability:* as EF-187 (builds a and b).
*Coverage:* a SINC2 burst N = 256, reads 36 and 100 active clocks in (dly 30, 94), both channels, 3 trials per build in the cog without the debugger; an idle read afterwards. **not tested:** other N or landing points (36 and 100 only; 2..255 allowed), P3 high, XCONT streams.
*Controls:* the unread SINC2 run A in the same trial: RA-P = -620,160 / -1,207,680 (= C N(N-1)/2); SINC1 run B reproduces EF-069 (landing 35 / 99, dd = 0, R2b = R2); a not-landed filter (none dropped: 12 of 12 landed).
*Support:* single-run per build; 3 trials x 2 reads x 2 channels = 12 per build; two builds; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation PARTITIONS (dd = 0 in 12 of 12 per build, A:203, B:203), an idle read after a read inside HOLDS (R2b = R2, A:204, B:204) · conformance not applicable (silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pd-goertzel-a.spin2` and `-b.spin2`; `RAW tN run2` lines (A:65, B:66 and the later trials); logs `debug_261112-134311` and `debug_261112-134323`.
*Result:* `run2 -106_533 -207_459 -726_693 -1_415_139 | -731_709 -1_424_907 -743_679 -1_448_217 4 0 -608_190 -1_184_370 -608_190 -1_184_370 | -613_206 -1_194_138 -707_256 -1_377_288 4 0 -526_110 -1_024_530 -526_110 -1_024_530`: R1-P = -11,970 (i = 36) and -94,050 (i = 100); dd = 0 and 0.

## 2026-11 evidence-trust campaign — Visit 1B (silicon, 2026-11-12, re-run of held items)

Campaign [2026-11 — evidence trust](campaigns/2026-11-evidence-trust/README.md); the per-program list, the items still held and the unexplained observations are in its [RESULTS.md](campaigns/2026-11-evidence-trust/RESULTS.md) ("Visit 1B"). Same board and clock as Visit 1: bare Rev C board, 200 MHz from the 20 MHz crystal (`_clkfreq 200_000_000`), `pnut-ts` v1.55.10 `-d`, PNut-Term-TS v1.1.2; the runs were made between 15:31 and 15:34 on 2026-11-12 (the P-K re-run at 21:37). Each run binary equalled a fresh compile of its source when it was run. **Source versions:** the `.spin2` that ran is, for every program filed here (P-P, P-A, P-B, P-I, P-J, P-L, P-O, P-C), the version in commit `922c5b28` (`git log` on each file names it as the latest commit; the working-tree file is unchanged from it); the later commit `34190b43` changes the campaign README only, and `0550d36a` changes P-K, whose re-run (EF-214 .. EF-218) used it. The `.bin` size and SHA-256 in each entry are those of the `tests/*.bin` that was downloaded (the log's `Size:` line equals the file). The logs are named in each entry and are not versioned. Every entry was derived from the raw log by a first reader and re-derived by a second reader on 2026-11-12, and carries the second reader's wording corrections. P-K was filed in two steps: its first 1B load ran nothing (a layout check, fixed in `0550d36a`), and its P-K-only re-run of 2026-11-12 21:37 (source of commit `0550d36a`, `.bin` 27,917 bytes, log `debug_261112-213740`) is filed last in this section as EF-214 .. EF-218. Not filed: the P-O arm A sweep (its readings are NO READING by design), the P-K CT1..CT3 flags and the P-K F21 no-load cog `$000` form (NO READING), and the observations listed as unexplained in RESULTS.md. `SD:` is `silicon-doc-text.txt`, `CSV:` is the instruction table's file line, `PM:` is `pasm2-manual-text.txt`.

### EF-193 · After `SETPAT`, the PAT flag was set when the selected condition went from false to true, from either pin direction and for `==` and `!=` on INA and INB; a condition already true when `SETPAT` executed set nothing, and did not stop a later false-then-true entry from setting it — `CONFIRMED`
*KB:* `language/pasm2/setpat.yaml`; `language/pasm2/pollpat.yaml`; `language/pasm2/waitpat.yaml`; `architecture/event_system.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`
*Kind:* characterization · conformance (of SD:2158-2161)
*Relation to the documents:* contradicts SD:2158-2161 read as a level: "Set whenever (INA & D) != S after 'SETPAT D/#,S/#' with C=0 and Z=0." (and the three other C/Z lines): the condition was true for 64 or more clocks after the `SETPAT` in PA1, PA4, PA6 and PA8 and the flag stayed clear. The same words can be read as an event, which the document does not state. Agrees with SD:2157 "Cleared on SETPAT" and SD:2162. The PASM2-page wording (`setpat.yaml:16-17`, `pollpat.yaml:10-11`, `waitpat.yaml:26-28`) restates the SD.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 19,322 bytes, SHA-256 `f83850ce7bae25487f9a7c5b53abf8b45dd642b23ad7a0bf439aba5eda18aa20`; pins P0, P1 and P32, each driven by a cog, nothing attached; log `debug_261112-153208`, 2026-11-12.
*Coverage:* PA3 (INA `==`, P0 low-high-low), PA4 (INA `==`, P0 high-low-high), PA5 (INA `!=`, P0 high-low-high), PA6 (INA `!=`, P0 low-high-low), PA7 (INB `==`, P32 low-high-low), PA8 (INB `==`, P32 high-low-high), PA10 (INB `!=`, P32 high-low-high), PA11 (as PA3 with P0 driven by another cog), PA1 (mask 0 `==`, true throughout), PA2 (mask 0 `!=`, false throughout); one-bit masks `%1/%1`; 32 clocks or more between every step; 3 repeats each. The level, Z-reversed and never-set readings are excluded by PA3-PA8; the masked-input-change reading is excluded by PA9 (EF-194). **not tested:** pins other than P0, P1 (as a masked bit) and P32; INB `!=` high-low-high; a transition within the first clocks after `SETPAT`; a pulse shorter than 32 clocks; a transition into a condition of two or more mask bits; external or smart-pin drive; other clocks; how soon after the transition the flag is set (it was always present at the read 32 clocks after).
*Controls:* CTL-PIN (P0, P1, P32 low and high, 3 of 3); CLEAN (`g0 $0000_000E`, bit 8 clear before every arm, 3 of 3); PIN premise (the pin sequence equals the table in every arm); PA2 (a false condition sets nothing); GETBRK bit 8 and the POLLPAT that follows agree in every arm (r and c pairs); PA7, PA8 and PA10 move only P32 with P0 held low, so INB is the port read; PA11 repeats PA3 with the transition made by another cog.
*Support:* single-run, 3 repeats inside the run (identical in every arm); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation the flag was set after the false-to-true transition in PA3, PA5, PA7, PA10 and PA11 (sig `%00011000`) and after the second entry in PA4, PA6 and PA8 (sig `%00000011`); clear while the condition held from the `SETPAT` (PA1 `%00000000`; r1 and r2 of PA4, PA6, PA8) · conformance violates SD:2158-2161 read as a level
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2` arms PA1-PA8, PA10, PA11; log `debug_261112-153208`, `RAW PA* n` lines (L:34-76)
*Result:* `RAW PA3 1 g0 $0000_000E r1 $0000_000E c1 0 r2 $0000_000E r3 $0000_011E c2 1 r4 $0000_001E r5 $0000_001E c3 0 pins %000 %001 %000 ackto 0 sig %00011000`; `RAW PA4 1 g0 $0000_000E r1 $0000_001E c1 0 r2 $0000_001E r3 $0000_001E c2 0 r4 $0000_001E r5 $0000_011E c3 1 pins %001 %000 %001 ackto 0 sig %00000011`; PA1 `sig %00000000`; PA5, PA7, PA10, PA11 sig `%00011000`; PA6, PA8 sig `%00000011`; agree 3 each.

### EF-194 · After a `POLLPAT` consumes the PAT flag, a condition that stays true does not set it again within 32 clocks (`POLLPAT`, `JPAT`, `WAITPAT` and GETBRK bit 8 read the same flag), and a change of a masked input while the condition holds true sets nothing — `CONFIRMED`
*KB:* `language/pasm2/pollpat.yaml`; `language/pasm2/waitpat.yaml`; `language/pasm2/jpat.yaml`; `language/pasm2/jnpat.yaml`; `language/pasm2/getbrk.yaml`; `architecture/event_system.yaml`
*Kind:* characterization · conformance (of SD:2158-2162)
*Relation to the documents:* contradicts SD:2158-2161 read as a level: after the `POLLPAT` in PG (or the `JPAT`) the condition (P0 high, `==` `%1`) held and the flag was clear 32 clocks later. Agrees with SD:2162 "Also cleared on POLLPAT/WAITPAT/JPAT/JNPAT" and with `getbrk.yaml:45` "D[08] pin pattern match occurred" (GETBRK bit 8 is the flag the consumers read). Silent on a masked-input change under a true condition (the SD gives no such case).
*Applicability:* as EF-193 (`.bin` 19,322 bytes, SHA-256 `f83850ce7bae25487f9a7c5b53abf8b45dd642b23ad7a0bf439aba5eda18aa20`, log `debug_261112-153208`).
*Coverage:* PG: `SETPAT` with P0 low, `==` `%1`, `DRVH`, then GETBRK, `POLLPAT`, 32 clocks, GETBRK, `POLLPAT`; a rebuild with `JPAT`, 32 clocks, GETBRK; a rebuild with `SETQ` timeout 200 and `WAITPAT`; a keep-low rebuild with `JNPAT`. PA3 r4 (flag clear 32 clocks after the consume with P0 high). PA9: INA `!=`, mask `%11`, match `%00`, P1 toggled `%01 -> %11 -> %01`, the condition true before and after each change. 3 repeats. **not tested:** a hold longer than 32 clocks after the consume (a slow level re-arm is not excluded); a change into a multi-bit condition; `==` with a two-bit mask under a held condition; a toggle of a masked pin while a different pin holds the condition; `JNPAT` with the condition true; `WAITPAT` started with the condition already true.
*Controls:* GETBRK bit 8 against each consumer in every row (c1 = g1.8, c2 = g2.8; jp 1 and dt 4 show the flag was set at the `JPAT` and `WAITPAT`); PG premise g1.8 = 1; P0 read `%001` then `%000` (the keep-low build); CLEAN.
*Support:* single-run, 3 repeats inside the run (identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation PG sum `%11001001` (g1.8 1, c1 1, g2.8 0, c2 0, jp 1, g3.8 0, cw 0, jn 1, dt 4 clocks); PA9 sig `%00000000` · conformance violates SD:2158-2161 read as a level
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2` arms PG and PA9; log `debug_261112-153208`, L:66-68, 78-81
*Result:* `RAW PG 1 g0 $0000_000E g1 $0000_011E c1 1 g2 $0000_001E c2 0 jp 1 g3 $0000_001E cw 0 dtraw 6 pair 2 jn 1 pins %001 %000 sum %11001001`; `RAW PA9 1 g0 $0000_000E r1 $0000_001E c1 0 r2 $0000_001E r3 $0000_001E c2 0 r4 $0000_001E r5 $0000_001E c3 0 pins %001 %011 %001 ackto 0 sig %00000000`.

### EF-195 · The XMT flag was not set by an idle streamer or an empty command buffer: nothing in 2,000 clocks after `XINIT #0,#0`, nothing after a lone `XINIT` of 4 or 1,024 rollovers (during it or after it), and nothing set again after a `POLLXMT` while the streamer was idle — `CONFIRMED`
*KB:* `language/pasm2/pollxmt.yaml`; `language/pasm2/waitxmt.yaml`; `language/pasm2/jxmt.yaml`; `language/pasm2/jnxmt.yaml`; `language/pasm2/xcont.yaml`; `language/pasm2/getbrk.yaml`; `architecture/event_system.yaml`; `architecture/interrupts.yaml`; `architecture/streamer/overview.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`
*Kind:* characterization · conformance (of SD:2175, SD:2049)
*Relation to the documents:* contradicts SD:2175 "Set whenever the streamer is ready for a new command." and, read as a level, SD:2049 "Event 10 = Streamer command buffer is empty - it's ready to accept a new command": the streamer was idle with an empty buffer for 2,000 clocks (XN), after a 4-rollover `XINIT` (XA) and a 1,024-rollover `XINIT` (XB), and the flag stayed clear. SD:2049's wording can be read as an event ("the buffer becomes empty"), which the document does not state. Agrees with SD:2174 "Cleared on XINIT/XZERO/XCONT" and SD:2176 (the POLL/WAIT/J clears). Every `XINIT` in these arms also clears the flag (SD:2174), so "a lone `XINIT` leaves it clear" means no rise after the clear.
*Applicability:* as EF-193 (`.bin` 19,322 bytes, SHA-256 `f83850ce7bae25487f9a7c5b53abf8b45dd642b23ad7a0bf439aba5eda18aa20`, log `debug_261112-153208`); streamer commands carry no pin or DAC.
*Coverage:* XN (idle after the preamble's `XINIT #0,#0`, window 2,000 clocks), XA (`XINIT $4000_0004`, window 2,000), XB (`XINIT $4000_0400`, window 3,000; the buffer empty while the 1,024-rollover command ran), XG build 4 (lone `XINIT $4000_0100`, then 1,500 clocks, `JNXMT` taken), and the POLLXMT-then-32-clocks reads of XC, XE, XF, XF2 and XG (cP2 0); sampling every 28 clocks (p 28); mode `$4000_xxxx`, NCO `$8000_0000`; 3 repeats. **not tested:** other mode words and counts; a lone `XINIT` at a lower NCO rate; an idle streamer longer than 3,000 clocks; the state at cog start without a preceding `XINIT #0,#0`; a lone `XINIT` followed by another `XINIT`.
*Controls:* CTL-XFI (XA f11 12 f12 12, XB f11 1048: the streamer ran each command for its count); the XG and XC consumers show the flag is set elsewhere (g1.10 1), so GETBRK bit 10 and POLLXMT/JXMT/WAITXMT read the same flag; CLEAN (`g0 $0000_000E`).
*Support:* single-run, 3 repeats inside the run (identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation f10 none and gF bit 10 clear in XN, XA, XB; cP 0 0 · conformance violates SD:2175 read as a level
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2` arms XN, XA, XB, XG; log `debug_261112-153208`, L:84-95, 116-119
*Result:* `RAW XN 1 ... f10 none f11 none f12 none n 73 e1 10 eN 2026 p 28 gF $0000_000E cP 0 0 gP $0000_000E`; `RAW XA 1 ... f10 none f11 12 f12 12 n 72 e1 12 eN 2000 p 28 gF $0000_180E cP 0 0 gP $0000_180E`; `RAW XB 1 ... f10 none f11 1048 f12 12 n 108 e1 12 eN 3008 p 28 gF $0000_180E cP 0 0`.

### EF-196 · The XMT flag was set after a queued `XCONT` took over behind a 256-rollover `XINIT` (first seen at 270 clocks, last clear sample at 242, not at about 1,280 where the queued 1,024-rollover command ends), within 10 clocks of the NCO start behind a perpetual `XINIT` at a stopped NCO, and at the first read after a lone `XCONT` or `XZERO` on an idle streamer; a lone `XINIT` never set it; once set it stayed set until a `POLLXMT`, `JXMT` or `WAITXMT` consumed it — `CONFIRMED`
*KB:* `language/pasm2/pollxmt.yaml`; `language/pasm2/waitxmt.yaml`; `language/pasm2/jxmt.yaml`; `language/pasm2/jnxmt.yaml`; `language/pasm2/xcont.yaml`; `language/pasm2/xzero.yaml`; `language/pasm2/xinit.yaml`; `architecture/event_system.yaml`; `architecture/streamer/overview.yaml`
*Kind:* characterization · boundary-map (of EF-195)
*Relation to the documents:* contradicts SD:2175 "Set whenever the streamer is ready for a new command." read as a level (the flag was set after certain commands, not whenever the streamer was ready; EF-195). The documents do not state what sets the flag: SD:2049 names a condition ("Streamer command buffer is empty - it's ready to accept a new command") and does not say whether it is a level or an event; SD:2172-2176 and the STREAMER section (SD:1282-1311) say nothing of a command beginning or ending raising it. Agrees with SD:2174 "Cleared on XINIT/XZERO/XCONT" (the rise in XF follows the `XCONT`'s clear).
*Applicability:* as EF-193 (`.bin` 19,322 bytes, SHA-256 `f83850ce7bae25487f9a7c5b53abf8b45dd642b23ad7a0bf439aba5eda18aa20`, log `debug_261112-153208`).
*Coverage:* XC (`XINIT $4000_0100`, `XCONT $4000_0400`: gX bit 10 clear right after the `XCONT`; first seen at 270 with the sample before it at 242 clear, window 3,000; XFI at 1306); XE (`SETXFRQ #0`, perpetual `XINIT $4000_FFFF`, `XCONT $4000_0400`; gE1 clear after 200 clocks; then `SETXFRQ $8000_0000`; flag seen at the first sample, 10; XFI at 1046); XF (lone `XCONT $4000_0400` on the idle streamer: gX `$140E`, f10 16 = the first sample, XFI 1052); XF2 (lone `XZERO`, identical); XG builds 1-3 (the flag set by the XC build is cleared by `POLLXMT`, `JXMT` and `WAITXMT`). XD (a third command waiting for the buffer): no flag at the first sample, 271, ten clocks after the third `XCONT` returned at 261; first seen at 1307; observed and unexplained. "Not at the end of a command" holds for commands started by `XINIT` (XA at 4 rollovers, XB at 1,024: no rise at the finish, and none in the 1,500 clocks after in XG build 4); for a command that came from the buffer the finish was not tested, because the flag was already set when it ended and no read consumed it between (XC, XE, XF, XF2). 3 repeats each. **not tested:** the end of a buffered command after its flag was consumed (a second rise at the end is not excluded); `XZERO` behind a running command; `XCONT` behind a buffered `XCONT`; modes other than `$4000_xxxx`; counts other than 4, 256, 1,024 and `$FFFF`; NCO rates other than `$8000_0000` and stopped; what makes XD differ; the clock at which the flag is set inside the 28-clock sample interval (the 242-270 bound uses the XD arm's tend 261 as the take-over time, a different arm).
*Controls:* CTL-XFI; X-C f11 1306 (both commands ran their counts); CTL-NCO0 (gE1 bits 11 and 12 clear at the stopped NCO, f11 1046 once started); XC gX bit 10 clear (queueing sets nothing); XE gE1 bit 10 clear (queued behind a stopped NCO sets nothing); XG premise g1.10 1; XN, XA, XB as the negative controls (EF-195); cP 1 then cP2 0 in XC, XE, XF, XF2, XG (the consumer clears it and the idle streamer does not set it again).
*Support:* single-run, 3 repeats inside the run (identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation XC f10 270 (not about 1280); XE f10 10 (not about 1024); XF and XF2 f10 16 with gX bit 10 set right after the instruction; XD f10 1307 with none at 271; a lone `XINIT` set nothing (XA, XB, XG build 4) · conformance violates SD:2175 read as a level; the documents are silent on what sets the flag
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2` arms XC, XD, XE, XF, XF2, XG; log `debug_261112-153208`, L:96-119
*Result:* `RAW XC 1 ... gX $0000_100E f10 270 f11 1306 f12 18 n 108 e1 18 eN 3014 p 28 gF $0000_1C0E cP 1 0 gP $0000_180E ds1 4`; `RAW XE 1 ... gX $0000_000E gE1 $0000_000E f10 10 f11 1046 f12 10 ... gF $0000_1C0E cP 1 0`; `RAW XF 1 ... gX $0000_140E f10 16 f11 1052 f12 16 ...`; `RAW XF2 1` the same fields; `RAW XD 1 ... ds1 4 ds2 251 tend 261 ... f10 1307 f11 1307 f12 271`; `RAW XG 1 ... g1 $0000_1C0E c1 1 g2 $0000_180E c2 0 jx 1 g3 $0000_180E cw 0 dtraw 6 pair 2 gn $0000_180E jn 1 sum %11001001`.

### EF-197 · An `XCONT` returned in 2 clocks when it went into an empty command buffer behind a running 256-rollover `XINIT`, behind a perpetual `XINIT` at a stopped NCO and on an idle streamer, and so did an `XZERO` on an idle streamer; a third command with the buffer occupied waited 249 clocks, about the length of the first command — `CONFIRMED`
*KB:* `language/pasm2/xcont.yaml`; `language/pasm2/xzero.yaml`; `architecture/streamer/overview.yaml`
*Kind:* characterization · conformance (of SD:1407)
*Relation to the documents:* agrees with SD:1311 "There is a single-level command buffer in the streamer, enabling you to give it two initial commands before it makes you wait for the first command to finish before accepting another." Contradicts, read as the instruction waiting, SD:1407 ("XZERO and XCONT ... wait for the prior command's last clock cycle. If the streamer count has already run down to 0, there is no waiting. ...") and SD:1283-1284 ("Issue command on final NCO rollover (waits)"), and the served wording that copies them (`xcont.yaml:36`, `xzero.yaml:32-37`).
*Applicability:* as EF-193 (`.bin` 19,322 bytes, SHA-256 `f83850ce7bae25487f9a7c5b53abf8b45dd642b23ad7a0bf439aba5eda18aa20`, log `debug_261112-153208`).
*Coverage:* XC stall2 2 (`XCONT` behind a 256-rollover `XINIT` with about 250 clocks of the first command still to run); XE stall 2 (`XCONT` behind a perpetual `XINIT` at NCO 0); XF stall 2 (`XCONT`, idle streamer); XF2 stall 2 (`XZERO`, idle streamer); XD stall3 249 (the third command after `XINIT` and `XCONT`; tend 261, against a 256-rollover first command plus a 5-clock issue offset). Stall = the GETCT pair around the instruction minus the 2-clock pair. 3 repeats each. **not tested:** `XZERO` behind a running command; the stall of an `XINIT`; other counts, modes or NCO rates; a third command behind a perpetual first command; the exact clock the stalled instruction ends (tend is relative to a GETCT taken before the `XINIT`); no marker shows the first command's end in XD.
*Controls:* the GETCT pair measured in the same run (`pair 2`); XD's stall3 is 249 in 3 of 3; XC's first command was shown to run (f11).
*Support:* single-run, 3 repeats inside the run (identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation IMMEDIATE (2) for the first three forms and `XZERO` on an idle streamer; WAITED 249 for the third command in XD · conformance agrees with SD:1311; violates SD:1407 and SD:1283-1284 read as the instruction waiting
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2` arms XC, XD, XE, XF, XF2; log `debug_261112-153208`, L:96-115
*Result:* `RAW XC 1 ... ds1 4`; `RAW XD 1 ... ds1 4 ds2 251 tend 261` (printed `stall2 2 IMMEDIATE stall3 249 WAITED tend 261`); `RAW XE 1 ... ds1 4`; `RAW XF 1 ... ds1 4`; `RAW XF2 1 ... ds1 4`; pair 2 in each.

### EF-198 · In hub execution, `JMP D`, `CALLA D` and `CALLB D` to a target at byte offset +1, +2 or +3 past a long, at two slot phases, cost the same clocks, pass for pass, as to a long-aligned target: the documented extra clock for a branch to a non-long-aligned hub target was not observed — `NOT-OBSERVED`
*KB:* `language/pasm2/concepts/cog_hub_execution.yaml`; `language/pasm2/concepts/execution_modes.yaml`; `language/pasm2/concepts/branch_addressing.yaml`; `language/pasm2/hubexec.yaml`; `architecture/cog.yaml`; `architecture/hub.yaml`; `architecture/fifo.yaml`; `language/pasm2/jmp.yaml`; `language/pasm2/calla.yaml`; `language/pasm2/callb.yaml`; VO-J-074 (hub part)
*Kind:* conformance · characterization
*Relation to the documents:* the documents state the extra clock as a rule: "If the instruction being branched to is not long-aligned, one additional clock cycle is required" (SD:351; `p2-hardware-manual-text.txt:458`; `p2-datasheet-text.txt:657`), and the PASM2 manual p.57 footnote "+1 clock cycle if target address isn't long-aligned in Hub RAM" (PM:1671). It was not reproduced in the cases tested. The instruction table does not state it: its "* +1 if crosses hub long" footnote (CSV:14, CSV:20) sits on the Hub Exec column header and is attached to the CALLA and CALLB counts, and speaks of crossing a hub long, not of the target's alignment; `JMP D` (CSV:341, hub `13...20`) carries no such footnote. Extends EF-129 (long-aligned target 15 / 22).
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 26,468 bytes, SHA-256 `6d295613785ccb5dda11e0abe274b603250a97815551c802e393878e3e6c4e38`; log `debug_261112-153221`, 2026-11-12.
*Coverage:* hub-exec `jmp t_p2`, `calla t_p2`, `callb t_p2` (D = a register holding a hub address; PTRx at a long-aligned slot) to targets at byte offsets +0 (control), +1, +2, +3 in two slot phases (target long on hub slice 5 and on slice 6, mod 8); first instruction `mov t_mk, #MK_BASE + n`, then `getct`, `ret`, all unaligned; eight passes (eight hub phases) x 3 repeats per case, each case's sequence compared with its +0 control pass for pass; 18 cases. **not tested:** the six other target slices; relative `JMP #`; a cog-to-hub branch; hub `RET`, `RETA`, `RETB`, `CALL`, `DJNZ`, `TJZ`; a first instruction other than `mov #imm,reg`; PTRx at offsets other than +0 in the widened arm (the older arm D hub, unchanged from Visit 1, ran PTRx at +0 and +1 with the same cost); branches with a pending interrupt or `REP`; a positive control for a fetch-alignment cost (none exists in this run).
*Controls:* the +0 control of each phase and form (the same marker routine at a long-aligned byte) read lowest/highest 15 / 22 (`JMP D`, both phases), 23 / 30 and 24 / 31 (`CALLA D`, phase 0 and 1), 19 / 26 and 20 / 27 (`CALLB D`, phase 0 and 1); hub-execution controls pass (base 2, NOP NOP 4, WAITX 12 / 13, `VERDICT CD hub: hub-execution controls pass`, L283); the run-time layout check (each target at its byte, intact, on its control's slice, the second phase one slice on, code at `$400` or above) passed (`layout right (1 yes) $0000_0001`, L337); the marker `$0B0 + n` was read back in 8 of 8 passes in all 72 case-lines, so the instruction at the target's own byte ran first; each call left its return address at PTRx (`$1DA0` for `CALLA`, `$1DB0` for `CALLB`). The cog-execution PTRx write straddle +1 (EF-130) is measured in the same run, but it is a different mechanism and is not a control for a fetch-alignment cost.
*Support:* single-run, 3 repeats x 8 passes inside the run (identical, 18 cases); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation no case in 18 differs from its +0 control at any of the eight start phases; counters `6 0 0 0` (NO ALIGNMENT COST, ALIGNMENT COST, OTHER, NO READING) for each form · conformance not applicable (the documented extra clock was not observed in the tested configurations; no absence is claimed beyond them)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pa-instruction-flow.spin2` arm D hub widened (`arm_d_wide`, `nt_lay`, `d_align`); log `debug_261112-153221`.
*Result:* `T hub JMP D phase 0 +1 rep 0 clocks 19 18 17 24 23 22 21 20 ptrx $5E5E_5E5E marks $0000_00B1` and the +2, +3 lines, three repeats (L205-216); phase 1 `clocks 20 19 18 17 24 23 22 21 ... marks $0000_00B4..B7` (L217-228); `hub CALLA D phase 0 +1 ... clocks 32 31 30 29 28 27 26 25 ptrx $0000_1DA0` (L229-240), phase 1 `33 32 31 30 29 28 27 26` (L241-252); `hub CALLB D phase 0 ... 28 27 26 25 24 23 22 21 ptrx $0000_1DB0` (L253-264), phase 1 `29 28 27 26 25 24 23 22` (L265-276); `D hub align target: number, address, long index mod 8` n 0..7 `$1E14 5, $1E35 5, $1E56 5, $1E77 5, $1E98 6, $1EB9 6, $1EDA 6, $1EFB 6` (L329-336); `D hub align: hub JMP D phase 0 +1 lowest, highest cost 15 22 control 15 22 differences 0 0` and the other five `JMP D` lines (L338-349), `CALLA D` costs `23 30 / 24 31` (L352-363), `CALLB D` `19 26 / 20 27` (L366-377); `cases reading NO ALIGNMENT COST, ALIGNMENT COST, OTHER, NO READING $0000_0006 $0000_0000 $0000_0000 $0000_0000` (L350, L364, L378); `VERDICT D hub align JMP D / CALLA D / CALLB D: NO ALIGNMENT COST, offsets +1, +2 and +3 at both slot phases cost the same as +0` (L351, L365, L379). The `NO READING` text on L350, L364 and L378 is the fourth counter's label; its value is 0.

### EF-199 · After `SETQ #3`, `AUGD #n`, `RDLONG …, ptra++` (the RDLONG has no `#D`) and a `WRLONG #imm` probe, the three longs after the probe long also hold the probe's value (record slots 9..11, each `$1357_9AAA`); the four target longs landed at the intended region, PTRA stepped +4, and no other region changed — `CONFIRMED`
*KB:* `language/pasm2/augd.yaml`; `architecture/silicon_errata.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/rdlong.yaml`; `language/pasm2/wrlong.yaml`; VO-J-075
*Kind:* characterization · boundary-map
*Relation to the documents:* agrees on the step (`p2-documentation.txt:197-200` names AUGD; `augd.yaml:48-61`) and on the pending AUGD (CSV:433 "next #D occurrence"). Silent on the three extra longs: searched `augd.yaml`, `setq_block_ops.yaml`, `silicon_errata.yaml` and `p2-documentation.txt:197-216`; `augd.yaml:22` says only that the Q value passes through to the next instruction.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 25,024 bytes, SHA-256 `785136429a71d526043837487fa31fff69e7d8bdce26786f2d3f76e8821d7aa3`; log `debug_261112-153240`, 2026-11-12.
*Coverage:* one sequence: `setq #3` / `augd #$1357_9A00` / `rdlong w_a+2, ptra++` / `mov c_after, ptra` / `wrlong #$0AA, c_pdp` (the hub address of the record); a fresh cog per run, 3 runs. This entry gives where the three extra longs are and what they hold; it does not give how they came to be written. **not tested:** other instructions between the RDLONG and the probe; how long after the AUGD the effect lasts (the probe is the third instruction after it); an AUGD with a transfer that has an immediate `#D` (EF-135 covers the fill: no spill); two AUGD in a row; `SETQ2`; blocks other than 4; hub execution.
*Controls:* `C_BLK` (+16, 4 longs); `C_PRB_D` (a pending AUGD, no SETQ: the probe augments to `$1357_9AAA`, one long written, spill 0, L59-61); `CA_FILL9` / `HA_FILL` (`setq #3`, `wrlong #imm` writes four copies of the immediate); the other 59 cases of the run read as in Visit 1 (EF-131 .. EF-135, spill 0 everywhere else; first reader only). `RIG OK: every control read its documented value in every repeat` (L536).
*Support:* single-run, 3 fresh cogs inside the run (identical records); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation delta +4, ptrbDelta 0, where 1, start 16, n 4, dmg 0; probeD `$1357_9AAA`; spill 3, at record slots 9, 10, 11 (the guards after the probe-D long), each `$1357_9AAA`; cog B, both LUT regions and hub W untouched · conformance satisfies `p2-documentation.txt:197-200` for the step; silent on the extra longs
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pb-e1-map.spin2` case `HA_AUGD` (and the `SPILL` print); log `debug_261112-153240`.
*Result:* `RUN HA_AUGD rep 0 [before after ptrbBefore ptrbAfter] $0000_5368 $0000_536C $0000_0000 $0000_0000 [delta ptrbDelta where start n spill dmg] 4 0 1 16 4 3 0 [probeD probeS] $1357_9AAA $0000_0055` (L509), reps 1 and 2 identical (L518, L527); cog A slots 2..5 `$A5A0_0010 .. $A5A0_0013` (L510); cog B, LUT A, LUT B, hub W all `$5E5E_5E5E` (L511-514); `SPILL HA_AUGD rep 0 [probe D rec 8, guards rec 9..11 after the case] $1357_9AAA $1357_9AAA $1357_9AAA $1357_9AAA [spill counted, outside the block in rec, of those in rec 9..11, in hub W] 3 3 3 0` (L515); `[rec index of each spilled slot] 9 10 11` (L516); `PROBE GUARDS ONLY` (L517); `VERDICT HA_AUGD: OTHER, the raw values are the finding` (L569), `AUGD after the transfer: PENDING` (L570); the label is a print, not a reading.

### EF-200 · In cog execution a backward `<instr> ...,##label` (AUGS plus the instruction, the compiler's 18-bit count, label 303 longs back) misses its label on `JPAT`, `JNPAT`, `JXMT` and `JNXMT` and lands in hub at PC plus the field taken positive, as `DJNZ` and the other 42 S-branch instructions do — `CONFIRMED`
*KB:* `language/pasm2/concepts/branch_addressing.yaml` (`other_s_branches`); `language/pasm2/jpat.yaml`; `language/pasm2/jnpat.yaml`; `language/pasm2/jxmt.yaml`; `language/pasm2/jnxmt.yaml` (the backward `##Label` entries); `language/pasm2/djnz.yaml` (control only); VO-J-057 (the last four of 46)
*Kind:* characterization · boundary-map (across a family; positive control EF-107; completes EF-136)
*Relation to the documents:* silent: SD:5566 lists the S-branch family and SD:5571-5575 shows `##` only for `AND` and `DJNZ`; the instruction table gives "Jump to S" for these four (CSV:213 `JPAT`, CSV:215 `JXMT`) and no augmented-field rule; the served pages say "Not documented ... only backward DJNZ has been run". Agrees with the behaviour measured for the other 42 (EF-136).
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 84,996 bytes, SHA-256 `f407f9812cef3fce4bc8a7ba8d0861d390d8adb4b62380cb8a08da18d3fca2a4`; P0 is driven by the PAT set-up (`DRVL`/`DRVH`, released with `FLTL`), nothing attached; log `debug_261112-153248`, 2026-11-12.
*Coverage:* a backward `##label` of 303 longs (field `$0003_FED1`, 18-bit count) executed in cog RAM from `$1EF`, label at cog `$0C0`, on `JPAT`, `JNPAT`, `JXMT`, `JNXMT`, each under the set-up that makes its condition true (PAT: `DRVL P0`, `SETPAT #1,#1` with C = 0 Z = 1 so the pattern is false, `DRVH P0`, `DRVL P0`; XMT: `SETXFRQ $8000_0000`, `XINIT $4000_0100`, `XCONT $4000_0004`, `WAITX #400`). **not tested:** any other distance; forward `##`; a register S; LUT execution; the far form with a false condition; pin or streamer states other than those set-ups; a second board; what cleared the PAT and XMT flags between runs (bit 8 and bit 10 were clear at the start of each next run while bits 11 and 12 persisted).
*Controls:* positive, the near form `instr #label` (9 longs back) under the same taken set-up landed on its label in 3 of 3 repeats (cog sled return `$0000_00C1`; PI:306, 315, 340-342, 355-357); negative, the near form under the not-taken set-up fell through to its `JMP` in 3 of 3 (class 4); flag gates by the GETBRK WC word after each set-up, read before the near and far runs (PAT set bit 8 = 1 `$0170`, PAT clear bit 8 = 0 `$0070`, XMT set bits 10 and 11 = 1 `$1C70`, XMT clear bit 10 = 0 `$0070`), `flag control after the setup, runs checked 9, not as intended 0` for each of the four cases (PI:309, 318, 349, 364); bit 8 and bit 10 clear before every set-up, so the flag was raised by the set-up and was not left over; in the `$1870` repeats bit 11 (XFI) was already set before the set-up, so the XFI half of the XMT-set gate passed on a leftover and only bit 10 has the clear-before, set-after proof; EF-107 control, the `DJNZ` far form read PC PLUS FIELD (`$0004_00C0`) before any other case (PI:24-25); the words (AUGS `$FF00_01FF`, the opcode with I = 1, the field `$0003_FED1`, near form S = `$01F7`, fall-through = the `$1EF` JMP) and the handler checked for every case. Here `PI:N` is line N of the log.
*Support:* single-run, 3 fresh-cog repeats inside the run of every form, all agreeing in class, value, kind and D-after (the printed GETBRK snapshots differ across repeats in the XMT cases because XFI and XRO persist across a cog restart; the verdicts never use them); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation the far form's pushed return address is `$0004_00C4` in a hub sled long, so the landing is `$0004_00C0` = `$1EF + $3FED1`, for each of the four · conformance not applicable (the documents are silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pi-sbranch-aug.spin2`; each case runs in a fresh worker cog (near taken, near not taken, far taken; 3 repeats each) with the cog filled `$0B0..$1EE` with `CALL #\c_csled`; the landing is read from the CALL's pushed return address; log `debug_261112-153248`.
*Result:* T line per case `[class value kind ret x ...] $0000_0002 $0004_00C0 $0000_0003 $0004_00C4 ...` (`JPAT` PI:308, `JNPAT` PI:317, `JXMT` PI:346-348, `JNXMT` PI:361-363); `SUMMARY cog [LABEL PC+FIELD OFF NOTTAKEN OTHER NOREADING] of 46: 0 46 0 0 0 0; DJNZ control reproduced EF-107 (1 yes) 1` (PI:935).

### EF-201 · In hub execution a backward `<instr> ...,##label` (AUGS plus the instruction, the compiler's 18-bit count, label 303 longs back) lands on its label on `JPAT`, `JNPAT`, `JXMT` and `JNXMT`, as `DJNZ` and the other 42 S-branch instructions do — `CONFIRMED`
*KB:* `language/pasm2/concepts/branch_addressing.yaml` (`other_s_branches`); `language/pasm2/jpat.yaml`; `language/pasm2/jnpat.yaml`; `language/pasm2/jxmt.yaml`; `language/pasm2/jnxmt.yaml` (the backward `##Label` entries); `language/pasm2/djnz.yaml` (control only); VO-J-057 (the last four of 46)
*Kind:* characterization · boundary-map (across a family; positive control EF-107; completes EF-137)
*Relation to the documents:* silent, as EF-200; agrees with the PASM2 manual's hub rule for `##Label` ("multiplied by 4 then added to PC when in Hub execution mode", PM:2192, 2209, 2613, 2648, 2673, 2690) and with EF-137.
*Applicability:* as EF-200 (`.bin` 84,996 bytes, SHA-256 `f407f9812cef3fce4bc8a7ba8d0861d390d8adb4b62380cb8a08da18d3fca2a4`, log `debug_261112-153248`).
*Coverage:* the four instructions executed in place in hub RAM, each in its own block of 338 longs (1,352 bytes: an 18-long near block, then a 320-long far block of 16 sled longs, the label, 300 sled longs, AUGS, the instruction, `JMP`), the far label 136 bytes and the far pair 1,340 bytes after the start of the 338-long block (field `$0003_FED1`); the set-ups run in cog. **not tested:** odd-byte landings (a miss by an odd count would read OTHER or HUNG; none occurred); other distances; forward `##`; a register S; the far form with a false condition; a second board; what cleared the PAT and XMT flags between runs.
*Controls:* positive, the near form under the taken set-up landed on its label (hub sled return = near label + 4) in 3 of 3 for each; negative, the near form under the not-taken set-up fell through in 3 of 3; the condition survives the `JMP D` entry into hub (the near controls show it); flag gates as EF-200 (`$1970`/`$1870` for PAT set/clear, `$1C70`/`$0070` for XMT set/clear; 9 checked, 0 bad, PI:773, 782, 811, 826; bit 8 and bit 10 clear before every set-up; the XFI-half caveat of EF-200 applies to the XMT-set gate); EF-107 control, the `DJNZ` far form in hub landed on its label (PI:481); each hub far pair equals the cog template's word for word; words and handler checked.
*Support:* single-run, 3 fresh-cog repeats inside the run of every form, all agreeing; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation the far form's pushed return address is the block's label + 4 for each of the four (`JPAT` `$C9C4` for label `$C9C0`; `JNPAT` `$CF0C` / `$CF08`; `JXMT` `$DEE4` / `$DEE0`; `JNXMT` `$E42C` / `$E428`) · conformance not applicable
*Status:* accepted
*How proven:* the same program, rig and log as EF-200 (the hub half of the same run).
*Result:* T line pattern `$0000_0001 $0000_0000 $0000_0003 <label+4> ...` (PI:772, 781, 808-810, 823-825); `SUMMARY hub [LABEL PC+FIELD OFF NOTTAKEN OTHER NOREADING] of 46: 46 0 0 0 0 0; DJNZ control reproduced EF-107 (1 yes) 1` (PI:938); hub-block stride `$548` (1,352 bytes).

### EF-202 · A `SETQ #511` then `WRLONG 0,hub` from cog `$000` wrote hub longs for cog addresses `$1F8..$1FD` that equal the values the program had set in PTRA, PTRB, DIRA, DIRB, OUTA and OUTB (read before and after the transfer; the registers did not change during the run) — `CONFIRMED`
*KB:* `language/pasm2/wrlong.yaml`; `language/pasm2/wmlong.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/idioms/hub-memory.yaml`; `architecture/debug_interrupt.yaml`; `language/pasm2/special-registers.yaml`
*Kind:* conformance · characterization (of SD:3276)
*Relation to the documents:* contradicts, for these six registers, SD:3276 "RAM registers $1F8..$1FF are special-purpose registers which cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG": a `SETQ`+`WRLONG` block write put values equal to the six registers into the hub. The sentence names `WMLONG` too, which was not run. The served pages restate it (`wrlong.yaml:20`, `setq_block_ops.yaml:16-17`, `idioms/hub-memory.yaml:92-93`).
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 28,137 bytes, SHA-256 `16dffdbc74ddc66b8170ec9214f797cba48400873c751183f8c426122ad7801f`; P0-P7 and P40-P47 driven by the worker, nothing attached; log `debug_261112-153305`, 2026-11-12.
*Coverage:* `SETQ x / WRLONG 0,hub` from cog `$000` for x = 511, 512, 600, 3 fresh-cog repeats each, after setting PTRA `$0001_2345`, PTRB `$0006_789A`, DIRA `$FF`, DIRB `$FF00`, OUTA `$A5`, OUTB `$5A00`. The mask compares bits 0..5 exactly and bits 6, 7 on the driven pins only. **not tested:** `WMLONG`; a block that starts inside `$1F8..$1FF`; a block `RDLONG` into them; register values other than the ones set; a second cog; one board. Because the registers did not change during the run, the log cannot tell whether the hub got the register or the cog RAM behind it.
*Controls:* the registers read before equal the values set, and after equal before (no RIG FAIL); the driven pins read their levels (INA low byte `$A5`, INB bits 15:8 `$5A`); x = 511 FULL, with hub[0], hub[1], hub[88], hub[89] equal to the image longs (L1191-1192); the sentinel fill before each run (`SENT mask $0`: all eight longs were overwritten).
*Support:* single-run, 9 runs inside it (3 values of x x 3 repeats, identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation six of six hub longs equal the values the program set, read before and after the transfer (9 of 9 runs) · conformance violates SD:3276 for these six registers
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2` register block (cog-write worker, `k_cwr`); log `debug_261112-153305`.
*Result:* `REG x 511 repeat 0 [PTRA PTRB DIRA DIRB OUTA OUTB INA INB] before $0001_2345 $0006_789A $0000_00FF $0000_FF00 $0000_00A5 $0000_5A00 $FFFF_FFA5 $3FFF_5AFF after (same) hub[$1F8..$1FF] $0001_2345 $0006_789A $0000_00FF $0000_FF00 $0000_00A5 $0000_5A00 $0000_01F8 $4000_0200 match mask $3F SENT mask $0 class 32` (L1193; L1194-1195, L1199-1201, L1205-1207 identical).

### EF-203 · The hub longs written for cog addresses `$1FE` and `$1FF` by a `SETQ #511` / `WRLONG 0,hub` from cog `$000` hold `$0000_01F8` and `$4000_0200` in all nine runs (x = 511, 512, 600; 3 repeats), and neither is the INA or INB value read before and after the transfer, in this pin state — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/special-registers.yaml`
*Kind:* characterization
*Relation to the documents:* silent on the value: no source says what a block write puts in the hub long for `$1FE` or `$1FF`; SD:3276 says only that `$1F8..$1FF` "cannot be transferred", and both hub longs were overwritten (SENT mask 0).
*Applicability:* as EF-202 (`.bin` 28,137 bytes, SHA-256 `16dffdbc74ddc66b8170ec9214f797cba48400873c751183f8c426122ad7801f`, log `debug_261112-153305`).
*Coverage:* as EF-202; one INA value (`$FFFF_FFA5`) and one INB value (`$3FFF_5AFF`) per run, equal before and after the transfer. Visit 1 (`debug_261112-134418`, L1192, a different `.bin`, x = 511, repeat 0 only) printed the same two values. **not tested:** the identity of either value; independence from the pin state beyond the one state; dependence on the cog number (not printed); a build without `-d`; a cog after a debug interrupt; seeding the RAM at `$1FE` and `$1FF`; `WMLONG`.
*Controls:* as EF-202; the INA and INB reads before and after the transfer are equal, so the difference from the hub longs is not a pin change; hub[511] `$4000_0200` (L1191).
*Support:* single-run, 9 runs inside it (identical); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation the two longs are constant over x and repeats; slot `$1FE` differs from INA in the driven byte (`$F8` against `$A5`), slot `$1FF` from INB in bits 15:8 (`$02` against `$5A`) · conformance not applicable (silent on the value)
*Status:* accepted
*How proven:* as EF-202.
*Result:* hub `[$1FE $1FF]` = `$0000_01F8 $4000_0200` in L1193-1207; INA `$FFFF_FFA5`, INB `$3FFF_5AFF`; `match mask $3F` (bits 6 and 7 clear).

### EF-204 · A `POLLATN` starting 2 clocks after a `COGATN`'s start sees the attention flag and one starting 1 clock after does not (the latency bounds meet at 2 over 24 passes); the ISR's first `GETCT` on the attention event reads 8 to 9 clocks after the `COGATN`'s start, 8 or 9 alternating by pass, with the attention flag set in 24 of 24 passes — `CONFIRMED`
*KB:* `architecture/cog_attention.yaml`; `language/pasm2/cogatn.yaml`; `language/pasm2/pollatn.yaml`; `architecture/event_system.yaml`; `architecture/interrupts.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`
*Kind:* characterization
*Relation to the documents:* silent: `cog_attention.yaml:64`, `:310`, `:315` and `cogatn.yaml:26` record the clocks from a `COGATN` to the receiving cog's flag, and to attention-interrupt entry, as not documented, and no page states a different N. `COGATN`'s own 2 clocks are documented. Extends EF-155, which holds the flag results from the same arm; settles Visit 1's held record F.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 62,120 bytes, SHA-256 `894bb70e43500e8a398f126b6e71f226f24bc111482cb9cc67ba61767ea6e58a`; log `debug_261112-153319`, 2026-11-12.
*Coverage:* a sender cog and the receiver wait for one CT time; the sender does `GETCT`, then `COGATN` 40 + pass clocks after it (pass 0..7); poll form: 32 pairs of `POLLATN WC` / `RCL` at 4 clocks a pair; ISR form: INT1 on event 14 over 32 `ADD`s; 3 repeats x 8 passes = 24 passes per form; two cogs, one sender offset (the sender's GETCT less its target is 4 in every pass). **not tested:** more than two cogs; a strobe to several cogs; a self-strobe; other sender offsets; an ISR in hub; CT2/CT3.
*Controls:* sender rulers per run: GETCT pair 2 and GETCT, `COGATN #0`, GETCT 4 (L1949, 1953, 1957, 1964, 1968, 1972); the sender's GETCT less its target is 4 in 24 of 24 passes in each form (L1952, 1956, 1960, 1967, 1971, 1975; `4 4` at L1961, L1976); receiver sled 128 (f0 130) in every poll pass; exactly one poll saw the flag in every pass and none by the first poll (`2 2 0`); three passes of each form re-derived by hand by the second reader.
*Support:* single-run, 24 passes per form inside it; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation poll: EXACT 2 (bounds 2 and 2 over 24 passes); ISR: RANGE 8..9, attention flag set in 24 of 24 · conformance not applicable (silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm I4; log `debug_261112-153319`.
*Result:* `I COGATN poll: latency bounds lower, upper; passes seen by the first poll 2 2 0` (L1962); `VERDICT I COGATN to flag: EXACT ... 2 4` (L1963); `I COGATN ISR: COGATN to ISR lowest, highest; ISR passes with the attention flag, of 8 9 24 24` (L1977); `VERDICT I COGATN to ISR: RANGE ... 8 9` (L1978); raw sender GETCT `55_054_763 55_058_980 ...`, target `55_054_759 55_058_976 ...` (L1950-1951); f5 `8_195` (`$2003`) in all 24 ISR passes, `ATN flag: NOT CLEARED`, `ATN INT flag: SET` (L1979-1980).

### EF-205 · `WAITXMT WC`, `WZ` and `WCZ` with no preceding `SETQ` wrote 0 to the flag or flags they name and left the other flag at its preset, from presets %11 and %00 of C and Z, whether the XMT flag was already set before the wait (2 clocks) or became set during the wait while the second command was queued behind the first (234 clocks) — `CONFIRMED`
*KB:* `language/pasm2/waitxmt.yaml` (`no_setq_behavior`, `flags_affected`, `description`); `language/pasm2/pollxmt.yaml` (the poll used as a premise); `architecture/event_system.yaml`
*Kind:* characterization (extends EF-020, which names a 14-instruction wait family that does not include `WAITXMT`)
*Relation to the documents:* silent for this instruction: `waitxmt.yaml` records "Not documented: what the WC, WZ or WCZ effect writes to C and Z when no SETQ precedes this instruction"; Parallax's documents state the result only for the SETQ timeout case. Agrees with the served sibling pages (`waitxfi.yaml`, `waitxro.yaml`, `waitatn.yaml` `no_setq_behavior`, citing EF-020).
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,875 bytes, SHA-256 `f6c68cc97008e5043d59effee7b6aeb06557683e90d7f908dbe52fc192fcbd3a`; no pins (streamer commands carry no pins or DACs); log `debug_261112-153332`, 2026-11-12.
*Coverage:* `WAITXMT` with WC, WZ and WCZ, from presets %CZ = 11 and 00, in two states: (0) XMT set before the wait (NCO one rollover per clock, `XINIT` 256 rollovers, `XCONT` 4 rollovers queued behind it, `WAITX #400`; wait 2 clocks) and (1) the XMT flag clear just before the wait (the same `XINIT` and `XCONT`, no `WAITX`; poll C = 0 and GETBRK XMT bit 0 before it; the wait returned after 234 clocks, so the flag came up during the wait; what brought it up is not shown). Each wait is preceded in the same run by `GETBRK WC`, whose XMT bit is 1 before every state-0 wait and 0 before every state-1 wait. **not tested:** presets %01 and %10; other streamer commands, modes or NCO rates; `WAITXMT` after other event sources; the XMT flag read after the wait; `SETQ`-armed waits other than as controls; hub-executed `WAITXMT`.
*Controls:* three POLLXMT premises held (state 0 C = 1 with GETBRK bit 1; state 1 C = 0 with bit 0; NCO stopped with a perpetual command buffered C = 0 with bit 0; PO:638-645, 664); with a `SETQ` and the event first the written flags read 0 from preset %11 in 4 clocks, and with the timeout first (NCO stopped, command buffered) 1 from preset %00 in 379 clocks (300..600) for all three forms (PO:646-663, 665); the in-run GETBRK XMT bit was 1 before every event-first wait (PO:666); the flag the effect does not name kept its preset in all 12 runs. Here `PO:N` is line N of the log.
*Support:* single-run, each cell run twice inside it in fresh cogs with C, Z and the XMT bit identical (repeat flag `$FFFF_FFFF` on every line; clocks are not compared); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation 6 of 6 cells CLEARED: WC wrote C = 0 and left Z at its preset, WZ wrote Z = 0 and left C, WCZ wrote both 0, from both presets and in both states · conformance not applicable (the documents are silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm W (worker `w_ent`, `arm_w`); log `debug_261112-153332`.
*Result:* e.g. state 0 WZ preset %11 `C, Z = $0000_0001 $0000_0000`, 2 clocks, GETBRK bit 1 (PO:675-677); state 1 WCZ preset %00 `0 0`, `$0000_00EA` clocks, bit 0 (PO:710-712); `VERDICT W WAITXMT WC, no SETQ, flag set before: CLEARED` (PO:674) and the five others (PO:682, 690, 698, 706, 714); `W POLLXMT premises ... -1 -1 -1`, `W SETQ controls ... -1 -1`, `W in-run control ... -1` (PO:664-666).

### EF-206 · In the CORDIC hub-operation arm, the Visit-1B build of the P-O program read hub-operation costs that differ from the Visit-1 build of the same program: five wait-position intervals 2 clocks less, the `WRLONG` and `WRBYTE` drain periods 14 against 15, and two drain/fill verdicts AS THE WAITX against NOT SEPARABLE — `CONFIRMED` (a regression mismatch against EF-182)
*KB:* `architecture/cordic.yaml`; `application-notes/p2an002-cordic-for-real-work.yaml`
*Kind:* regression (against EF-182; the mismatch starts an investigation and is not evidence that the silicon changed, §1.6.3)
*Relation to the documents:* silent: no document statement is involved; the baseline is EF-182. Agrees with EF-182 on the headline: the wait position lost nothing (6 of 6 UNDISTURBED in both builds) and `WAITX #40` lost results in both.
*Applicability:* Visit-1B build: Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 60,875 bytes, SHA-256 `f6c68cc97008e5043d59effee7b6aeb06557683e90d7f908dbe52fc192fcbd3a`; PNut-Term-TS v1.1.2; log `debug_261112-153332`. Visit-1 build (EF-182): `.bin` 58,800 bytes, SHA-256 `5587df9630480d78c6df582be0a07f3686abc7bab3245be130d4f53b1da64414`; PNut-Term-TS v1.1.1; log `debug_261112-134447`. The two builds differ, as printed, in `.bin` size (58,800 against 60,875), in the INIT line (`$0FA8 $0000_F1BC jump` against `$0FA8 $0000_FCAC jump`, a difference of `$AF0`; what the second value is, the log does not say), in the W cog image (123 longs against 130; the X, L, C, S and A images are equal in both) and in the hub address of every op-name string in the arm C block (`$478C`, `$4792`, `$479B`, `$47A4`, `$47AD`, `$47B6`, `$47BE`, `$47F0`, `$4843` against `$4804`, `$480A`, `$4813`, `$481C`, `$4825`, `$482E`, `$4836`, `$4868`, `$48BB`: each +`$78`, neighbour spacing unchanged). The loop code address and the address of the operand the hub operations access are not printed in either log.
*Coverage:* arm C `c_hubs`, the WAIT, DRAIN and FILL positions with the operations NOP, RDLONG, WRLONG, RDBYTE, WRBYTE, COGID, `SETQ`+RDLONG x4 and the WAITX rungs; the same line numbers (386-516) in both logs; each case twice in fresh cogs. Not changed between the builds: NOP, COGID, `WAITX #8`, `WAITX #40` and every WAITX rung; DRAIN COGID; every FILL row (NOP 16, RDLONG 24, WRLONG 16, RDBYTE 24, WRBYTE 16); the clean flags and read-back value lists; `hub op controls clean ... -1 -1 -1` (L491); `WAITX #40: LOST` (L492); `WAIT ... UNDISTURBED` x6 (L493-498); the other seven DRAIN/FILL verdict texts. **not tested:** any cause of the difference; a third build; the operand's address or hub slice; whether other differences between the two sources (the arm W and arm A code, the header) bear on it; hub-exec code. No mechanism, and no claim that the placement caused the difference, is made here.
*Controls:* `WAITX #40: LOST` and the six UNDISTURBED wait-position results in both builds; `hub op controls clean ... -1 -1 -1` in both; the rest of the P-O arms match their Visit-1 entries (arms X, L, S, the rest of C, and arm A timing, first reader).
*Support:* two single runs, one per build, each case twice inside the run; re-derived by a second reader 2026-11-12 (all 12 value rows of the table below)
*Verdicts:* execution completed · observation the values below differ between the builds · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm C `c_hubs`; logs `debug_261112-134447` (Visit 1) and `debug_261112-153332` (Visit 1B), lines 386-516 in both.
*Result:* wait-position op intervals (NOP, RDLONG, WRLONG, RDBYTE, WRBYTE, COGID, `SETQ`+RDLONG x4): Visit 1 `4, 14, 8, 14, 8, 6, 17`, Visit 1B `4, 12, 6, 12, 6, 6, 15` (L388-406); DRAIN mean period / largest stamp interval, Visit 1 then Visit 1B: RDLONG 16 / 18 then 16 / 16 (L418), WRLONG 15 / 16 then 14 / 16 (L421), RDBYTE 16 / 18 then 16 / 16 (L424), WRBYTE 15 / 16 then 14 / 16 (L427), COGID 14 / 16 then 14 / 16 (L430), NOP 8 / 8 in both (L415); verdicts: WRLONG DRAIN/FILL (L502) and WRBYTE DRAIN/FILL (L506) `NOT SEPARABLE FROM TIME, no WAITX rung has this period` in Visit 1 and `AS THE WAITX OF EQUAL PERIOD ... the rung case is 17` in Visit 1B, so the DRAIN/FILL count reads 7 of 9 AS THE WAITX with 2 NOT SEPARABLE in Visit 1 (EF-182) and 9 of 9 AS THE WAITX in Visit 1B.

### EF-207 · After a no-wait `RDFAST`, a `WRLONG` started 2 + 2k clocks later and followed at once by a `RDLONG` read-back of the same long was lost in exactly the alignments where a `RDLONG` at that distance is released (43, 54, 61, 64, 48, 32, 16 of 64 for k = 0..6), and landed in all 64 from k = 7 and, with a `NOP` following instead of the read-back, in all 64 at every k = 0..8 — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/rdfast.yaml`; `language/pasm2/wrlong.yaml`
*Kind:* boundary-map · erratum-reproduction
*Relation to the documents:* silent (the P2 Documentation restricts only FIFO reads after a no-wait `RDFAST`, SD:3041-3043; EF-084 Grounds); agrees with EF-084 (k = 0: 43 lost, 21 `(primer,new)`) and EF-086; extends EF-084 and EF-088 in k. Does not settle F-653.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 37,230 bytes, SHA-256 `70bfb4143ae0cf1ebc6ca1b53b8f594bcaf16844c4086166c4bf6ad02d9bfe7f`; log `debug_261112-153348`, 2026-11-12.
*Coverage:* `WRLONG $F0F0_0005` over `$0F0F_0004`, 64 (af, ar) cells x 4 fresh-cog reps per k, k = 0..8 (gaps 2..18), follower = a `RDLONG` of the same long (W1) or a `NOP` (W2); cog execution. W2 cannot separate "escaped" from "released then landed". **not tested:** a follower other than a `RDLONG` of the same long or a `NOP`; `WRBYTE`/`WRWORD`/`WMLONG` and block writes at k > 0; k > 8; the second start phase for k > 0.
*Controls:* EF-084 maps reproduced in the same run (arms 0A and 0B: C1, PS, C3, C4, T1 k = 0..8, T3, T4); rulers 19 of 19 as expected; cog and lock pools unchanged; canaries and image unchanged (the program's own flag); W1 map = the read map at each k.
*Support:* single-run, 4 fresh-cog repetitions per cell inside the run, all agreeing; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation W1 L cells equal the read's P cells at k = 0..6 (L353 .. L377 against L206 .. L236); W1 k7, k8: N 256 of 256 each (L381, L385); W2: D 256 of 256 at each k (L389 .. L421); where the write is not lost the read-back is released at k = 0..2 (R 21, 10, 3 per rep) and not from k = 3 · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` arms W1 and W2; log `debug_261112-153348`.
*Result:* W1 per rep L 43 54 61 64 48 32 16 0 0, R 21 10 3 0 0 0 0 0 0, N 0 0 0 0 16 32 48 64 64 (L1481-1497); W2 D 64 at each k (L1499-1507).

### EF-208 · After a no-wait `RDFAST`, a `RDLONG` started g clocks later was released in 43, 54, 58, 61, 63, 64, 56, 48, 40, 32, 24, 16, 8, 0 of 64 alignments at g = 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16: the released sets nest and shrink two alignment rows per two clocks from g = 8, the odd gaps 5 and 7 lie strictly between their neighbours, 9, 11, 13 and 15 lie at their mean, and none was released at 16 or 18 — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/rdfast.yaml`; `language/pasm2/rdlong.yaml`
*Kind:* boundary-map
*Relation to the documents:* agrees with EF-084 (k = 0..8 sweep) and EF-088 (16 clocks), and with the 16-clock rule as served (`silicon_errata.yaml:120` "fewer than 16 clocks later"; `KB:`); silent on the odd gaps and on the map of alignments.
*Applicability:* as EF-207 (`.bin` 37,230 bytes, SHA-256 `70bfb4143ae0cf1ebc6ca1b53b8f594bcaf16844c4086166c4bf6ad02d9bfe7f`, log `debug_261112-153348`).
*Coverage:* gaps 2 (no filler), 4..16 (`WAITX c_wx`, c_wx = g - 4), 16 and 18 also with 7 and 8 NOPs; 64 cells x 4 fresh-cog reps per gap; premise: the WAITX filler equals the NOP filler at every even gap 4..16 (7 comparisons, string for string). **not tested:** g = 3 (not constructible); gaps above 18 with other fillers; other primer phases (EF-209); hub execution; one board, 200 MHz.
*Controls:* NOP-for-RDFAST S 1024 / 256; PS; g16 S 256 / 256; EF-084 reproduced in the same run.
*Support:* single-run, 4 fresh-cog repetitions per cell inside the run, all agreeing; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation counts L1457-L1469, maps L272 .. L320, odd-gap nesting (g5 between g4 and g6, g7 between g6 and g8; g9, 11, 13, 15 exactly at the mean of their neighbours) · conformance agrees with the served 16-clock rule; no occurrence was observed at 16 or 18 in the tested configurations
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` arm D; log `debug_261112-153348`.
*Result:* per rep 54 58 61 63 64 56 48 40 32 24 16 8 0 (g4 .. g16, L273 .. L321); g2 43 (L207); S sets: g9 af2, g10 af2-3, ... g14 af2-7, g15 af0, af2-7 (L292 .. L316).

### EF-209 · Starting the no-wait `RDFAST` 3 clocks (`WAITX #1`) or 2 clocks (`NOP`) later against the primer rotates the release map by 3 or 2 in both af and ar: the 43-of-64 single-read map for both shims, and the 43-of-64 lost-write map for 3 clocks — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/rdfast.yaml`
*Kind:* characterization · boundary-map
*Relation to the documents:* silent on the start-phase dependence beyond SD:2999-3001 (one hub slice per clock), which the rotation fits.
*Applicability:* as EF-207 (`.bin` 37,230 bytes, SHA-256 `70bfb4143ae0cf1ebc6ca1b53b8f594bcaf16844c4086166c4bf6ad02d9bfe7f`, log `debug_261112-153348`).
*Coverage:* single read at gap 2 with a 3-clock shim (P1R, L344), `WRLONG` + `RDLONG` read-back at k0 with a 3-clock shim (P1W, L348), single read at gap 2 with a 2-clock `NOP` shim (L326); 64 cells x 4 reps. Only r = 3 fits P1R and P1W and only r = 2 fits the NOP shim, over r = 0..7. **not tested:** shims of 1 clock, 4 or more; other gaps with a shim; the 2-clock shim for the write; any shim for block reads.
*Controls:* P1C (shim + `NOP` for the `RDFAST`) S 256 / 256 (L339); the 0B T1 k0 reference (L206).
*Support:* single-run, 4 fresh-cog repetitions per cell inside the run; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation every row of L344 is the reference rotated by 3, L326 by 2, L348 = L344 with P to L and S to R · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` arm P; log `debug_261112-153348`.
*Result:* L344 `PPPPPPSS SPPPPPSS SSPPPPSS SSSPPPSS SSSSPPSS PPPPPPPP PPPPPPPP PPPPPPSP` (43 per rep); L326 `PPPPPSSS SPPPPSSS SSPPPSSS SSSPPSSS PPPPPPPP PPPPPPPP PPPPPSPP PPPPPSSP`.

### EF-210 · After a no-wait `RDFAST`, a `SETQ #7` block `RDLONG` started d = 4, 6, 7, 8 clocks later read the right block in none of 64 alignments, and from d = 9 read the right block exactly where the single read escapes (8, 16, ..., 56 of 64 at d = 9..15, all 64 at d = 16); every other alignment completed with long 0 the primer, longs 1-7 not written and cog registers changed (all and only the alignments with (ar - af) mod 4 = 0 at d >= 6; at d = 4 one of them, af1/ar5, and two with another residue read X) or did not finish within 1 ms — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/setq.yaml`; `language/pasm2/rdfast.yaml`
*Kind:* boundary-map · erratum-reproduction
*Relation to the documents:* silent against Parallax's documents: SD:3257 ("By preceding RDLONG with ... SETQ") gives no block timing after a no-wait `RDFAST`; agrees with EF-087 (d = 4: four cells; d = 16 clean) and extends it to d = 6..15.
*Applicability:* as EF-207 (`.bin` 37,230 bytes, SHA-256 `70bfb4143ae0cf1ebc6ca1b53b8f594bcaf16844c4086166c4bf6ad02d9bfe7f`, log `debug_261112-153348`).
*Coverage:* `SETQ #7` directly before the `RDLONG`, 64 cells x 2 fresh-cog reps per d, d = 4, 6..16 (d = 2 and 5 only via SETQ-first, EF-212); controls NOP, waiting form and 6 NOPs (d16). The single read escapes in 10, 3, 1, 0 cells at g = 4, 6, 7, 8; in the block run those cells read H (no DONE within 1 ms) or X, so the supported statement is "no right block in these cells", not "released there". The one printed X record (d4, af0/ar5): longs 0-2 right, long 3 a repeat of long 2, longs 4-7 unwritten; the other two X cells (af1/ar5, af1/ar6) were not printed. **not tested:** d = 3; 18 or more; hub execution; other block counts; a second start phase; whether H is a stall or a slow finish; the other six cog-register values in a P trial (one trial per run is printed).
*Controls:* NOP, waiting and 6-NOP all `.` 128 / 128, 0 registers, 0 LUT (L1272-L1284); the d4 positive control, 4 of 4 (af0/ar0 P, af0/ar4 P, af2/ar0 H, af1/ar3 H, as EF-087; L1549).
*Support:* single-run, 2 fresh-cog reps per cell inside the run, all agreeing; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation per rep non-`.` cells 64 64 64 64 56 48 40 32 24 16 8 0 (d4, 6, 7, 8, 9..16); P 15 16 16 16 14 12 10 8 6 4 2 0, X 3 at d4 and none after, H the rest (L1551-L1573); cog registers changed in 36 32 32 32 28 24 20 16 12 8 4 0 trials, `LUT changed in 0`; first trial: `$000` was `$FB9D_D485`, now `$0000_0060` · conformance not applicable (silent against the documents); no anomaly observed at d = 16 in the tested configurations
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` arm B; log `debug_261112-153348`.
*Result:* L1288 (d4: `PHHHPXHH HPHHHXXH ...`), L1294, L1309; X record L1290 (`$5A5A_0105 $5A5A_0106 $5A5A_0107 $5A5A_0107` then four seeds; printed once per run).

### EF-211 · A waiting `WRFAST` + `WFLONG`, `LOCKNEW`, `LOCKRET`, `LOCKTRY`, `LOCKREL` (by the holder), `COGINIT` of a free cog and `COGSTOP` of a started victim, issued 2 or 4..16 clocks after a no-wait `RDFAST`, showed no release in 224 trials per follower variant (11 of the 13 variants; for the `NOP`-follower form F2 of `LOCKRET` and of `COGSTOP` a clean map cannot separate "escaped" from "released and done later"), and the waiting `RDFAST` form likewise showed none — `NOT-OBSERVED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/rdfast.yaml`; `language/pasm2/wrfast.yaml`; `language/pasm2/locknew.yaml`; `language/pasm2/lockret.yaml`; `language/pasm2/locktry.yaml`; `language/pasm2/lockrel.yaml`; `language/pasm2/coginit.yaml`; `language/pasm2/cogstop.yaml`
*Kind:* characterization
*Relation to the documents:* silent for these followers (SD:3041 implies the waiting form is clean).
*Applicability:* as EF-207 (`.bin` 37,230 bytes, SHA-256 `70bfb4143ae0cf1ebc6ca1b53b8f594bcaf16844c4086166c4bf6ad02d9bfe7f`, log `debug_261112-153348`).
*Coverage:* 13 follower variants: `WRFAST` (one form) and each of `LOCKNEW`, `LOCKRET`, `LOCKTRY`, `LOCKREL`, `COGINIT`, `COGSTOP` as F1 (a `RDLONG` follows it) and F2 (a `NOP` follows it); each with a NOP-for-RDFAST control run and a waiting-form run; gaps 2, 4..16; 8 af cells, 2 fresh-cog reps = 16 trials per gap, 224 per variant; 13 x 16 = 208 runs, 3,328 trials. No `ar` was swept: the `LOCK*` and `COGSTOP` followers take no address operand and F1's follow-read is at table slot 0; `WRFAST` (the window address) and `COGINIT` (the image address) carry one fixed address each. **not tested:** other `ar`; other followers (`WMLONG`, `SETQ` block writes, a no-wait `WRFAST`); `LOCKNEW` without `WC`; `COGINIT` of a cog-image variant; hub execution; a follower after a released write; no in-arm positive control exists for any follower (nothing was released). For F2 of `LOCKRET` and `COGSTOP` the program's own note (L1523, L1548) says a `.` is NOT SEPARABLE.
*Controls:* the NOP control and the waiting run of each variant read `.` 16 / 16 (13 `CONTROL ... as expected` lines among the 62); the `RDLONG` single read in the same run (arm D) releases alignments at ar 0 at the gaps from 2 to 15 (L206, L272 .. L316), so a release of that kind would show in those cells for a `RDLONG`.
*Support:* single-run, 2 fresh-cog reps per cell inside the run; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation all 208 maps `........`, 0 not finished, 0 premise failures, 0 mixed cells, 0 cogs left; no occurrence was observed in the tested configurations · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` arm F; log `debug_261112-153348`.
*Result:* the 208 all-dot maps (`grep` count), the WRFAST rows from L427, the follower lines L1508-L1548 (14 zeros per follower line).

### EF-212 · A `SETQ #7` placed before a `NOP`, before `NOP` + `WAITX #1`, or before a no-wait `RDFAST` + `WAITX #12` did not make the following `RDLONG` a block read (one long read, q in 128 of 128 trials each), and with the `SETQ` before a no-wait `RDFAST` at 2, 4 and 5 clocks the cells equal the NOP-shim single read's released (P) and escaped (q) sets cell for cell, with no cog register changed — `CONFIRMED`
*KB:* `language/pasm2/setq.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/concepts/special_registers.yaml`; `language/pasm2/rdlong.yaml`
*Kind:* characterization
*Relation to the documents:* silent on a `SETQ` separated from its `RDLONG` (SD:3257 "By preceding RDLONG with ... SETQ"); in tension with the broad reading of SD:1181 ("The value written to the Q register by SETQ/SETQ2 will persist until any of these events occur": `RDFAST`, `WAITX`, `NOP` are not listed). The measurement is of the block transfer, not of the Q value itself (MUXQ readback was not measured).
*Applicability:* as EF-207 (`.bin` 37,230 bytes, SHA-256 `70bfb4143ae0cf1ebc6ca1b53b8f594bcaf16844c4086166c4bf6ad02d9bfe7f`, log `debug_261112-153348`).
*Coverage:* d = 2, 4, 5 (`SETQ`, `RDFAST`, 0 or 1 `WAITX`); controls at one `NOP`, `NOP` + `WAITX #1`, and the 16-clock case; 64 cells x 2 reps. "No cog register changed" is the discriminator that the P cells are released single reads: arm B's P trials changed registers in a number of trials equal to the P trial count (not paired trial by trial), so the discriminator is read after the fact, and it is the only evidence for the case where Q would be lost only when the `RDFAST` releases the read. **not tested:** `SETQ2` first; Q across other instructions (an `ALTD` between the `SETQ` and the transfer still gives a block transfer, EF-067; an ALTx, AUGS or AUGD between was not run here); whether Q's value, as opposed to its block use, persists; larger separations.
*Controls:* NOP-shim single reads at gaps 2, 4, 5 (L326, L330, L334) are the three maps cell for cell.
*Support:* single-run, 2 fresh-cog reps per cell inside the run; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation q 128 / 128 x 3 (L1348, L1352, L1356); d2 P 43 q 21 (L1360), d4 P 54 q 10 (L1364), d5 P 58 q 6 (L1368) per rep, cog registers changed 0, LUT 0 · conformance not applicable (silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` arm B SETQ-first controls and cells; log `debug_261112-153348`.
*Result:* L1348, L1352, L1356, L1360, L1364, L1368 (L1574-L1585 verdicts).

### EF-213 · After a no-wait `RDFAST`, a `SETQ2 #7` block `RDLONG` to LUT `$100` started d = 4..15 clocks later was classified as the right block with intact guards in no cell where the single read at that distance is released, and every such cell read X (54, 61, 63, 64, 56, 48, 40, 32, 24, 16, 8 of 64 at d = 4, 6, 7, 8, 9..15, plus 10, 3 and 1 further cells at d = 4, 6, 7 where the single read escapes); X is the classifier's reading for a block that is not the right block with intact guards, and the destination and the guards are not printed — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml`; `language/pasm2/setq2.yaml`; `language/pasm2/rdfast.yaml`
*Kind:* characterization
*Relation to the documents:* silent: no source gives a `SETQ2` block read after a no-wait `RDFAST`.
*Applicability:* as EF-207 (`.bin` 37,230 bytes, SHA-256 `70bfb4143ae0cf1ebc6ca1b53b8f594bcaf16844c4086166c4bf6ad02d9bfe7f`, log `debug_261112-153348`).
*Coverage:* d = 4, 6..16, 64 cells x 2 fresh-cog reps; X cells per rep 64 at d4, 6, 7, 8 and 56, 48, 40, 32, 24, 16, 8 at d9..d15 (the single read's released counts, plus 10, 3, 1 at d4, 6, 7); the cells where the single read escapes read `.` (the right block) from d = 9, and all 64 at d16; cog registers changed 0 in every run, no trial unfinished. X includes a right destination with a moved guard long, so "the right block was not read" is not claimed. **not tested / not printed:** the destination's contents; the guard longs; which LUT addresses changed besides the first (the LUT changed in as many trials as read X, the first changed address `$000` holding a block-source long); `SETQ2` first; hub execution.
*Controls:* the NOP and the waiting form: `.` 128 / 128, 0 registers, 0 LUT (L1373, L1378); d16 and the waiting form clean.
*Support:* single-run, 2 fresh-cog reps per cell inside the run; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation X 64 per rep at d4..d8 and 56 .. 8 at d9..d15, no D, P, q or H; `.` in no X cell · conformance not applicable (silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2` arm Q; log `debug_261112-153348`.
*Result:* L1383, L1389, L1395, L1401, L1407 .. L1443 (X counts per run), L1448 (d16 clean), L1587-L1609 (verdicts).

### EF-214 · A pending `AUGS` and a pending `AUGD` queued in a running cog or a stopped cog are not seen by the new program after a `COGINIT` with D[5] = 0 or D[5] = 1: its first immediate S (AUGS) and first immediate D (AUGD) read unaugmented, as in a never-used cog; after a cog's own `COGINIT` neither augmentation was seen, and the cause is not separable — `CONFIRMED`
*KB:* `architecture/cog_state.yaml` (`pending_augs.coginit`, `pending_augd.coginit`, lines 130-134 and 149-153); `language/pasm2/augs.yaml`; `language/pasm2/augd.yaml`; `language/pasm2/coginit.yaml`
*Kind:* characterization
*Relation to the documents:* silent on `COGSTOP` and `COGINIT`. The PASM2 manual says `AUGS` / `AUGD` augment the next occurrence of an immediate S / D (`pasm2-manual-text.txt:5770`, `:5773`), that the augmentation "occurs in the instruction pipeline only; code is not altered, value does not persist", and that "SETQ / SETQ2 does not affect AUGS (AUGD)" (`pasm2-manual-text.txt:1442-1446`, `:1469-1473`), so the `SETQ` in the self-restart sequence is documented as transparent to a pending augmentation; the Silicon Doc treats an intervening `ALTx` between `AUGS` and its target (`silicon-doc-text.txt:123-133`) and lists "AUGS must not be executing or waiting for a S/# instruction" among the interrupt-branch conditions (`:2350-2351`, which is not a statement about `COGINIT`); searched `silicon-doc-text.txt` for AUGS / AUGD and `pasm2-manual-text.txt` COGINIT (`:1883-1911`): no statement about a pending augmentation at `COGSTOP` or `COGINIT`. Served cells say "Not documented" (`cog_state.yaml:131-132`, `:150-151`).
*Applicability:* Rev C P2, one board, bare P2 Edge, nothing attached, pins P0..P2 and P32..P34 driven by the rig, 200 MHz (20 MHz crystal); `pnut-ts` v1.55.10 `-d` (a v1.55.12 build of the same source is byte-identical); `.bin` 27,917 bytes, SHA-256 `557dc6a20ba8c617517196b2f57be1c7af8bc558404fd139059e3c19ba8bb693`, built from commit `0550d36a` (the log carries the size only; the hash is that of `tests/test-evidence-trust-pk-cog-lifecycle.bin`); board power-cycled before the load and P-K loaded alone (the operator's run; the log prints only a conditional note); log `debug_261112-213740`, 2026-11-12 21:37; test cog 6, never-used baselines cogs 7 and 5.
*Coverage:* `AUGS #$B4B_4A00` (queues bits 31:9) or `AUGD #$787_8600` held in a loop of register-only instructions (ADD, WRLONG, POLLATN, an indirect JMP), 100 us before the restart; restarted by cog 0 (RUN: `COGINIT` of the running cog; STOP: `COGSTOP` then `COGINIT`) with D[5] = 0 (load) and D[5] = 1 (start at S = 0, no load); the cog itself (`AUGx; SETQ; COGINIT id,img`) in both modes; two repeats per cell. Self-restart cells (AUGS and AUGD alike): no augmentation seen after a self `COGINIT`, cause not separable: the sequence holds no point at which a pending augmentation could be shown at the `COGINIT`, so a start that clears it cannot be told from the `COGINIT` instruction taking it. **not tested:** the twice-stopped and no-`SETQ` restarts for AUG; a pending AUGx across other instruction types; which of `COGSTOP` and `COGINIT` removes it (RUN and STOP both read cleared); AUGS / AUGD pending in hub execution; other cogs; pending ALT (not measurable by this rig).
*Controls:* the plain jump reads the augmentation: AUGS `$0B4B_4AFF`, AUGD `$0787_86A5` in 4 of 4 control rows each (L94-95, L190-191; L102-103, L198-199), so the loop leaves the augmentation pending; the loop's beat moves in every RUN and STOP row (`$0520` to `$0625` in 20 us), so the augmentation was queued while the loop ran; never-used cogs read `$FF` and `$A5`, and the dirty values equal neither; the EF-113 gate passed (L222).
*Support:* single-run, 2 repeats per cell; re-derived by a second reader 2026-11-12. The rig prints `NOT KEPT` for the AUGS self cells (L306, L449) and `CLEARED` for the AUGD self cells (L309, L452) from the same construction and the same readings: a labelling difference of the rig (its rewrite names AUGS only), not a difference in the data; both are recorded here as one reading.
*Verdicts:* execution completed · observation CLEARED (RUN, STOP) in 8 of 8 cells (AUGS and AUGD x running and stopped x load and no load); self: no augmentation seen in 4 of 4 runs per variant (AUGS and AUGD alike), cause not separable · conformance not applicable (no documented claim)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-213740`, L94-109, L190-205, L304-309, L447-452.
*Result:* `VERDICT F03 pending AUGS running load (D[5]=0): CLEARED, the never-used cogs' value $0000_00FF` (and stopped, and running / stopped no load); `VERDICT F03 pending AUGD running load (D[5]=0): CLEARED, the never-used cogs' value $0000_00A5`; the self lines as printed: AUGS `NOT KEPT: cleared at the start or taken by the COGINIT, not told apart $0000_00FF`, AUGD `CLEARED`; raw L94 skm `$0B4B_4AFF`, L96 skm `$0000_00FF`, L102 augd `$0787_86A5`, L104 augd `$0000_00A5`.

### EF-215 · After `COGINIT` with D[5] = 0 (a load) of a running cog, a stopped cog, a twice-stopped cog, the cog itself and a running cog with no `SETQ`, the Goertzel accumulators keep their running totals (20 of 20 restart rows) — `CONFIRMED`
*KB:* `architecture/cog_state.yaml` (`goertzel_accumulators.coginit`, lines 398-403, and `ended_by` line 397); `language/pasm2/getxacc.yaml`; `architecture/streamer/dds-goertzel.yaml`
*Kind:* characterization (extends EF-148 from D[5] = 1 to D[5] = 0; the idle-streamer no-clear is EF-069 / EF-056 / EF-190)
*Relation to the documents:* the accumulator-clearing part contradicts `silicon-doc-text.txt:1604` and CSV:289 ("clear accumulators") for the idle streamer, as EF-069 already records; silent on `COGINIT` (`cog_state.yaml:399-403`). The nearest served neighbour is `goertzel_accumulators.coginit.free_cog`, which records EF-056 (a fresh cog's first read equalled the previous cog's last across `COGINIT`).
*Applicability:* as EF-214.
*Coverage:* SINC1 DDS/Goertzel, P0 driven high, base+0 summed, sine / cosine bytes `$10` / `$20`; one priming burst of 64 clocks (read, not used), then reads c0, c1, c2 around two equal 64-clock bursts, a third 128-clock burst left unread; the restarted reader reads the accumulators first thing; RUN, STOP, STOP2, SELF, NSQ with D[5] = 0, sub-variants 0 and 1, 2 repeats: 20 restart rows, each reading c2 + 2 (c2 - c1), beside 4 plain-jump control rows (24 PAS rows in the mode, the 4 control rows restart nothing). The same 20 of 20 hold for D[5] = 1 in the same run (a second observation of EF-148; EF-148's "24 of 24" counted its control rows too). Across the program: the priming read of each row = the previous row's reader total + `$800` (X) / `$400` (Y) in 47 of 47 consecutive pairs, over about 70 other runs, all in cog 6. **not tested:** a different cog (every command ran in cog 6, so a per-cog accumulator cannot be told from a hub-wide one; never-used cogs 7 and 5 read 0 before any Goertzel use); a non-idle streamer at the `COGINIT`; SINC2; XZERO; the 63-term first burst is EF-070's, seen once at L30-31 and not claimed.
*Controls:* plain jump (4 rows) reads KEPT; the model line reads RUNNING TOTALS (c2 - c1 = c1 - c0 = `$800`, Y `$400`) in both modes; the priming burst gives every measured burst a predecessor; both baselines read 0 (L28-29).
*Support:* single-run, 20 restart rows per mode; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation RUNNING TOTALS, KEPT · conformance violates the documented "clear accumulators" for the idle streamer (known, EF-069)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-213740`, L30-77 (rows and priming lines), L310-321.
*Result:* `VERDICT F03 Goertzel X model load (D[5]=0): RUNNING TOTALS: a read does not clear them, against CSV:289`; `... Goertzel X (cosine) running load (D[5]=0): KEPT, the value set before the COGINIT $0000_77E0`; row 1 (L30-31): priming X `$0000_07E0` / Y `$0000_03F0`, c0x `$0000_07E0`, c1x `$0000_0FE0`, c2x `$0000_17E0`, reader X `$0000_27E0`; Y `$03F0 $07F0 $0BF0`, `$13F0`.

### EF-216 · A PAT flag raised by a pin transition into a `SETPAT` match (the pin then driven away) and an XMT flag raised by a queued `XCONT` taking over behind a 256-rollover `XINIT` are both still set after a `COGINIT` of a running cog, of a stopped cog and of the cog itself, with D[5] = 0 and with D[5] = 1 (12 of 12 restart rows each) — `CONFIRMED`
*KB:* `architecture/event_system.yaml` (rows 8 and 10, lines 120-134, and the cog-start note lines 77-78); `architecture/cog_state.yaml` (`event_flags.coginit`, lines 196-200); `language/pasm2/setpat.yaml`; `language/pasm2/pollpat.yaml`; `language/pasm2/pollxmt.yaml`; `language/pasm2/xcont.yaml`
*Kind:* characterization (completes EF-149's flag list: PAT and XMT were its `not tested`)
*Relation to the documents:* silent. Only INT, XRL, ATN and QMT carry "Cleared on cog start" (`silicon-doc-text.txt:2129`, `:2195`, `:2202`, `:2209`); the PAT and XMT descriptions (`:2155-2162`, `:2172-2176`) have no cog-start statement (searched `Cleared on` in the Silicon Doc); served rows say "Not documented" (`event_system.yaml:124`, `:134`). The set-ups follow EF-193 (a false-to-true change raises PAT) and EF-196 (a queued `XCONT` taking over raises XMT).
*Applicability:* as EF-214.
*Coverage:* the two flags are two readings of one record, each with its own route and gates.
 PAT: P0 held low by cog 0; `SETPAT` mask = match = P0 with C = 0, Z = 1; cog 0 drives P0 high, then low, and holds it low through the restart (pin word `%010` in 16 of 16 event rows), so the match is gone at the restart; proved set by `GETBRK WC` bit 8 after the set-up and before the hold (word `$0800_FFFF`, bits 8, 10, 11 set, in 16 of 16 event rows); 12 restart rows read it set.
 XMT: `SETXFRQ $8000_0000`, `XINIT $4000_0100` (256 rollovers), `XCONT $4000_0004` queued, `WAITX #400` (past the take-over, first seen at 270 clocks in EF-196, and the end); proved set by `GETBRK WC` bits 10 and 11 in the same word; 12 restart rows read it set.
 Common: JMP (control), RUN, STOP, SELF; D[5] = 0 and 1; 2 repeats: 12 restart rows per flag (6 cells each). Same rows for the other 14 flags (EF-149; XFI and XRO now by the `XINIT 256` + `XCONT 4` route, 12 of 12 restart rows each, still KEPT: a second observation by a new route of EF-149's XFI and XRO, which it does not supersede and to which it adds no wider claim). **not tested:** STOP2 and NSQ for the event variant; a match still true at the restart (the rig removes it deliberately); a `SETPAT` mask or mode other than `INA ==`; other XMT routes (EF-196 lists them); restart delays other than 100 us; whether the start resets the SETPAT or NCO configuration to a state that raises the flag only when the pin or streamer is in the event state (V_NONE excludes it for its own state only); other cogs.
*Controls:* pass 1 of the plain jump reads all 16 flags set (`$0000_FFFF`, 4 of 4 rows); pass 2, about 5 ms later, reads PAT and XMT clear (`$0000_000E`, 4 of 4): not set again by a sensor; pin premise `%010` and ISR count 1 in 16 of 16 event rows; set-up check `$0800_FFFF` in 16 of 16; V_NONE (the same start, nothing set) reads `$0000_0000` in 12 of 12 rows; the four documented flags read CLEARED for STOP in both modes.
*Support:* single-run, 2 repeats per cell, identical in all 12 restart rows per flag; re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation KEPT (PAT 12 of 12, XMT 12 of 12) · conformance not applicable (no documented claim)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-213740`, L110-125, L206-221 (rows), L509-615 (verdicts and MAP lines).
*Result:* restart rows event word `$0000_1FFE` (12 of 12; Visit 1 `$0000_1AFE`); JMP pass 1 `$0000_FFFF`, pass 2 `$0000_000E`; `VERDICT F04 PAT running load (D[5]=0): KEPT, the value set before the COGINIT bit 1`; `VERDICT F04 XMT running load (D[5]=0): KEPT, the value set before the COGINIT bit 1` (and the same for stopped, itself, no load); `MAP F04 running load (D[5]=0) ... 2 15 15 15 1 1 1 1 1 1 1 1 1 2 2 2`.

### EF-217 · The target cog's first `GETCT` followed the start of a `COGINIT` by 537 + ((4 - k) mod 8) clocks (537 to 544) when it loads 504 longs from hub (D[5] = 0) and by 30 + ((4 - k) mod 8) clocks (30 to 37) when it starts at a hub address with D[5] = 1, k being the launcher's `WAITX k` count before its `COGINIT` (k = 0..7); the four launches of a phase are equal and the load form is 507 clocks longer than the hub form at every k — `CONFIRMED`
*KB:* `language/pasm2/coginit.yaml` (`target_start_time`, line 24); `language/spin2/methods/coginit.yaml` (line 131)
*Kind:* characterization
*Relation to the documents:* silent. CSV:258 gives the issuing cog's `COGINIT` cost ("2...9, +2 if result"); the PASM2 manual (`pasm2-manual-text.txt:1883-1911`) and the Silicon Doc (`silicon-doc-text.txt:366-418`) give no clock count for the target's start; served pages say "Not documented" (`coginit.yaml:24`, `methods/coginit.yaml:131`).
*Applicability:* as EF-214; images at hub `$25D8` (load) and `$25F4` (hub target), within-image hub phase `$28` / `$04` mod 64 re-derived from the log. Launcher: the lowest free cog (`COGEXEC_NEW`; not printed, probably cog 1).
*Coverage:* launcher: `RDLONG` (fixes its hub place), `WAITX k` for k = 0..7, `GETCT`, `SETQ`, `COGINIT`; target cog 6, first instruction `GETCT`, then writes the value and its mark and stops itself; 4 launches per phase, 8 phases = 32 per form; reported clocks = (t1 - t0) minus the measured GETCT-SETQ-GETCT ruler (4). Load form: 541, 540, 539, 538, 537, 544, 543, 542 for k = 0..7 (L639); hub form: 34, 33, 32, 31, 30, 37, 36, 35 (L647). The load is the full cog image `$000..$1F7`, 504 longs, including whatever hub bytes follow the target image. No cause is stated for the shape. **not tested:** the no-load start at cog `$000` (a launch never reported; see below); other target or launcher cogs (hub-slot distance), other S alignments of the images, an S in LUT, a pair start, WC, a load other than 504 longs, other clocks.
 Disclosure: in the same launcher run the no-load cog `$000` form (L641-644) executed code other than the target's. Of its 32 launches 5 never reported, 20 read an implausible t1 - t0 near -5.05e8 with a constant first long, 6 carried the hub target's mark `$7A6E_0002`, and one carried the mark `$0000_0001` (phase 2, launch 1). The pad longs `trec[8..10]` read `$0000_0000 $0000_0000 $AD60_2607` (L635-636) instead of the untouched `$5E5E_5E5E`: `$AD60_2607` decodes (CSV:271, file line; instruction-table row 247) as `IF_Z LOCKREL 19`, the word at cog register 21 of the lock worker's `l_ent` (`l_num` at register 19) when that code runs at cog registers 14 onward, the place the load image gives it; the worker's `wrlong #1, ptra[LR_READY]` accounts for the mark `$0000_0001`. That form is a NO READING and is excluded; how control reached `l_ent` is not established. The load and hub forms stand because: their marks are the target's own in 64 of 64 launches (32 `$7A6E_0001`, 32 `$7A6E_0002`, L638, L646), none of the foreign signatures above occurs in them, and nothing hung; each phase has zero spread over its four launches; the forms ran in the order load, cog `$000`, hub, so the cog `$000` form cannot have affected the load form; every load launch rewrites cog RAM `$000..$1F7` from hub, so nothing from an earlier launch is in place when the target starts; the hub form executes at hub `$25F4` and uses only PA, PB and PTRA, no cog-RAM word the cog `$000` form could have changed. Nothing is claimed about a cog `$000` start.
*Controls:* GETCT pair = 2 (EF-117), GETCT-SETQ-GETCT = 4 = pair + 2 (CSV:337) (L633); marks equal the target's in 32 of 32 launches per form; no launch hung; four launches equal in all 8 phases of each form; values positive; the images' hub phase within the image checked by the program before the run.
*Support:* single-run, 4 launches x 8 phases per form; the raw t1 - t0 values equal Visit 1's exactly (a different binary); re-derived by a second reader 2026-11-12
*Verdicts:* execution completed · observation load 537 + ((4 - k) mod 8), hub 30 + ((4 - k) mod 8) · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-213740`, L633-640, L645-648 (the cog `$000` form L641-644, disclosed above).
*Result:* `VERDICT F21 load: RANGE across the eight phases, clocks lo hi 537 544`; `VERDICT F21 no load, hub: RANGE across the eight phases, clocks lo hi 30 37`; `MAP F21 load clocks per phase 0..7 ... 541 540 539 538 537 544 543 542`; hub `34 33 32 31 30 37 36 35`; rulers `$0000_0002 $0000_0004`.

### EF-218 · After `COGSTOP` of a lock-holding cog by another cog, after `COGINIT` of it by another cog, and when it stops itself, the lock number is still allocated when the pool is counted at once after the step (6 of 6 runs; the census stays one short) and the hold is released (the `LOCKREL` query reads not taken and another cog's `LOCKTRY` succeeds) — `CONFIRMED`
*KB:* `architecture/locks.yaml` (`allocation.note`, line 64); `architecture/cog_state.yaml` (`held_lock`, lines 232-243); `language/spin2/methods/cogstop.yaml` (lines 75-76, 102, 107); `language/pasm2/cogstop.yaml`; `language/pasm2/lockret.yaml`
*Kind:* characterization · conformance (the hold)
*Relation to the documents:* the hold agrees with `silicon-doc-text.txt:3688` and `:3698` ("implicitly released if the cog ... is stopped (COGSTOP) or restarted (COGINIT)"). The allocation: the documents name LOCKRET as the way to return a lock (`:3674`, `:3686`) and say nothing of COGSTOP or COGINIT returning the number (searched the Silicon Doc LOCKS section `:3673-3700`); `locks.yaml:64` says "Not documented". Served `cogstop.yaml:75-76` already states it as fact and goes beyond this measurement: see Coverage.
*Applicability:* as EF-214; worker in cog 1.
*Coverage:* a worker (loaded with `COGINIT`, `l_ent`) takes a lock with `LOCKNEW` (always lock 0, 15 free) and holds it with `LOCKTRY`; steps: `COGSTOP` by cog 0, `COGINIT` of the worker with an idle image by cog 0, the worker `COGSTOP`s itself; each twice. The window is the census taken at once after the step (COGSTOP: straight after the `cogstop`; COGINIT: after the idle image reports; self-stop: after `cogchk` drops); the rig then returns the number itself. **not tested:** a later return of the number (after milliseconds or after other cogs' activity); a `LOCKNEW` after the step handing the number out again; a lock allocated but not held at the stop; several locks; a cog that did not allocate the lock; `COGSTOP` of a cog holding two locks; a restart of the cog by itself (the self step is a stop); other lock numbers; the lock-pool state after a reset. The served "permanently ... until reset" and "sixteen leaks" go beyond this test.
*Controls:* pool whole before F22 (L616 `$F / $7FFF`); the returned-lock control (a worker `LOCKRET`s before stopping): lock 0 back in the census, 2 of 2 runs (L617-619); the per-run no-stop control: `LOCKREL` query taken (C 1), owner = the worker (cog 1), cog 0's `LOCKTRY` fails, census 14 = n0 - 1 without bit 0: 6 of 6 runs; the two runs of a step agree; cog 0's `LOCKTRY` after the step succeeds (try1 = 1), as KEPT and RELEASED together require.
*Support:* single-run, 2 runs per step; re-derived by a second reader 2026-11-12. Census sequence (L26, L616, L632, L649, L656): `$F/$7FFF` at the start, before F22 and between F22 and F21; `$9/$7FC0` after F21 (locks 0..5 allocated); `$F/$7FFF` at the end after the rig returned six. F22 left nothing: the six-lock leak of Visit 1 (RESULTS.md held table, P-K F22 row, "cause unexplained") belongs to F21, the stage that ran with F21's cog `$000` form in it, where foreign lock-worker code ran (EF-217); the attribution to that form rests on the pad longs and marks, not on a per-form census (none was taken). In Visit 1 F21 ran before F22, which is why F22's first control found locks 0..5 gone.
*Verdicts:* execution completed · observation lock number KEPT allocated at the census, hold RELEASED, in 6 of 6 runs · conformance satisfies for the hold (SD:3688, :3698); allocation: documents silent
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pk-cog-lifecycle.spin2`; log `debug_261112-213740`, L616-632.
*Result:* `VERDICT F22 lock number COGSTOP by cog 0: KEPT allocated: the census stays one short`; `VERDICT F22 hold COGSTOP by cog 0: RELEASED, as SD:3688 and :3698 say` (and the same for `COGINIT of the running cog by cog 0` and `the cog stops itself`); raw `RAW F22 ... lock 0 ... n1 14 m1 $7FFE q1C 0 q1own 1 try1 1 n2 14 m2 $7FFE`.

## 2026-11 evidence-trust campaign — Visit 2 and Visit 3 (silicon, 2026-11-13)

Campaign [2026-11 — evidence trust](campaigns/2026-11-evidence-trust/README.md); the per-program list, the items still held and the unexplained observations are in its [RESULTS.md](campaigns/2026-11-evidence-trust/RESULTS.md) ("Visit 2" and "Visit 3"). Visit 2 was five RAM loads on 2026-11-13 between 10:29 and 10:31, in this order: P-E (`debug_261113-102905`), P-F (`-102916`), P-M (`-102930`), P-N (`-102946`) and P-G's V2 program (`-103048`); Visit 3 was P-G's V3 program (`-103309`), 2 min 21 s later, with jumpers P0→P2 and P1→P3 fitted. Same board and clock as Visits 1 and 1B: Rev C P2 Edge, bare unless stated, 200 MHz from the 20 MHz crystal (`_clkfreq 200_000_000`), `pnut-ts` v1.55.12 `-d` (the logs carry the `.bin` size and modification time, not a hash; the SHA-256 in each entry is the container `tests/*.bin`'s, equal to a fresh rebuild). Programs are under `campaigns/2026-11-evidence-trust/tests/`. No power-cycle between the loads; every program writes its own configuration before reading. Every entry was derived from the raw log by a first reader and re-derived by a second reader on 2026-11-13, whose wording corrections it carries; the two reads (`pe-`, `pf-`, `pn-`, `pm-`, `pg-` `analysis.md` and `second-read.md`) are in `engineering/analysis/2026-11-13-evidence-trust-v2-results/`. Filed here: P-E EF-219 .. EF-221, P-F EF-222 .. EF-224, P-N EF-225 .. EF-228, P-M EF-229 .. EF-235, P-G EF-236 .. EF-240. Not filed: the P-M M4 mode arms and the M4R / DOC cells (held for a re-run), P-N readings at taps above 7 (NO PREDICTION by design), and P-G's bit-time readings (held for a re-run). `SD:` is `silicon-doc-text.txt`, `HM:` is `p2-hardware-manual-text.txt`, `CSV:` is the instruction table's file line, `S:` the program's source line, `L` a log line.

### EF-219 · In the DAC smart-pin modes `%00010` (pseudo-random dither) and `%00011` (PWM dither), raising `OUT` with `TT` = `%00` shows no ADC on either observable: the pin's read state is 0 in every sample and `RQPIN` returns 0 for each completed sample period read, exactly as with `OUT` low, while the ADC on the same pin left undriven reads about half scale; with `TT` = `%01` raising `OUT` runs the ADC on both observables; the same on P4 and on P2 — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml` (E6, lines 103-116); `architecture/smart_pins.yaml` (lines 26, 377, 413-416); `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml` (lines 45-47, 58, 101, 175, 185); `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` (lines 48-50, 61, 109, 200); `language/spin2/methods/wrpin.yaml` (lines 61-66, 146-151)
*Kind:* erratum-reproduction · boundary-map (E6's region widened from `%00001` to `%00010` and `%00011`, in two four-pin groups) · conformance
*Relation to the documents:* contradicts, at `TT` = `%00` (below) · documents-conflict: `silicon-doc-text.txt:3800` "OUT enables ADC" against `p2-hardware-manual-text.txt:905` "OUT enables DAC" (this run reads the ADC half only).
- `silicon-doc-text.txt:3799-3800`: "for DAC smart pin modes (%SSSSS = %00001..%00011): 0x = OUT enables ADC in DAC_MODE". `TT` = `%00` is a `0x` form.
- `silicon-doc-text.txt:3944`, `:3961` and `p2-hardware-manual-text.txt:1086`, `:1096`: "If OUT is high, the ADC will be enabled and RDPIN/RQPIN can be used to retrieve the 16-bit ADC accumulation from the last sample period".
It agrees at `TT` = `%01`. The documents conflict with each other: `p2-hardware-manual-text.txt:904-906` gives the same row as "0x | OUT enables DAC in DAC_MODE" (DAC, not ADC). Search record: VO-J-080 (`VERIFICATION-OPPORTUNITIES.md:125`).
*Applicability:* Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers, 200 MHz (20 MHz crystal); DAC words with `P_DAC_990R_3V` (M = `%1_0100_0000_0000`), control U `P_ADC_1X`; VIO of P0..P7 is what the Edge board supplies and was not measured; `pnut-ts` v1.55.12 `-d`; `.bin` 22,238 bytes, SHA-256 `9e69d041c0e08df9a923752ec140906044b2b787e5ba19d1f3d14ceb1d70575a`, built from commit `afb8d9a5` (the log carries the size and mtime only; the hash is the container file's, equal to a fresh rebuild); loaded to RAM as load 1 of 5 in Visit 2, no power-cycle before it (operator); log `debug_261113-102905`, 2026-11-13 10:29; pins P2..P5 only (P4 and P2 under test, P5 and P3 the observers, `P_MINUS1_A | P_LOGIC_A`, DIR low); X = 256 (P = 256 clocks), Y = `$8080`.
*Coverage:*
- Per run, for 5 rounds, each condition is set from reset: `DIRL`, `WRPIN`, `WXPIN`, `WYPIN`, `DIRH`, `OUTC`. The conditions are C1 `TT` `%01` `OUT` low, C2 `TT` `%01` `OUT` high, C3 `TT` `%00` `OUT` low, C4 `TT` `%00` `OUT` high, then CU (plain ADC 1x, DIR low).
- Read state: 4,096 `INA` reads (6 clocks each) after a 10,000-clock settle.
- Z: `RQPIN` after the second IN rise, with each rise following an `AKPIN`. Z is the whole period that ends at the second IN rise; it begins at the first rise, 0 to P clocks after the read-state sample ends.
- Modes `%00010` and `%00011` on P4 (P4..P7 group) and on P2 (P0..P3 group): 4 runs, 20 samples and 20 Z values per condition.

**not tested:**
- `TT` = `%1x` (OTHER as the enable; cut by the need screen, E2).
- Other DAC drive settings (only `P_DAC_990R_3V` was run; the served examples use `P_DAC_124R_3V`, and the `%00011` file also `P_DAC_600R_2V` at `:101` and `:154`); other X and Y; Y near the rails.
- `OUT` set before or together with `DIR` (the served Spin2 example uses `PINWRITE`, which raises both; the rig raises `OUT` two instructions (about 4 clocks) after `DIRH`, so for those clocks the smart pin runs with the previous condition's `OUT`).
- Whether the DAC drives the pin at `TT` = `%01`. With Y at mid-scale, a driven pin and the floating pin both read about half scale (C2 2,062..2,216 against CU 2,051..2,219), so drive is not separable here. The served "the DAC drives the pin while the ADC runs" rests on the `%TT` table (`silicon-doc-text.txt:3797` "x1 = output enabled"; `p2-hardware-manual-text.txt:903`, `:905`), not on EF-071's data or this run's; EF-054 measured drive only in the smart-pin-off cog-DAC mode.
- Whether the output is off at `TT` = `%00` (design N1); HM's "OUT enables DAC".
- The pin's voltage in any condition; an ADC running on a pin held near ground (U covers the floating pin only; the 1x reading at 0 V is inferred from EF-024, not measured).
- `RDPIN` (the acknowledging read); a load on the pin (the documented purpose); odd-numbered DAC pins; pins outside P2..P5; other boards and clocks.

*Controls:*
- W: 8 of 8 words decode and equal their symbols (L35-42); 382 of 382 fill longs as intended (L44).
- K: 4,096 / 0 before and after in each run (L62, 77, 107, 122).
- OFF: C1 and C3 are 0 x 5 in each run, the negative.
- POS: C2 is apart from C1 and inside 1..4095 in each run, the positive.
- U: CU is in 1..4095 (2,054..2,197) and apart from C3 in each run, so a running ADC on the undriven pin, from C4's history, reads about half scale. CU is sampled 10,000 clocks after C4 ended, with the pin re-configured; it shows where the undriven pin sat then, and C4's own pin voltage is not measured. U excludes "an ADC running but reading like the off state" for a floating pin only.
- ZPOS: Z(C2) 129..133 is apart from Z(C1) = 0.
- On run 1, the EF-071 control and the Z-path control both passed (L136-137).
- No timeout in 80 of 80 accumulations of these four runs.

*Support:* single-run (one load), 5 rounds per condition; the first reader's derivation agrees with the program in every cell; re-derived by a second reader 2026-11-13 (`pe-second-read.md`), who re-implemented every test and reading from the raw rows and found every cell equal to the printed one. Repeated identical runs would add no coverage (§1.5.5).
*Verdicts:* execution completed · observation ERRATUM EXTENDS at `TT` = `%00` on the read state and on Z, and ENABLES at `TT` = `%01` on both, in 4 of 4 runs (2 modes x 2 pairs); "the ADC is off" is the inference, the observation is that both observables sit at the `OUT`-low value against a floating-pin running ADC of about 52 % · conformance violates SD:3800, SD:3944, SD:3961, HM:1086 and HM:1096 at `TT` = `%00`; satisfies the `0x` row at `TT` = `%01`
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pe-dac-adc-enable.spin2`; log `debug_261113-102905`, L61-90, L106-135 (raw), L141-144, L147-150 (read state), L154-157, L160-163 (Z), L167-170, L174-177 (headlines).
*Result:* `READING P4/P5 %00010 TT=%00: ERRATUM EXTENDS (OUT high reads as OUT low, the off value; a running ADC on the undriven pin would not)` (and `%00011`, and P2/P3 both modes); `READING P4/P5 %00010 Z TT=%00: ERRATUM EXTENDS ...`; `HEADLINE %00010 TT=%00: P4/P5 ERRATUM EXTENDS; P2/P3 ERRATUM EXTENDS -> SAME ON BOTH PAIRS`; raw run 2 (L63-73): C1 `0 0 0 0 0`, C2 `2174 2216 2104 2153 2173`, C3 `0 0 0 0 0`, C4 `0 0 0 0 0`, CU `2141 2153 2158 2112 2144`, Z C2 `133 132 132 132 131`, Z C4 `0 0 0 0 0`.

### EF-220 · EF-071 holds on a second pin pair: in DAC-noise mode `%00001`, on P2 (observer P3, the P0..P3 group) as on P4 (observer P5), raising `OUT` with `TT` = `%00` reads exactly as `OUT` low (0 in every sample; `RQPIN` 0 over each 65,536-clock period read, 5 per condition per pair), and with `TT` = `%01` `OUT` runs the ADC on both observables — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml` (E6, lines 104-106); `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml` (lines 34, 150); `architecture/smart_pins.yaml` (lines 377, 415)
*Kind:* erratum-reproduction (E6 on a second pin pair and a second four-pin group; EF-071 reproduced on P4/P5 by a different binary and construction) · regression (run 1 against EF-071: the reading matches; the C2 level does not, see *Support*)
*Relation to the documents:*
- Contradicts `silicon-doc-text.txt:3799-3800` at `TT` = `%00`, as EF-071 records.
- `silicon-doc-text.txt:3927` ("RDPIN/RQPIN can be used to retrieve the 16-bit ADC accumulation from the last sample period") names no enable condition for `%00001`. The `%TT` table supplies `OUT` as the enable.

*Applicability:* as EF-219 (`.bin` 22,238 bytes, SHA-256 `9e69d041c0e08df9a923752ec140906044b2b787e5ba19d1f3d14ceb1d70575a`, log `debug_261113-102905`); X = 0 (P = 65,536 clocks, SD:3925), Y = 0. EF-071 wrote neither X nor Y.
*Coverage:*
- Runs 1 (P4/P5, the control) and 4 (P2/P3), with the same construction as EF-219: 10 samples and 10 Z values per condition.
- Z = 0 is not taken as a wrapped full count at P = 65,536, because the same conditions' read state never reached 4,096 (maximum 0 in C1, C3 and C4). The residual window gap (the read state and Z cover different spans of time) is stated in `pe-design.md:330`; the reviews did not address it further.

**not tested:** `TT` = `%1x`; four-pin groups other than P0..P3 and P4..P7; odd DAC pins; other drive settings; whether the DAC drives at `TT` = `%01` (as in EF-219); `RDPIN`; a load on the pin; other boards.
*Controls:* as EF-219, runs 1 and 4. CTL REPRODUCED (L136): C1 and C3 all 0, C2 apart and inside 1..4095, C4 in C3, C4 apart from C2. ZCTL PASS (L137). U: CU 2,141..2,186 (run 1) and 2,051..2,219 (run 4).
*Support:* single-run; EF-071's two runs (2026-09-25) and this run agree; this run used a different binary and construction. On P4/P5 the C2 level (2,129..2,158) lies above both EF-071 ranges: 36 above run 1's highest (2,093) and 112 above run 2's (2,017); P2/P3 (2,091..2,113) meets run 1's top. Not part of EF-071's claim; unexplained (the rigs differ in X and Y written, the IN waits and `AKPIN` between conditions, the binary and the date). Re-derived by a second reader 2026-11-13 (`pe-second-read.md`).
*Verdicts:* execution completed · observation ERRATUM EXTENDS (read state and Z) at `TT` = `%00` and ENABLES at `TT` = `%01` on both pairs; E3 HOLDS · conformance violates SD:3800 at `TT` = `%00`
*Status:* accepted
*How proven:* as EF-219; log `debug_261113-102905`, L46-60, L91-105 (raw), L136-137 (controls), L139-140, L145-146, L152-153, L158-159 (readings), L165-166, L171-173 (headlines).
*Result:* `HEADLINE E3 EF-071 (%00001 TT=%00) on P2/P3: HOLDS (OUT high reads as OUT low; a running ADC on the undriven pin would not)`; `HEADLINE %00001 TT=%00: P4/P5 ERRATUM EXTENDS; P2/P3 ERRATUM EXTENDS -> SAME ON BOTH PAIRS`; `HEADLINE Z %00001 TT=%00: ... -> SAME ON BOTH PAIRS`; raw run 4 (L93-103): C2 `2113 2091 2100 2091 2094`, C4 `0 0 0 0 0`, CU `2219 2102 2150 2150 2051`, Z C2 `33048 33177 33084 33077 33073`, Z C4 `0 0 0 0 0`.

### EF-221 · In the conditions read as ADC-off (`OUT` low at `TT` = `%00` or `%01`, and `OUT` high at `TT` = `%00`), in the DAC smart-pin modes `%00001`, `%00010` and `%00011`, IN still rises (two rises after an `AKPIN`, each within the 200,000-clock wait, in 90 of 90 accumulations) and `RQPIN` then returns 0; with `OUT` high at `TT` = `%01` it returns 50.4 to 52.0 % of the period (129..133 of 256; 33,048..33,776 of 65,536) — `CONFIRMED`
*KB:* `architecture/silicon_errata.yaml` (E6 `effect`, line 106); `language/spin2/methods/wrpin.yaml` (line 149); `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml` (`z_register`, `in_flag`, lines 44-52); `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` (lines 47-55)
*Kind:* characterization
*Relation to the documents:*
- IN: agrees with `silicon-doc-text.txt:3925`, `:3940`, `:3957` (IN is raised at each period completion, with no `OUT` condition), as far as tested: the rises arrived; their timing against the period was not measured.
- `RQPIN` with the ADC not running: silent. SD:3927, :3944 and :3961 describe the accumulation only with the ADC enabled. Searched: the same VO-J-080 search terms; no source states the value.

This is what a program reading `RDPIN` under E6 sees: a clean 0 each period, and no hang on IN.
*Applicability:* as EF-219 (`.bin` 22,238 bytes, SHA-256 `9e69d041c0e08df9a923752ec140906044b2b787e5ba19d1f3d14ceb1d70575a`, log `debug_261113-102905`); X = 0 (`%00001`) and 256 (`%00010`, `%00011`).
*Coverage:*
- The ADC-off conditions C1, C3 and C4: 90 accumulations (3 conditions x 5 rounds x 6 runs). Each is two `AKPIN` + IN waits (timeout 200,000 clocks) and then `RQPIN`.
- Both IN rises arrived within the wait in 90 of 90, and Z = 0 in 90 of 90.
- The condition C2 (`OUT` high at `TT` = `%01`): 30 of 30 Z in 1..P-1.

**not tested:**
- `RDPIN` (whether acknowledging changes the value); IN timing within the period (only arrival within 200,000 clocks is tested).
- Whether Z is complete at the IN rise (Z is read a few clocks after it; the duty agrees with the read state to within 1.3 percentage points, which does not resolve a one-clock difference at P = 256).
- Accumulations above half scale. The 16-bit width at P = 65,536 is not exercised (largest Z 33,776).
- `TT` = `%1x`; other X and Y; other drive settings.

*Controls:* K, OFF, POS and U in each run; ZCTL PASS (L137); read state 0 in each ADC-off condition (no wrap possible at P = 65,536); W and T gates.
*Support:* single-run, as EF-219; it rests on the judged Z TESTS `check ok` and `Z(Cn) ref ok` lines, so the pre-registered and re-derived results agree; re-derived by a second reader 2026-11-13 (`pe-second-read.md`).
*Verdicts:* execution completed · observation IN rises in 90 of 90 ADC-off accumulations with Z = 0 in 90 of 90; `OUT` high at `TT` = `%01` Z/P 0.504..0.520 · conformance satisfies SD:3925, :3940, :3957 (IN) as far as tested; the Z = 0 value is undocumented
*Status:* accepted
*How proven:* as EF-219; log `debug_261113-102905`, the `Z C1` .. `Z C4` lines of each run (L55-58, 70-73, 85-88, 100-103, 115-118, 130-133).
*Result:* `Z C1 TT=%01 OUT low : 0 0 0 0 0  timeouts 0 0 0 0 0  range 0..0` (all 18 `Z C1` / `Z C3` / `Z C4` rows of the six runs read `0 0 0 0 0` with timeouts `0 0 0 0 0`); `Z C2 TT=%01 OUT high: 33618 33775 33660 33776 33727  timeouts 0 0 0 0 0` (L56); `Z C2 ... 131 133 132 132 133` (L86).
### EF-222 · In sync serial TX `%11100` continuous mode, with the clock started only after the writes, the first of two words was sent exactly when it was written while DIR was low: written so, it was sent also with 4,000 clocks between it and DIRH or between DIRH and the second write; written after DIRH, it was in neither of the two word slots at W1->W2 intervals from 2 to 100,004 clocks, with 4,004 clocks from DIRH to W1, and at 10 to 1,000 clocks per clock transition — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml` (`timing.continuous_mode`, lines 155-156); `language/pasm2/wypin.yaml` (lines 72-73); `language/spin2/methods/pinstart.yaml` (lines 18-23); `architecture/smart_pins.yaml` (line 495, and the `correct_sequence` source at line 105); VO-J-081
*Kind:* conformance (the SD:4650 procedure) · characterization (gap, delay and rate do not change the outcome)
*Relation to the documents:*
- **Agrees** with `silicon-doc-text.txt:4650`: "a first word is written via WYPIN during reset (DIR=0) to prime the shifter. Then, after reset (DIR=1), the second word is buffered via WYPIN". Also with `:4656` ("During reset, the buffer flows straight into the shifter") and `:4660`.
- **Silent** on a WYPIN after release and before the first clock, and on any gap or rate dependence. Search record in VO-J-081 (`VERIFICATION-OPPORTUNITIES.md:126`): terms `prime the shifter`, `written via WYPIN during reset`, `first word`, and `WYPIN.{0,60}(clock|gap|delay|after|before)` over the Silicon Doc, the hardware manual and the Titus text; control hit `silicon-doc-text.txt:4650`.
- Extends EF-090: separates the order from the W1->W2 gap and adds the rates 10-1,000; closes EF-090's index NMW "arms differ in two ways".
- Contrast, also measured here: in start-stop mode (`:4652`) a WYPIN after DIRH and before the first clock is the word sent (EF-224).

*Applicability:* Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers (operator); 200 MHz from the 20 MHz crystal (`S:229`), set once; VIO not relevant (internal relative routing only; TX P4, CLK P5, RX P6); `pnut-ts` v1.55.12 `-d`; `.bin` 23,926 bytes, SHA-256 `a1e88a2ae4c0f20371334b11686e3acccba4ab457bc4b8aebb878a4ced475e6b` (container file and rebuild; the log carries the size and a matching modification time), built from commit `927c1f54`; log `debug_261113-102916`, 2026-11-13 10:29, load 2 of 5 of Visit 2, after P-E (which used P2-P5), no power-cycle; no reading depends on P-E's leftover state (second read A6).
*Coverage:* 8-bit words, LSB first. W1 = `$A5`, W2 = `$3C`; 32 clock transitions (two words) per run. Every arm starts from a pre-run: arm A's own sequence at N = 100 in the same worker, checked `$A5 $3C` with the clock done in 100 of 100 rounds, then DIRL, WRPIN #0 and OUTL on all three pins. Arms:
- AH: W1 in reset, DIRH, W2: kept.
- BP: DIRH, W1, DIRH, W2: lost.
- BN: DIRH, W1, NOP, W2: lost.
- BH, BG1, BG2, BG3: DIRH, W1, a W1->W2 interval of 2, 34, 4,004 or 100,004 clocks, W2: lost.
- BD: DIRH, 4,004 clocks, W1, W2: lost.
- AGP: W1 in reset, 4,000 clocks, DIRH, W2: kept.
- AGQ: W1 in reset, DIRH, 4,000 clocks, W2: kept.
- AH and BH again at N = 10, 30, 300 and 1,000 clocks per transition: kept and lost respectively.

"Lost" means W1 was in neither of the two word slots: the first slot carried `$3C` (the pre-run's last word, which is also W2; which of the two is not separated) and the second carried W2.

**not tested:**
- whether W1 would be sent later, as a third word: only two words were clocked, though SD:4656 says the buffer is single-stage; the `extra` check runs with no clock edges, so it cannot see a pending word;
- a single WYPIN after DIRH with no second write;
- a starting state whose last sent word differs from W2: the pre-run ends on W2, so the pre-run arms cannot tell the held word from W2;
- a post-DIRH W1 on a pin that has never held a word (every arm's pin held one from the pre-run);
- a gap with the clock running (streaming), or a W1 written after the clock has started;
- word lengths other than 8 bits; MSB-first data; B inverted (`P_INVERT_B`); RX X[5] = 1;
- other pins; other system clocks; N outside 10..1,000;
- a pre-run at the cell's own N (rate cells use a pre-run at N = 100);
- start-stop mode with a reset-time write;
- DIRH->W1 delays other than 2 and 4,004 clocks.

*Controls:*
- Start-stop C1 (`$A5`) and C2 (`$3C`): DIRH, then WYPIN, 16 transitions. Each was received exactly in 5 of 5 rounds at each of N = 10, 30, 100, 300 and 1,000, so the rig receives each word identity in its slot at every rate.
- EF-090 reproduced: A `$A5 $3C` 5 of 5 and B0 `$3C $3C` 5 of 5, at N = 100.
- The pre-run is checked in every round.
- Premise pair: AH kept 5 of 5 and BH lost 5 of 5, the positive and the negative from the same starting state.
- BN = BP: the extra DIRH is inert.
- Timing: t1 and t2 - t1 inside the pre-registered windows in 175 of 175 rounds; t2 - t1 = 158, 480, 1,600, 4,806 and 16,006 clocks at N = 10, 30, 100, 300 and 1,000, which is 16N within 6 clocks. t1 fits d0 + 14N at all five N (residual 18-30 clocks), so the words are framed at transition 15 as the TIME window assumes; BG1's 1,454 (the others 1,482 at N = 100) is the clock pin's base-period phase.

*Support:* single-run (one load); repeated (5 rounds per arm, every arm's 5 rounds identical; each round a fresh worker cog and a full reset of P4-P6); re-derived by a second reader 2026-11-13 (`pf-second-read.md`), who re-derived every cell from the raw rows and found the printed readings equal.
*Verdicts:* execution completed · observation ORDER decides; GAP, RATE (and the HISTORY and PRE-LOAD WORD state factors) do not, in the tested range · conformance satisfies SD:4650 and :4660 for the reset-time arms (A, AH, AGP, AGQ); not applicable for the post-DIRH arms (documents silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pf-sync-tx-first-word.spin2`; TX P4 `P_SYNC_TX | P_OE | P_PLUS1_B`, clock P5 `P_TRANSITION | P_OE` driving P4's B through relative routing, receiver P6 `P_SYNC_RX | P_MINUS2_A | P_MINUS1_B`; log `debug_261113-102916`, L26-235 (rows), L236-243 (gates), L282-292 (factors), L296-297.
*Result:*
- `ORDER (BP vs AH, interval 4, DIRH between in both): BP lost, BN lost -> DECIDES: at arm A's spacing, W1 written after DIRH is lost`
- `GAP W1->W2 ladder (B order, after the pre-run): 2 lost 4 lost 34 lost 4004 lost 100004 lost -> does not decide: lost at every interval up to 100004 clocks`
- `GAP DIRH->W1 (BD 4004 vs BH 2): lost vs lost -> does not decide`
- `RATE (F4): does not decide`
- `VERDICT: DECIDES: ORDER (the others do not, in the tested range; ORDER GAP RATE read after a pre-run of arm A, EF-090's state)`
- Raw: `RAW AH 1 n $02 w $A5 $3C x $00 cd $01 t 1482 3082 p n $02 w $A5 $3C cd $01`; `RAW BG3 1 n $02 w $3C $3C x $00 cd $01 t 1482 3082 p n $02 w $A5 $3C cd $01`; `RAW AGQ 1 n $02 w $A5 $3C ...`.

### EF-223 · In sync serial TX `%11100` continuous mode, a word written with WYPIN while DIR is low is the first word sent after DIRH also when `WRPIN #0` and a new `WRPIN` and `WXPIN` of the mode come between the write and the DIRH, DIR staying low throughout: a pin given `$C6` that way sent `$C6` and then the last word written after DIRH (`$3C`), or `$C6` twice when nothing was written after DIRH; of two words written while DIR is low, the later is sent first and again — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml` (line 155, "the first of two words is lost and the second is sent twice"; line 159 `reset_state`); `architecture/smart_pins.yaml` (line 495); `language/spin2/methods/pinclear.yaml` (lines 18, 31-32); `language/pasm2/wypin.yaml` (line 72)
*Kind:* characterization · conformance (AA, AAG: SD:4656; BS, R: SD:4660)
*Relation to the documents:*
- Agrees with SD:4660 (the word written by WYPIN during reset is sent at release; `$C6` was written during the reset the arm's DIRH ends) and SD:4656 (AA, AAG).
- Silent on whether a `WRPIN #0` and a re-configuration within that reset clear the word (SD:3854-3862, :4640-4660 searched; `:3856` says only that the configuration survives DIR low and that "some mode-related state bits will be reset while DIR is low"; `:3862` gives `WRPIN #0` to return a pin to normal mode).
- Contradicts EF-090's heading clause "sends the second twice" as a general statement: BS enabled first and wrote two words, and sent `$C6, $3C`. In EF-090's own arrangement, `$3C, $3C` is reproduced (B0); whether its first `$3C` is the pin's previous word or W2 is not separated. Partly supersedes EF-090 (that clause); EF-090's observations are reproduced and it stays `accepted` (EF-INDEX RD-7).

*Applicability:* as EF-222 (`.bin` 23,926 bytes, SHA-256 `a1e88a2ae4c0f20371334b11686e3acccba4ab457bc4b8aebb878a4ced475e6b`, log `debug_261113-102916`).
*Coverage:* three arms with a pre-load. Each: DRVL P5; TX WRPIN, WXPIN continuous, WYPIN pre-load with DIR low, WAITX 100; then DIRL, WRPIN #0 and OUTL on P4-P6 (the worker's `w_reset`, `S:1784-1794`: PINCLEAR's two operations plus OUTL; TX's DIR was already low, so the DIRL is not a reset edge on TX; TX's DIR is low from before the `$C6` write to the arm's DIRH); then CLK and RX set-up; then TX WRPIN and WXPIN with DIR low; then:
- BS (`$C6`): DIRH, W1 `$A5`, W2 `$3C`: sent `$C6, $3C`.
- R (`$C6`): DIRH and no write: sent `$C6, $C6`.
- B (`$3C`): DIRH, W1, W2: sent `$3C, $3C`.

Also:
- AA: W1 then W2, both with DIR low, then DIRH: sent `$3C, $3C`.
- AAG: the same with 4,000 clocks between the writes: sent `$3C, $3C`.
- Every pre-run arm in the B order sent `$3C` first. That is the pre-run's last word and also W2, so those arms do not show the held word surviving a DIR high-to-low.
- Two summaries fit all 35 arms of the run: "word 1 = the last word written with WYPIN before the DIRH" and "word 1 = the last word written in the current reset, else W2". The STALE reading is shown for a word written in the same reset as the arm's release; it cannot be carried to BH or to EF-090's arm B by the data.

**not tested:**
- **a DIR high-to-low after the pin has run, with a held word other than W2.** The design's H-ORD/W2-first, read with "a reset-time write" as any WYPIN in the current DIR-low period, fits all 35 cells;
- Spin2 `PINCLEAR` on a running transmitter, and a stop of the cog and a start of a new one between the write and the release;
- a different smart-pin mode, or WRPIN of other non-zero values, between the held word and the reconfiguration;
- longer times in reset (the pre-load to DIRH span is some hundreds of clocks);
- other held values and other word lengths;
- what a never-written pin sends (a power-up value);
- whether the held word sits in the shifter, the buffer, or both (the rig sees only the sent words).

*Controls:*
- C1/C2 exact framing at N = 100 (L27-37). `$C6` is neither W1 nor W2, so `$C6` received can only come from the pre-load.
- B (pre-load `$3C`) against BS (pre-load `$C6`): the first word follows the pre-load word with everything else equal (the PRE-LOAD WORD comparison).
- R cross-checks BS (W1'S PLACE reads STALE only with R RMM or RM).
- TIME and RX classes clean in all rounds.

*Support:* single-run (one load); repeated (5 rounds per arm, identical); re-derived by a second reader 2026-11-13 (`pf-second-read.md`).
*Verdicts:* execution completed · observation STALE (BS LM, R RMM), RESET-ONLY L3C (AA, AAG) · conformance satisfies SD:4656 (AA, AAG) and SD:4660 (BS, R); documents silent on WRPIN #0 within the reset
*Status:* accepted
*How proven:* as EF-222; log `debug_261113-102916`, L50-67, L128-139, L281, L293-295.
*Result:*
- `RAW BS 1 n $02 w $C6 $3C x $00 cd $01 t 1482 3082`; `RAW R 1 n $02 w $C6 $C6 x $00 cd $01 t 1482 3082`
- `PRE-LOAD WORD (B pre $3C vs BS pre $C6): B lost, BS lost -> does not decide; replacement word differs: L3C vs LM`
- `W1'S PLACE (BS LM, R RMM) -> STALE: the word the pin held before the reconfiguration is sent first, W2 after it`
- `RESET-ONLY AA: L3C - the later write in reset replaces the first (SD:4656)`

### EF-224 · In sync serial TX `%11100` start-stop mode (X[5] = 1), a WYPIN after DIRH and before the first clock is the word sent, at 10 to 1,000 clocks per clock transition — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml` (line 157 `start_stop_mode`; the `spin2_inline` example, lines 147-150); the `spin2_complete` example (lines 62-64) writes a reset-time Y = 0 and is not tested (see Coverage)
*Kind:* conformance
*Relation to the documents:* agrees with `silicon-doc-text.txt:4652`: "the current output word can always be updated via WYPIN before the first clock, flowing right through the buffer into the shifter".
*Applicability:* as EF-222 (`.bin` 23,926 bytes, SHA-256 `a1e88a2ae4c0f20371334b11686e3acccba4ab457bc4b8aebb878a4ced475e6b`, log `debug_261113-102916`).
*Coverage:* TX WRPIN, WXPIN `%1_00111` with DIR low, DIRH, WYPIN W (C1 `$A5`, C2 `$3C`), 16 transitions, at N = 10, 30, 100, 300 and 1,000. The pin held the previous run's word: C2 follows C1's `$A5`, and C1 at N = 100 round 1 follows P-E's load. Rounds that discriminate against "the held word is sent" are those where the pin's previous run ended on a different word: C2 round 1 at each of the five N (after C1's `$A5`) and C1 round 1 at N = 10, 30, 300 and 1,000 (after `$3C`), 9 of 50; C1 round 1 at N = 100 follows P-E, so its held word is unknown. Against "zero" or any other word, all 50 discriminate. **not tested:** a reset-time write in start-stop mode (the `spin2_complete` example, `:62-64`, writes Y = 0 in reset through `PINSTART`; C1/C2 wrote nothing in reset); a WYPIN after the first clock; other word lengths.
*Controls:* exact reception is the gate itself; the continuous-mode arms in the same run read the other outcome (EF-222).
*Support:* single-run (one load); repeated (5 rounds per cell, 10 cells); re-derived by a second reader 2026-11-13 (`pf-second-read.md`).
*Verdicts:* execution completed · observation EXACT 50 of 50 rounds · conformance satisfies SD:4652.
*Status:* accepted
*How proven:* as EF-222; log `debug_261113-102916`, L26-37, L140-151, L164-175, L188-199, L212-223, L236-240.
*Result:* `GATE RATE N=10: C1 EXACT 5 C2 EXACT 5 -> PASS, both start-stop words received exactly at this rate` (and N = 30, 100, 300, 1000); `RAW C2 1 n $01 w $3C none x $00 cd $01 t 1482 none`.
### EF-225 · In streamer pin capture, filt0 at timing tap T = 1..7 with N = 2, 3, 5 or 8 flip-flops delays its lane against an unfiltered lane by (N − 1)·2^T + 2 + D clocks, D in 0..2^T − 1, where D depends on the CT phase at which the edge arrives: D = (e_T − φ) mod 2^T with one e_T per tap, the same for all four lengths and for rising and falling edges, and no single e for all seven taps; over the phases tested the delay filled the range (N − 1)·2^T + 2 .. N·2^T + 1 exactly at taps 1–4 and stayed inside it at taps 5–7 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`input_routing.global_digital_filters.filter_delay`, lines 234-236); `architecture/streamer/pin-capture.yaml` (`capture_behaviour.filter_delay`, lines 183-188)
*Kind:* characterization
*Relation to the documents:* silent on a delay figure.
- SD:2780 says the flip-flops "shift pin state data at the timing tap rate" and that "Each time the selected tap transitions, the current pin state is shifted into the flipflops". SD:2792 gives "every single clock, every 2nd clock, every 4th clock, ..." for taps 0..31.
- The measured period of the phase dependence (2^T clocks) agrees with that rate.
- No delay or phase figure is in SD:2776-2847 or the hardware manual (VO-J-086 search record, `VERIFICATION-OPPORTUNITIES.md:131`).
- Served: "Not documented: the lag … for any other tap" (`smart_pins.yaml:235`).
- The single-e model was the design's reading of SD:2780 (pn-design §2); the SD states no CT phase for the shift, so the cross-tap result answers a silence and is not a contradiction of the document.
- Agrees with EF-095 at tap 0 (reproduced, see Controls); EF-095's 37 at tap 3 with 5 flip-flops is one of the eight values 34..41 this entry's phase scan covers (see Coverage), so the 37 is phase-dependent; EF-095 is not edited.

*Applicability:* Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers; 200 MHz (`_clkfreq`, 20 MHz crystal, CLKMODE `$010009FB` per design); VIO not relevant (digital input path); `pnut-ts` v1.55.12 `-d`; `.bin` 28,802 bytes, SHA-256 `49af4e0f770ee88c5447de2d45410e9023f1229b6572a7503d9301068163c269` (the log carries the size only; the hash is the container file's, equal to a fresh rebuild from commit `2f464885`); loaded to RAM, no power-cycle (operator), Visit-2 load 4 of 5; log `debug_261113-102946`, 2026-11-13 10:29. N1 pins: P32 SRC (plain pin), P33 REF (A = relative -1, unfiltered), P34 FX (A = relative -2, `%FFF` under test), P35 low; 4-pin capture `X_4P_4DAC1_WFBYTE` at base P32.
*Coverage:*
- filt0, construction P (a CT-targeted DRVH/DRVL pulse pair on a plain pin, every edge at the same CT phase φ, 1 sample per clock), taps 1..7 × lengths 2/3/5/8.
- Phases: every φ at taps 1-4; φ = 0, 1, 2, 3, P/4, P/2, 3P/4, P-4..P-1 at taps 5-7.
- 252 cells, 4 edges each (2 rising, 2 falling), one capture per cell in a fresh worker cog. Every filter set by HUBSET in the run itself.
- φ is the phase, mod 2^T, of the CT target of the rig's DRVH/DRVL (WAITCT1); e_T is in that frame and includes the fixed path from that target to the pin. e_T = 1, 0, 2, 14, 6, 22, 54 for T = 1..7. Each e_(T+1) mod 2^T differs from e_T for every adjacent pair (and for every pair of taps), so the program read `INCONSISTENT ACROSS TAPS`. EF-095's 37 at tap 3 with 5 flip-flops is one of the eight values 34..41; this run's construction T read 41.

**not tested:**
- taps 8-31 with a model verdict (taps 10, 14, 19, 22 were captured but their model readings printed NO PREDICTION, a designed branch of `INCONSISTENT ACROSS TAPS`; the raw lags are not a result);
- filt1..filt3 at taps 1, 2 and 4..7 (filt1's lags at its Table 30 setting, tap 5, are recorded in EF-227 without a model verdict: DEF filt1 printed NO PREDICTION);
- at taps 5-7, phases other than the eleven (with eleven phases a shifted additive constant cannot be told from a shifted e_T; the lags are the same);
- the B input; a pin running a smart-pin mode; capture modes other than 4-pin; pulses shorter than (N + 2)·2^T clocks (rejection width);
- an absolute CT phase of the shift instant; other clock frequencies; other boards.

*Controls:*
- CTLT: construction T reproduced EF-095's tap-0 lags 0 / 3 / 4 / 6 / 9 in 15 of 15 runs.
- CTLP: construction P reproduced them in 10 of 10.
- NIB: one clock more of XINIT lead moves every edge exactly one sample (4 of 4).
- CAR in 462 of 462 runs: edge count, direction, interval H/K, the rise target's low T bits = φ, no over-run, NUL lane never high.
- CTLT3: construction-T tap-3 runs read 41 rise and fall, inside S = {34..41}, and EF-095's 37 ∈ S.
- SEL filt0 passed.

*Support:* single-run; re-derived by a second reader 2026-11-13 (`pn-second-read.md`), who re-derived every gate, ladder cell and reading from the raw rows and found each printed line equal. The cross-tap reading rests on the same 252 cells, controls and applicability as the per-tap readings, and is recorded here with them.
*Verdicts:* execution completed · observation LAD MODEL HOLDS at each of taps 1..7 (e = 1 mod 2, 0 mod 4, 2 mod 8, 14 mod 16, 6 mod 32, 22 mod 64, 54 mod 128; 0 out-of-band edges, 0 edges implying another e, 0 CAR failures); MODEL taps 1..7 INCONSISTENT ACROSS TAPS · conformance not applicable (no documented figure)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`; log `debug_261113-102946`, L118-L369 (LAD rows), L505-L547.
*Result:* `LAD tap 1: cells 8, out of band 0 edges, another e 0 edges, CAR failed 0 cells: MODEL HOLDS, e = 1 mod 2` … `LAD tap 4: cells 64 … MODEL HOLDS, e = 14 mod 16` … `LAD tap 7: cells 44 … MODEL HOLDS, e = 54 mod 128`; `BAND tap 4 8 flip-flops: lag 114..129 clocks over 16 phases (model band 114..129)`; raw `RAW #139 LAD f0 L0 T4 ph0 … lag 32 32 32 32`, `RAW #154 … ph15 … lag 33 33 33 33`, `RAW #324 LAD f0 L3 T7 ph0 … lag 952`, `RAW #329 … ph64 … lag 1016`; `MODEL taps 1..7: INCONSISTENT ACROSS TAPS (the e values above disagree mod the smaller tap period)`.

### EF-226 · filt1, filt2 and filt3 delay a streamer-captured lane exactly as filt0 does at tap 0 (N + 1 clocks for 2, 3, 5 and 8 flip-flops) and at tap 3 (cell for cell over all four lengths and all eight CT phases); WRPIN `%FFF` = `%1rr` reads filter r, and the HUBSET words `$4000_0080 / _0100 / _0180 + Length<<5 + Tap` set filt1..filt3 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (lines 211-214 `%FFF`, 221-224 HUBSET, 234-236 `filter_delay`); `architecture/streamer/pin-capture.yaml` (lines 183-188)
*Kind:* characterization · conformance (the `%FFF` selector and the HUBSET layout)
*Relation to the documents:*
- The selector and the words agree with SD:3757-3765 ("A, B, both filtered using global filt0..filt3 settings") and SD:2784-2787.
- The delay is silent (no figure; VO-J-086 search). Served: "Not documented: the lag for filt1, filt2 and filt3" (`smart_pins.yaml:235`).

*Applicability:* as EF-225 (`.bin` 28,802 bytes, SHA-256 `49af4e0f770ee88c5447de2d45410e9023f1229b6572a7503d9301068163c269`, log `debug_261113-102946`).
*Coverage:*
- SEL: filter r at 2 flip-flops / tap 0, the other three at 8 flip-flops / tap 0, FX `%FFF = %1rr`, r = 0..3, 2 runs each.
- ID: filt1..3 × 4 lengths × tap 0 × 2 runs (24 cells).
- T3: filt1..3 × 4 lengths × φ 0..7 at tap 3 (96 cells), each compared edge for edge with the filt0 LAD cell of the same length and phase.
- **not tested:** filt1..3 at every tap other than 0 and 3 (at their Table 30 taps 5, 19 and 22 the DEF cells were captured but printed NO PREDICTION, L568-L573; EF-227 records only that the as-found filters equal those settings); the B input; all four filters active on different pins at once (only P34 selected a filter).

*Controls:* SEL's other three filters at 8 flip-flops would give 9; every SEL run read 3 (so the selected filter, not another, was read); CTLT, CTLP, NIB, CAR as EF-225.
*Support:* single-run; re-derived by a second reader 2026-11-13 (`pn-second-read.md`).
*Verdicts:* execution completed · observation SELECTS FILT0..3; IDENTICAL TO FILT0 AT TAP 0 (8 of 8 cells per filter); SAME AS FILT0 AT TAP 3 (32 of 32 per filter) · conformance satisfies SD:3757-3765 and SD:2784-2787.
*Status:* accepted
*How proven:* as EF-225; log L86-L117, L370-L465, L501-L504, L549-L554.
*Result:* `SEL filt2 (filt2 = 2 flip-flops tap 0, the others 8; FX %FFF = %110): runs 2, all lags 3 in 2, all 9 in 0, CAR failed 0: SELECTS FILT2`; `ID filt3 tap 0, 2/3/5/8 flip-flops: cells 8, lag N + 1 on every edge 8, other 0, CAR failed 0: IDENTICAL TO FILT0 AT TAP 0 (N + 1 at all four lengths)`; `T3 filt1 tap 3, 4 lengths x 8 phases: cells 32, equal to filt0 32, differ 0, no reading 0: SAME AS FILT0 AT TAP 3 (every cell, edge for edge)`; raw `RAW #388 T3 f2 L2 T3 ph5 … lag 39 39 39 39`.

### EF-227 · At program start after a RAM load, the four global filters delay a captured lane exactly as the Table 30 settings (filt0 2 flip-flops tap 0, filt1 3 tap 5, filt2 5 tap 19, filt3 8 tap 22) set explicitly by HUBSET do, at every phase tested — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`reset_defaults`, lines 228-233)
*Kind:* conformance
*Relation to the documents:* agrees with SD:2794-2847 ("The filters are set to the following defaults on reset", Table 30). The load passes through the ROM booter; whether a reset or the loader set the filters is not separated (design §11 risk 4; `pn-review-1.md` N7).
*Applicability:* as EF-225 (`.bin` 28,802 bytes, SHA-256 `49af4e0f770ee88c5447de2d45410e9023f1229b6572a7503d9301068163c269`, log `debug_261113-102946`); the as-found cells ran before any `%0100` HUBSET of this program, and no power-cycle preceded the load.
*Coverage:*
- filt0 2 cells (tap 0, phase-independent).
- filt1 11 phases (tap 5, φ 0, 1, 2, 3, 8, 16, 24, 28, 29, 30, 31), 4 edges each.
- filt2 3 phases (tap 19, K 4,096), filt3 3 phases (tap 22, K 32,768), 2 edges each.
- Each compared edge for edge with the cell run after HUBSET of the four Table 30 words; the program's tolerance is 0 at K = 1 and 2K − 1 at K > 1, and every difference was 0 (equal exactly in 19 of 19 cells).
- **not tested:** the state after a power-on reset without a load, or after a flash boot; whether the loader or the reset sets them; other phases at taps 19 and 22; filt1's tap-5 lags against filt0's (no registered comparison).

*Controls:* the DEF cells read the expected tap-0 lag (filt0: 3, L564-567); CAR in all 38 AF/DEF runs; SEL for each filter; CTLT3. The DEF cells for filt1-filt3 have no model verdict (NO PREDICTION, L569-L573); the AF = DEF comparison needs none. That the DEF words land is shown by SEL (the RR and length fields) and T3 (the tap field, filt1-3).
*Support:* single-run; re-derived by a second reader 2026-11-13 (`pn-second-read.md`).
*Verdicts:* execution completed · observation AS FOUND = TABLE 30 DEFAULT for filt0..3 · conformance consistent with SD:2794-2847 (defaults on reset); the reset is taken from the RAM-load path (`pn-review-1.md` N7), not shown by this run
*Status:* accepted
*How proven:* as EF-225; log L35-L53, L478-L496 (DEF rows #443-#461), L574-L577.
*Result:* `AF filt1 as found at program start vs set to Table 30: cells 11, equal 11, differ 0, no reading 0: AS FOUND = TABLE 30 DEFAULT` (and filt0 2/2, filt2 3/3, filt3 3/3); raw `RAW #6 AF f1 L1 T5 ph8 … lag 96 96 96 96` = `RAW #449 DEF f1 L1 T5 ph8 … lag 96 96 96 96`; `RAW #17 AF f3 L3 T22 ph2097152 K32768 … lag 33521664 33521664` = `RAW #460 DEF …`.

### EF-228 · In a 32-pin streamer capture, the wrap-around groups follow lane n = P((8·%ppp + n) mod 64) at every lane that holds a driven pin: `%101` puts P40..P47 in lanes 0..7 and P0..P7 in lanes 24..31, `%110` puts P0..P7 in lanes 16..23, `%111` puts P0..P7 in lanes 8..15; a 1-pin `%pppa` capture at `%101` reads P(40 + offset), equal to 32-pin lane k; at `%110` and `%111` the 1-pin offsets 0..7 do not read P0..P7 — `CONFIRMED`
*KB:* `architecture/streamer/pin-selection.yaml` (`pin_groups` lines 54-64; `one_pin_mapping.note` lines 95-98); `architecture/streamer/pin-capture.yaml` (`lane_order`, lines 101 and 176)
*Kind:* conformance (the group table) · characterization (the order within the group, and the 1-pin offsets)
*Relation to the documents:*
- Agrees with SD:1443-1452 ("The selection wraps around": `101 = select pins 7..0, 63..40`, `110 = 15..0, 63..48`, `111 = 23..0, 63..56`), read in the same highest-lane-first order as the rows `000 = select pins 31..0` … `100 = 63..32`, which the controls show is the hardware's order for those rows.
- It excludes reading the wrap rows with the low-pin segment in lanes 0 upward (LOW).
- SD:1454 gives the 1-pin field only as "lower-order %p bit(s) in D[19:19..17] are used to further resolve the pin number(s)".
- Served: "Not documented: the offset order within the wrap-around groups %101..%111" (`pin-selection.yaml:97-98`).

*Applicability:* as EF-225 (`.bin` 28,802 bytes, SHA-256 `49af4e0f770ee88c5447de2d45410e9023f1229b6572a7503d9301068163c269`, log `debug_261113-102946`). N4 pins: P0-P7 and P32-P47 driven as plain pins; the 32-pin capture reads every pin as input only; 1:16 sampling, 16 samples (32-pin) / 64 samples (1-pin), static levels; P8-P31 and P48-P63 only read.
*Coverage:*
- 24 driven pins (P0-P7, P32-P47) each carry a 5-bit code and its complement over 10 patterns.
- 32-pin captures at `%ppp` = 0..7; 1-pin captures at `%000, %100, %101, %110, %111`, offsets 0..7.
- The 1-pin `%101` offsets 0..7 reach P40..P47, all below 64, so no 1-pin capture here exercises the wrap; the 1-pin `%101` reading shows the offset counts from pin 40 = 8·%ppp and excludes LOW. The wrap itself is measured only in the 32-pin captures.
- **not tested:**
  - which pin occupies a lane that holds none of the rig's pins (32-pin `%101` lanes 8..23, `%110` lanes 0..15 and 24..31, `%111` lanes 0..7 and 16..31, and the 1-pin `%110` / `%111` offsets), so which pin is there, including base + offset (P48 + k, P56 + k), is not tested: any pin other than the 24 driven ones reads the same;
  - 2-, 4-, 8- and 16-pin modes at the wrap groups; output modes at the wrap groups;
  - the `%a` bit; sample rates other than 1:16.

*Controls:* N4CTL:
- 32-pin `%000..%100` read lane n = P(8·%ppp + n) at every driven pin, with no rig code in any other lane. Together they place driven pins in all four lane octets.
- 1-pin `%000` / `%100` offset k = P(k) / P(32 + k).
- No over-run in any capture; no capture late; every pattern run done.

*Support:* single-run; re-derived by a second reader 2026-11-13 (`pn-second-read.md`).
*Verdicts:* execution completed · observation WRAP for 32-pin `%101`, `%110`, `%111`; 1-pin `%101` WRAP with OFFSET k = 32-PIN LANE k at 8 offsets; 1-pin `%110`, `%111` LOW EXCLUDED, NOT COMPARED · conformance satisfies SD:1450-1452 read highest-lane-first, at the lanes that hold a driven pin
*Status:* accepted
*How proven:* as EF-225; log L579-L599 (raw), L601-L622.
*Result:* `MAP 32P %101: 0:P40 … 7:P47 8:- … 23:- 24:P0 … 31:P7`; `MAP 32P %110: … 16:P0 … 23:P7 …`; `MAP 32P %111: … 8:P0 … 15:P7 …`; `MAP 1P  %101 offsets: 0:P40 … 7:P47`; `N4 32-pin %101 (WRAP 0 over 16 driven-pin lanes, LOW 1 over 16; 0 = fits): WRAP (lane n = P((8*ppp + n) mod 64))`; `N4 1-pin  %110 … LOW EXCLUDED - NO DRIVEN PIN AT ANY OFFSET (base + offset not testable: P48..P63 undriven) | NOT COMPARED (no driven pin at any offset, in either capture)`; `N4CTL PASSED`.
### EF-229 · In `%10101` with Y = %00 (A and B on one pin), X counts clocks from the start of the measurement and Z holds only the time inside periods, so a first measurement whose first period starts late is shorter than X: with X = 1100 and a 256-clock source whose first rise came about 130, 738 and 3138 clocks after DIRH, Z read 1024, 512 and 256 (the pre-registered ceil((X − s)/T)·T for s < X; one whole period for s > X); the measurements after the first read 1280 = ceil(X/T)·T — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-10101-count-ticks-in-x-clocks.yaml` (:41 z_register, :45 in_flag, :6, :12, :24, :32); VO-J-082 (M3a)
*Kind:* characterization
*Relation to the documents:* silent. `silicon-doc-text.txt:4233` gives X as "the minimum number of clock cycles to track periods for". `:4244` says "until X clock cycles elapse and then any period in progress completes". Neither says whether X counts from the start or within periods, nor what happens when no period is in progress. Search record: VO-J-082. Served :41 says "Not documented".
*Applicability:* Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers; 20 MHz crystal, 200 MHz; VIO of the P0-P7 group as the Edge supplies it, not measured; pins P3-P6 configured or driven by the rig; `pnut-ts` v1.55.12 `-d`; `.bin` 33,434 bytes, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`, built from commit `65e67b23` (the log carries size and mtime; the hash is the container file's, equal to a rebuild); loaded to RAM as load 3 of five on 2026-11-13, after P-E and P-F, with no power-cycle; every arm writes its own configuration; log `debug_261113-102930`. Measuring pin P4 `P_COUNTER_TICKS | P_PLUS1_A | P_PLUS1_B` (`$1100_002A`), A = B = P5; P5 `P_NCO_FREQ | P_OE`, X = 1, Y = `$0100_0000` (T = 256 clocks, 50 % duty); Y of P4 written while DIR low (EF-097).
*Coverage:* Y = %00 with the source started 2000 clocks before DIRH (E), at 600 clocks after (L) and at 3000 after (LL, beyond X); four measurements each, read with RDPIN at IN; Y = %01, %10, %11 with the source early and at 600 (characterization: Z below X in 4 of 6 arms; with Y = %01 Z was below X in every measurement (E arm: 640); with %10 and %11 only in the late-start first measurement). **not tested:** other X or T (only X = 1100, T = 256); a first rise before the boundary s = 76 (here Z would be ≥ X; not run); a source with a duty other than 50 %; A and B on different pins with Y ≠ %00; X near or below T; Z near the `$80000000` limit; modes `%10110` and `%10111`; a restart on the RDPIN acknowledge was not pre-registered (measurements 2-4, 1280 back to back, are consistent with SD:4244's new measurement beginning at completion); first-rise times other than the three listed.
*Controls:* CTL M3a (model-free): every Y = %00 arm gave four measurements, the fourth 1280 (k·T, k = 5) in every repeat (L148). Premises in all 27 runs: c_pre 0, ts present (late arms), s1 present, c_post 128 (the source ran: 128 of 256 reads high). Each W cell is separable: the prediction is constant over the s range [s1 − p − 4, s1 + 16] and differs from PM = 1280. The P model (Z = 1280) is excluded by all three arms.
*Support:* single run, 3 repeats per arm, identical except where stated (E rep 1's first event time differs by one poll period, 1186 against 1154, with z identical); re-derived by a second reader 2026-11-13 (`pm-second-read.md`), agrees.
*Verdicts:* execution completed · observation z1 < X in 3 of 3 Y = %00 arms (W, W, first-period-only); z2..z4 ≥ X; gap modes Z < X in 4 of 6 · conformance not applicable.
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pm-smart-pin-modes.spin2`; log `debug_261113-102930`, L121-160.
*Result:* `VERDICT M3a-late (VO-J-082, the served case: z1 of Y=%00 E, L, LL): Z CAN BE LESS THAN X (z1 < X in 3 of 3 arms read); model: X COUNTS WALL CLOCKS FROM THE START, a late first period completes it`; raw `RAW M3a-Y%00-E 2 c_pre 0 ts none s1 162 n 4 z 1024 1280 1280 1280 t 1154 2448 3742 5004 loops 156 tend 5004 c_post 128`; `RAW M3a-Y%00-L 1 … ts 602 s1 770 n 4 z 512 1280 1280 1280 t 1250 …`; `RAW M3a-Y%00-LL 1 … ts 3002 s1 3170 n 4 z 256 1280 1280 1280 t 3394 …`.

### EF-230 · In `%11010` (ADC scope), PASM2 `RQPIN` and `RDPIN` returned Z with bits 31..8 zero in every read of ten configurations (digital, GIO, VIO, 1x at both rails, no input mode, undriven): only the 8-bit sample (the Spin2 methods return C in bit 31) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11010-adc-scope-trigger.yaml` (:134); VO-J-082 (M3b)
*Kind:* characterization
*Relation to the documents:* silent on the upper bits; consistent with `silicon-doc-text.txt:4546`, which names only the 8-bit sample: "RDPIN/RQPIN always returns the 8-bit sample, along with the 'armed' state in the C flag". Served :134 says "Not documented: the contents of Z bits above the 8-bit sample".
*Applicability:* as EF-229 (`.bin` 33,434 bytes, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`, log `debug_261113-102930`); P4 in `%11010`, X = `$C040` (B 48, A 16, 68-tap); 1 ms ADC settle after DIRH (1,000 clocks for O-FH / O-FL).
*Coverage:* 10 configurations x 3 repeats x (one RQPIN, 64 RQPIN WC 102 clocks apart, one RDPIN WC). Samples span 0..255 (means 0, 45, 46, 214, 215, 255). PASM `RQPIN` / `RDPIN` give Z itself; the Spin2 methods put C in bit 31 (`spin2` v55). **not tested:** a triggered state (no arm triggered: constant inputs); the 45- and 28-tap filters; GETSCP and the scope data pipe; other X trigger values; Z read while the sample changes quickly.
*Controls:* CTL M3b ADC (R-GIO 45 + 64 ≤ R-VIO 214, both in 8..247) and DIGITAL (C-DH 255 constant, C-DL 0 constant) PASS (L191-192). The C flag agrees with Table 35 in 10 of 10 arms (64 of 64 when the mean < 64, else 0; L195-204): characterization only. The need screen cut per-mode C (M1), so it is not for serving.
*Support:* single run, 3 repeats per arm, identical except where stated; re-derived by a second reader 2026-11-13 (`pm-second-read.md`), agrees.
*Verdicts:* execution completed · observation bits 31..8 zero in every read · conformance not applicable (no documented claim).
*Status:* accepted
*How proven:* as EF-229; log `debug_261113-102930`, L161-204.
*Result:* `VERDICT M3b-Z (VO-J-082): BITS 31..8 ZERO IN EVERY READ (RQPIN and RDPIN, every arm)`; `RAW C-DH 1 first $0000_00FF last $0000_00FF … OR $0000_00FF`; `RAW R-VIO 1 first $0000_00D7 … OR $0000_00DF AND $0000_00D0 min 213 max 217 sum 13752 mean 214 C1 0`.

### EF-231 · In `%11010` (ADC scope) with no ADC input mode in the WRPIN word (M[12:10] = %000), the samples follow the pin's logic level, not the ADC: a pad held high / low by the pin's own output read 255 / 0, as the digital references did; with `P_ADC_1X` the same pad levels read 215 / 46, within 1 of the VIO / GIO references (214 / 45); an undriven pad read its pre-charge level (255 / 0) within about 44 µs of release — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11010-adc-scope-trigger.yaml` (:135, :127, :54); VO-J-082 (M3b)
*Kind:* characterization
*Relation to the documents:* silent. The `%11010` text (`silicon-doc-text.txt:4509-4548`) speaks of "the incoming ADC bit" and states no input-mode requirement. Search record: VO-J-082. Served :135 says "Not documented: whether the scope mode needs the ADC input mode set separately".
*Applicability:* as EF-229 (`.bin` 33,434 bytes, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`, log `debug_261113-102930`); P4 X = `$C040`; pad levels set by P4's own output with `P_OE` (OUT 1 / 0), or by P5 through `P_PLUS1_A` for the digital references.
*Coverage:* `P_ADC_SCOPE | P_ADC_1X | P_OE` OUT 1 / 0 (R-1XH 215, R-1XL 46); `P_ADC_SCOPE | P_OE` OUT 1 / 0 (O-H 255, O-L 0); `P_ADC_SCOPE | P_ADC_GIO` (45) and `| P_ADC_VIO` (214); `P_ADC_SCOPE | P_PLUS1_A` with P5 high / low (C-DH 255, C-DL 0); `P_ADC_SCOPE` alone, undriven, P4 pre-charged high / low (O-FH 255, O-FL 0, read within about 44 µs of release: characterization). Only two M settings were compared: none, and 1x (GIO and VIO as references). **not tested:** M[12:10] values other than %000 and the ADC modes 1x / GIO / VIO (3x..100x, FB modes); an external analogue level between the rails; an undriven pad held longer than 44 µs; other filters; other pins or groups.
*Controls:* CTL M3b ADC and DIGITAL PASS (L191-192). Rail premise per side: |R-1XH − R-VIO| = 1, |R-1XL − R-GIO| = 1, both ≤ 12; R-1XH separates from DH (40 ≥ 12). Repeats within ±1.
*Support:* single run, 3 repeats per arm, identical except where stated; re-derived by a second reader 2026-11-13 (`pm-second-read.md`), agrees.
*Verdicts:* execution completed · observation DIGITAL both sides → NEEDED; O-F FOLLOWS THE PRE-CHARGE · conformance not applicable.
*Status:* accepted
*How proven:* as EF-229; log `debug_261113-102930`, L161-194, L205.
*Result:* `VERDICT M3b-input (VO-J-082): high O-H 255 R-1XH 215 DH 255 R-VIO 214 DIGITAL; low O-L 0 R-1XL 46 DL 0 R-GIO 45 DIGITAL -> NEEDED (without it the scope filters the pin's logic state)`; `M3b O-F (…): means 255/0 -> FOLLOWS THE PRE-CHARGE (the floating pad's logic level is filtered)`. An ADC input mode is needed for the ADC to be sampled (tested: none against `P_ADC_1X`).

### EF-232 · In NCO duty `%00111`, as in NCO frequency `%00110`, a phase written with WXPIN in X[31:16] while DIR is low is in force after DIRH: with base period 100, Y = 2^28 and phase `$C000`, the first IN came 416 clocks after the Y write whether the phase was written in reset or after DIRH, against 1616 with no phase, and the pad agreed — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00111-nco-duty.yaml` (:26); `architecture/smart_pins.yaml` (:476, and :475 for `%00110`); `language/spin2/methods/wxpin.yaml` (:147); VO-J-083 (M5)
*Kind:* characterization (`%00111`) · conformance (`%00110`)
*Relation to the documents:*
- `%00111`: silent. `silicon-doc-text.txt:4023` gives the phase write without "even during reset", and `:4031` says "Z is set to zero" during reset; served :26, SP:476 and wxpin :147 say "Not documented". The phase written 50 clocks into reset survived to DIRH, so the zeroing SD:4031 describes did not overwrite it in this sequence.
- `%00110`: agrees with `:4006` ("even during reset").
- Neither mode separates the documents' "Z[15:0] set to zero" (`:4014`) from the hardware manual's "Z set to zero" (SP:475) during reset. The test shows only that the phase is in force after release, not Z's internal value while DIR is low.

*Applicability:* as EF-229 (`.bin` 33,434 bytes, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`, log `debug_261113-102930`); P4 `P_NCO_DUTY | P_OE` / `P_NCO_FREQ | P_OE`, pad read on P3 (`P_PLUS1_A`).
*Coverage:* per mode, arms N (no phase), A (phase written after DIRH, the positive control), K (phase written in reset); each run starts from a scrub: run, phase 0 after DIRH, Y = 0, back to reset (`S:2252-2258`). IN timed from the Y write; pad first high; second IN after AKPIN. **not tested:** other phases, base periods or Y; a phase written in reset and then WXPIN again in reset; a phase written before the WRPIN; a WRPIN while DIR is high; a WXPIN issued before reset is entered (DIR high, WXPIN, DIRL, DIRH); write times other than 50 clocks into reset and 50 before DIRH; two pins phased against each other (EF-019).
*Controls:* gate per mode: fN − fA = 1200 ≥ 4B; overflow period 1582 equal in N, A, K; IN in every run (L76, L86). The scrub rules out a phase left by an earlier arm (N reads 1616).
*Support:* single run, 3 repeats per arm, identical in every repeat; re-derived by a second reader 2026-11-13 (`pm-second-read.md`), agrees.
*Verdicts:* execution completed · observation KEPT on IN and on the pad, both modes · conformance `%00110` satisfies SD:4006; `%00111` not applicable.
*Status:* accepted
*How proven:* as EF-229; log `debug_261113-102930`, L67-86.
*Result:* `M5 %00111: IN fN 1616 fA 416 fK 416 -> KEPT; pad pN 1496 pA 296 pK 296 -> KEPT; READING KEPT`; `M5 %00110: IN fN 1616 fA 416 fK 416 -> KEPT; pad pN 704 pA 8 pK 8 -> KEPT; READING KEPT`.

### EF-233 · Synchronous serial transmit `%11100 | P_OE` with no B selector (B = the pin's own read state), primed in reset with the 8-bit word `$A5` (continuous mode), shifted once and then stopped: the pad went to bit 0 (1) at release, that rise on its own pad shifted out bit 1 (0), and nothing moved in the next ~37k clocks; no IN — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml` (:26); `architecture/smart-pins/spi-implementation-guide.yaml` (:23-24, :30-34 `default_example`, :42-43); VO-J-084 (M6)
*Kind:* characterization
*Relation to the documents:* silent. `silicon-doc-text.txt:4644` says each bit goes out "two internal clock cycles after registering a positive edge on the B input". The B selector default is "this pin's read state" (`:3736`, `:3748`). Nothing describes the own-pin case. Search record: VO-J-084.
*Applicability:* as EF-229 (`.bin` 33,434 bytes, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`, log `debug_261113-102930`); P4 `P_SYNC_TX | P_OE` (`$78`), X = `%0_00111` (continuous, 8 bits), W1 `$A5` written in reset, W2 `$3C` after DIRH; pad sampled on P3 2048 times (about 18 clocks apart).
*Coverage:* one word pattern (`$A5`: b0 = 1, b1 = 0), an 8-bit word in continuous mode. **not tested:** words with b0 = 0 or b1 = 1; 1-bit words (X[4:0] = 0), which complete on a single shift; a window beyond ~37k clocks (2048 samples × ~18); start-stop mode (X[5] = 1); `P_INVERT_B` (negative edge) with the own pin; other word lengths; TT other than %01.
*Controls:* the CTL M6 TX gate. TX-K+ (`P_PLUS1_B`, 16 rising clock edges on P5) gives 9 pad transitions ending at 0 with IN: exactly the change count of `$A5` then `$3C`, so W1 and W2 were sent (EF-090). TX-K− (B = P5, no clock) holds the pad at W1's LSB with 0 transitions. So neither the release nor the W2 write shifts by itself, and the only B edge in TX-S is its own pad's rise. Premise: c_pre 0, the pad low in reset (SD:4660).
*Support:* single run, 3 repeats per arm, identical; re-derived by a second reader 2026-11-13 (`pm-second-read.md`), agrees.
*Verdicts:* execution completed · observation ONE SHIFT ON ITS OWN RELEASE RISE (first 1, 1 transition, last 0, IN 0, x 3) · conformance not applicable.
*Status:* accepted
*How proven:* as EF-229; log `debug_261113-102930`, L87-97.
*Result:* `M6 TX-S (no B selector): ONE SHIFT ON ITS OWN RELEASE RISE, IN 0`; `RAW TX-S 1 c_pre 0 first 1 transitions 1 last 0 IN 0`; `RAW TX-K- 1 c_pre 0 first 1 transitions 0 last 1 IN 0`; `RAW TX-K+ 1 c_pre 0 first 1 transitions 9 last 0 IN 1`.

### EF-234 · Synchronous serial receive `%11101` with no B selector is clocked by the pin's own read state when the pin's own output moves its pad: with `P_OE` and OUT pulsed 8 times it received the 8 bits on its A input (`$A5` from P5) with IN; with A also its own pad it received `$00` sampling before the edge (X[5] = 0) and `$FF` at the edge (X[5] = 1). With the own pad undriven (no `P_OE`) no B edge reached it and no claim is made (NOT OBSERVABLE) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11101-sync-serial-receive.yaml` (:26); `architecture/smart-pins/spi-implementation-guide.yaml` (:23-24, :42-43); VO-J-084 (M6)
*Kind:* characterization (own-pin B) · conformance (X[5] sample position, SD:4671, :4673)
*Relation to the documents:* silent on the own-pin case (as EF-233). The X[5] readings agree with `silicon-doc-text.txt:4671` ("the A input sample just before the B input edge was registered") and `:4673` ("coincident with the B edge being registered").
*Applicability:* as EF-229 (`.bin` 33,434 bytes, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`, log `debug_261113-102930`); P4 `P_SYNC_RX | P_PLUS1_A | P_OE` (`$1000_007A`, RX-b) and `P_SYNC_RX | P_OE` (`$7A`, RX-c0 / RX-c1), X = `%0_00111` / `%1_00111`; data on P5 (RX-b); own pad pulsed by `OUTH` / `OUTL`, 20 clocks per phase.
*Coverage:* 8-bit words; one data pattern (`$A5`); A = P5 or A = own pad. **not tested:** an undriven own pad (RX-a: no B edge, NOT OBSERVABLE, grounds nothing); other word lengths or patterns; `P_INVERT_B`; faster own-pad clocking.
*Controls:* CTL M6 RX: RX-K+ (B = P6, A = P5) received `$A5` with IN in every repeat; RX-K− (no clock) raised no IN (L116). Premise (lesson 3): the own pad read 1 after each of 8 OUT highs and 0 after each low, in every run of RX-b / c (L107-115). Z's low byte changed from `$00` to `$A5` in RX-b, so 8 bits shifted in. IN does not carry over between runs (RX-K− and RX-a read IN 0 after RX-K+ read IN 1), while Z does, so each run's IN is that run's own.
*Support:* single run, 3 repeats per arm, identical; re-derived by a second reader 2026-11-13 (`pm-second-read.md`), agrees.
*Verdicts:* execution completed · observation WORD OF THE PATTERN; ZEROS; ONES · conformance satisfies SD:4671 / :4673 for the sample position.
*Status:* accepted
*How proven:* as EF-229; log `debug_261113-102930`, L98-120.
*Result:* `M6 RX-b: WORD OF THE PATTERN, byte $A5`; `M6 RX-c0: ZEROS, byte $00`; `M6 RX-c1: ONES, byte $FF`; `RAW RX-b 1 IN 1 Z $A5A5_A5A5 byte $A5 pad-hi-after-high 8 pad-hi-after-low 0`.

### EF-235 · The NCO frequency `%00110` mean output period is X·2^32/Y clocks: over N rise-to-rise periods, measured by `%10011` on the neighbouring pin, the time equalled floor(N·X·2^32/Y) clocks exactly in 31 of 31 cells (X 1, 2, 3, 10, 100, 1000; Y `$0001_0000` to `$7FFF_FFFF`; periods 8 to 655,360 clocks); the X + 1 and doubled-Y models fit no cell with X ≥ 2 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml` (:20, :164; the example's `calc_nco_value` :70-72, Y = freq·X FRAC clkfreq, is the same relation); VO-J-085 (M9)
*Kind:* characterization
*Relation to the documents:* silent. `silicon-doc-text.txt:4004-4012` gives the mechanism (X[15:0] base period, Y added into Z each base period, output = Z[31]) and no formula. Search record: VO-J-085. Served :20 / :164 say "Not documented: a stated output-frequency formula".
*Applicability:* as EF-229 (`.bin` 33,434 bytes, SHA-256 `e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`, log `debug_261113-102930`); source P4 `P_NCO_FREQ | P_OE` (`$4C`), X written with phase 0, Y after DIRH; meter P5 `P_PERIODS_TICKS | P_MINUS1_A | P_MINUS1_B` (`$7700_0026`), Y = %00, X = N periods; the second of two measurements read.
*Coverage:* 31 cells (`S:2096-2126`; the header's rule would keep 36: Y = `$2000_0000` was run only at X = 1), 3 repeats each. **not tested:**
- a Y whose 2^32/Y is far from an integer: every Y run has 2^32/Y within 2.8·10^-8 (relative; `$0123_4567`, the others within 1·10^-9) of 2, 4, 8, 12, 64, 225 or 65536, so the period-to-period variation of a fractional ratio was not exercised;
- single-period lengths (only totals over N, so the period is a mean);
- Y above `$7FFF_FFFF`;
- periods below 8 clocks;
- X = 0 or X[15:0] above 1000;
- a nonzero phase.

*Controls:* CTL M9: P4 toggled by the cog at half-periods 2, 37, 100 and 5000 clocks was measured as N·2·half exactly with IN, every repeat (L206-218). So the `%10011` chain is exact from 4-clock periods up.
*Support:* single run, 3 repeats per arm; z1 = z2 in 92 of 93 runs (one differs by 1 clock); re-derived by a second reader 2026-11-13 (`pm-second-read.md`), agrees.
*Verdicts:* execution completed · observation set `%1000` (X ≥ 2) and `%1001` (X = 1, where M0 = M3) in every cell; AND `%1000` → M0; back-to-back in every cell (characterization) · conformance not applicable.
*Status:* accepted
*How proven:* as EF-229; log `debug_261113-102930`, L206-343.
*Result:* `VERDICT M9 (VO-J-085): READING M0 X*2^32/Y (consistent %1000 of M0 M1 M2 M3; cells read 31 of 31; cells with no model 0)`; `RAW M9-X1000-Y$4000_0000 1 N 2097 z1 8388000 z2 8388000 … set %1000`; `RAW M9-X3-Y$0123_4567 1 N 6213 z1 4193775 z2 4193775 … set %1000`.
### EF-236 · On a USB host pair's own receiver, error bit [6] was set by an end-of-packet SE0 of 4 bit periods and not by one of 3: after a state-written SOP and byte `$A5`, an SE0 of 1, 2 or 3 bit periods followed by J left [6] clear, and an SE0 of 4, 5 or 8 bit periods set it, at baud 3932 (WXPIN `$CF5C`) and at baud 491 (`$81EB`) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`z_register.bits` [6], line 77; `status_word_variant`, line 84)
*Kind:* conformance (documents-conflict decided)
*Relation to the documents:* documents-conflict.
- `silicon-doc-text.txt:4623`: "[6] error - cleared on SOP, set on bit-unstuff error or EOP SE0 > 2 bit periods or SE1".
- `p2-hardware-manual-text.txt:1507`: "set on bit-unstuff error, EOP SE0 > 3 bits, or SE1".
- The chip matched HM:1507 and contradicted SD:4623's "> 2 bit periods", in the tested domain.

*Applicability:* Rev C P2, one board, P2 Edge, 200 MHz from the 20 MHz crystal (`_clkfreq`), host mode (D[15] = 1), pins P0 (DM) and P1 (DP) driven and P2 / P3 read only; VIO: the Edge board's default pin supply, not measured (digital pad reads); `pnut-ts` v1.55.12 `-d`; RAM load with no power-cycle before or between the loads (operator). V2 program: `.bin` 30,138 bytes, SHA-256 `400a8b7efc3d4c50e0beeb1f171a995a9d1a7d5a75250b7f0c3326767b98a1e0`, commit `435ce3c1`; log `debug_261113-103048`, 2026-11-13 10:30:48, load 5 of Visit 2; bare board, nothing attached (the logs carry the size only; the hash is the rebuild's, equal to the container `.bin`).
*Coverage:*
- P0/P1 own receiver (the pair senses its own output, SD:4614), nothing attached.
- Stream J×12, sync K J K J K J K K, `$A5` in NRZI, SE0 × n, J×12, each state written by WYPIN, paced by the DP IN, one bit per state (STREAM premise).
- n = 1, 2, 3, 4, 5, 8; 3 repeats per cell; both bauds: 36 runs.
- SE0 measured on the pads: FS 12-18, 30-36, 48-54, 66, 84, 132-138 clocks; LS 130, 260, 390, 520, 650, 1066-1092 clocks.
- Printed, not judged: [6] first seen 3.3-4.0 bit periods after the SE0 began on the pads (FS 60-66 clocks, LS 442-468), while the pads still read SE0 in 17 of 18 SET runs and at the first J sample in one (FS n4 r3); [6] still set at the window end after ≥ 12 bits of J in 18 of 18 SET runs. n1 CLEAR at both speeds (characterisation; both documents allow either).
- Printed, not judged: EOP-in [5] is set at the SE0 for every n, n1 included.
- **not tested:**
  - an SE0 between 3 and 4 bit periods (states are whole bits);
  - the transmitter's own EOP made longer than its 2 bits;
  - device mode; other bauds and system clocks; the words `$8F5C` and `$C1EB`;
  - a line driven by another device;
  - the SE1 cause of [6];
  - what clears [6] (one SOP per run, every run a fresh start);
  - the pad-to-status latency (not calibrated, design §7 risk 6).

*Controls:*
- UNSTUFF (K×8, an unstuffed `$FF`: a bit-unstuff error under both documents) reads [6] SET, 3 / 3 per speed.
- The hardware packet decodes `$A5 $5A $3C $C3`, 3 / 3 per speed. Its automatic-EOP SE0 (FS 30-36 clocks, LS 260, about 2 bits) leaves [6] 0 at the J after it and at the end.
- G1-SOP (SOP-in before the SE0, first byte `$A5`, [6] 0 just before the SE0) held 36 / 36.
- STREAM held 150 / 150; MON 3 / 3; J pad code self-calibrated (%10 FS, %01 LS) in every run.
- PACING: no STREAM failure, HUNG or SYNC retry.

*Support:* single-run (one load), 3 repeats per cell; re-derived by a second reader 2026-11-13 (`pg-second-read.md`), who found every cell equal to the first reader's.
*Verdicts:* execution completed · observation n1, n2, n3 CLEAR; n4, n5, n8 SET; UNSTUFF SET; at both bauds · conformance satisfies HM:1507, violates SD:4623.
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pg-usb-status-start.spin2`; log `debug_261113-103048`, L47-109 (FS), L281-343 (LS), L587-593, L612-614, L626-632, L651-653.
*Result:*
- `FS VERDICT G1 (VO-J-087; SD:4623 vs HM:1507): HM (> 3 BIT PERIODS): [6] set at an EOP SE0 of 4 bits, not 3` (L613), and the same at LS (L652).
- Raw FS n3 r1 `138:$A5A4 146:$A5A1 166:$A589` (L75).
- Raw FS n4 r1 `136:$A5A4 145:$A5E4 147:$A5E1 167:$A5C9` (L84).
- Raw LS n4 r1 `218:$A5A4 234:$A5E4 239:$A5E1 275:$A5C9` (L318).

### EF-237 · On a USB host pair's own receiver, status bits [2], [1] and [0] (SE0, K, J) follow the line: each was set within 2 bit periods of its state reaching the pads, for holds of 1, 2, 6, 7, 8 and 12 bit periods; bit [3] is a steady-state bit, set 7.4 to 7.9 bit periods after the last line change reached the pads, on J, K and SE0 alike, with no SE1 driven, and cleared at the next change — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (lines 80-83; `status_word_variant`, line 84; `packet_complete`, line 70)
*Kind:* conformance (documents-conflict decided)
*Relation to the documents:* documents-conflict.
- `silicon-doc-text.txt:4626-4629` ("[3] steady state - cleared on DP/DM state change, set on 7 bit periods of no change", "[2] SE0 in - high when DP/DM state is SE0", "[1] K in - high when … K", "[0] J in - high when … J") against `p2-hardware-manual-text.txt:1510-1513` ("[3] SE1 in (illegal) - cleared on !SE1, set on 1+ bits of SE1", "[2] … set on 1+ bits of SE0", "[1] … set on 7+ bits of K", "[0] … set on 7+ bits of J").
- Agrees with SD for all four bits, and is consistent with HM:1511 for [2] at the pre-registered resolution (set within 2 bits; "at once" and "after 1 bit" are not separated).
- Contradicts HM:1512-1513's 7+ bits.
- Contradicts HM:1510 as a description of what sets [3] on a J, K or SE0 line. HM's SE1 clause itself is not tested: SE1 is cut (need screen G4).

*Applicability:* as EF-236 (V2: `.bin` 30,138 bytes, SHA-256 `400a8b7efc3d4c50e0beeb1f171a995a9d1a7d5a75250b7f0c3326767b98a1e0`, log `debug_261113-103048`).
*Coverage:*
- Holds J×12, X×n, J×12 for X = K and SE0, and K×12, J×n, K×12; n = 1, 2, 6, 7, 8, 12.
- Both bauds, 3 repeats: 108 runs. Classes in bits = clocks × baud / 65536.
- dS: FS 6-12 clocks, LS 52-78 clocks (0.36-0.72 bit), with the pad-to-status latency caveat. All IMM.
- [3]: s3 = 1 before every hold; set again inside holds of 8 and 12 bits (d3h FS 126-132 clocks, LS 988-1014: 7.4-7.9 bits); not inside holds of 1-7 bits; set 7.4-7.9 bits after every hold ends (d3p).
- Printed, not judged: the bit cleared 6-12 clocks (FS) and 52-78 clocks (LS) after its state left the pads.
- **not tested:**
  - SE1;
  - holds of 3-5 and 9-11 bits;
  - device mode; other bauds;
  - a line driven by another device;
  - whether a bit sets "at once" or "after 1 bit" (the IMM class, ≤ 2.0 bits, does not separate them);
  - the pad-to-status latency.

*Controls:*
- CTL G2 at n = 12 (where both documents agree): [2:0] = the held bit alone at the hold end, and the next state's bit alone at the window end, 9 / 9 per speed.
- G2-BIT0 premise 108 / 108; STREAM 108 / 108; MON; HWP.

*Support:* single-run (one load), 3 repeats per cell; re-derived by a second reader 2026-11-13 (`pg-second-read.md`).
*Verdicts:* execution completed · observation [1] and [0] FOLLOWS LINE, [2] SET WITHIN 2 BITS, [3] STEADY STATE (18 of 18 cells), at both bauds · conformance satisfies SD:4626-4629; violates HM:1512, :1513; violates HM:1510 as a description of [3] on J, K and SE0 lines (SE1 not tested); consistent with HM:1511 at the pre-registered resolution
*Status:* accepted
*How proven:* the V2 program (as EF-236); log `debug_261113-103048`, L110-271, L344-505 (rows), L586, L594-611, L615-618, L625, L633-650, L654-657.
*Result:*
- `FS VERDICT G2 bit [1] …: n1=IMM n2=IMM n6=IMM n7=IMM n8=IMM n12=IMM -> SD (FOLLOWS LINE): set within 2 bits at every n` (L615).
- `… bit [2] …: SET WITHIN 2 BITS (SD and HM agree)` (L616).
- `… bit [3] …: SD-like 18, HM-like 0, other 0, not read 0 of 18 -> SD (STEADY STATE): set 7 bits after the last change` (L618). LS the same (L654-657).
- Raw FS K n8 r1 `0:$0009 93:$0002 112:$000A 115:$0001 135:$0009` (L147).

### EF-238 · Starting a full-speed USB host pair with one `WRPIN #%1_11011_0` whose pin operand covers both pins, or with one `WRPIN` per pin in either order, gave the same start in all 15 compared fields, 3 of 3 repeats per arm: receiver status and pin INs after DIRH + 20,000 clocks and after a J + 4,000 clocks, the hardware packet's decode (`$A5 $5A $3C $C3`, EOP-in, [6] clear) and the end state; with the upper pin's `WRPIN` left at 0 the upper pin's IN never rose, the rig's SYNC failed in 3 of 3 and no packet was written or received — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`start_sequence`, line 43; `notes`, line 193; `wrpin_data`, line 21)
*Kind:* conformance (documents-conflict decided: both procedures hold)
*Relation to the documents:* documents-conflict.
- `silicon-doc-text.txt:4579` ("They can both be configured via a single WRPIN with D data of %1_11011_0") and `:4593` ("configure them both using 'WRPIN #%1_11011_0,bothpins'").
- `p2-hardware-manual-text.txt:1488` ("configured via WRPIN with identical D data") and `:1493` ("configure them each via WRPIN").
- Both procedures gave the same observed start.

*Applicability:* as EF-236 (V2: `.bin` 30,138 bytes, SHA-256 `400a8b7efc3d4c50e0beeb1f171a995a9d1a7d5a75250b7f0c3326767b98a1e0`, log `debug_261113-103048`); full speed (`$CF5C`) only.
*Coverage:*
- Arms BOTH (one WRPIN, pin operand P0 + 1 pin), EACH-LU (P0 then P1), EACH-UL (P1 then P0), each followed by WXPIN, DIRH, 20,000 clocks, record A, WYPIN J, 4,000 clocks, record B, a hardware packet, record C.
- The three arms run the same instructions (a conditional WRPIN not taken still costs 2 clocks, design §4).
- Compared fields: 7 byte count, 8-11 bytes, 12 EOP-in, 14 [6] at the J after the EOP, 15 [6] at the end, 16-21 records A, B, C (status and INA[3:0]), 22 sync. Field 13 (automatic-EOP SE0 clocks) is printed only and reads 30 or 36 in every arm.
- **not tested:**
  - low speed; other pairs; device mode;
  - a WRPIN per pin with different D data;
  - the two per-pin WRPINs with any gap or other instruction between them (they are consecutive instructions, S2:2344-2349);
  - the WRPIN placed after the WXPIN;
  - a WRPIN on a running pair (EF-093);
  - any timing inside the start (the fields are states, not times);
  - a start that is the pair's first since power-up (G3 ran after 150+ starts of the same pair, design §7 risk 7).

*Controls:*
- G3-POS: BOTH decodes 4 bytes, 3 / 3.
- LOWER (P0 alone in USB mode, P1 a plain pin driven low) differs from BOTH in fields 7-12, 14 and 18-22 in agreeing repeats: SENSITIVITY SHOWN. It has 0 bytes, status `$000C` throughout, B `$000C/%0000`, and the sync fails.
- This control shows the fields see a pair whose upper pin is not in USB mode. It does not show they would see a subtler difference.

*Support:* single-run (one load), 3 repeats per arm; re-derived by a second reader 2026-11-13 (`pg-second-read.md`).
*Verdicts:* execution completed · observation SAME (EACH-LU 15, EACH-UL 15 fields compared, no field NOT COMPARABLE); LOWER SENSITIVITY SHOWN · conformance satisfies both SD:4593 and HM:1493.
*Status:* accepted
*How proven:* the V2 program (as EF-236); log `debug_261113-103048`, L506-541, L658-676.
*Result:*
- `VERDICT G3 (VO-J-087; SD:4593 vs HM:1493): SAME: one WRPIN covering both pins and one WRPIN per pin (either order) gave identical agreeing fields (EACH-LU 15, EACH-UL 15 fields compared); LOWER: SENSITIVITY SHOWN` (L676).
- `G3 G3-BOTH r1: st=OK fields 4 165 90 60 195 1 36 0 0 12 1 9 11 49964 3 1` (L658).
- `G3 G3-LOWER r1: st=OK fields 0 none none none none 0 none none 0 12 1 12 0 12 0 0` (L667).

### EF-239 · With the baud field fixed, WXPIN D[14] alone exchanges the DP and DM levels of a driven J and K on a USB host pair: at baud 3932 and at baud 491 a driven J reads DP high, DM low (%10) with D[14] = 1 and DP low, DM high (%01) with D[14] = 0, a driven K the opposite and SE0 %00 in both; the host IDLE after the automatic EOP reads %00 with either D[14]; internal pad routing and jumpered pads give the same reading — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`wxpin_on_the_fly` "Not documented: the effect of D[14] alone", lines 40-41; `speed_idle_levels`, line 32; `x_register.D_14`, line 55; `caveat`, line 19; `detailed_description.sources`, line 13)
*Kind:* characterization; conformance for the known words (SD:4585)
*Relation to the documents:*
- Silent on D[14] alone with the baud fixed. VO-J-088's search: terms `D\.\[14\]`, `D\[14\]`, `full-speed`, `low-speed` in `silicon-doc-text.txt` and `p2-hardware-manual-text.txt`; control hit SD:4585.
- Agrees with `silicon-doc-text.txt:4585` (full-speed IDLE state "DM is low and DP is high", low-speed "DP is low and DM is high") read with `:4602` (J = "like IDLE, but driven") for EF-102's words. It agrees with :4585's "The DP/DM electrical designations can actually be switched by swapping 'low-speed' and 'full-speed' modes". No conflict with EF-102, which is not edited.
- Consistent with `:4583` / `:4599` (host IDLE: two 15k pull-downs): both pads read %00 at the window end; the pull-downs themselves are not measured.

*Applicability:* Rev C P2, one board, P2 Edge, 200 MHz from the 20 MHz crystal, host mode (D[15] = 1), pins P0 (DM) and P1 (DP) driven and P2 / P3 read only; `pnut-ts` v1.55.12 `-d`; RAM loads with no power-cycle (operator). Observer 1 is V2: `.bin` 30,138 bytes, SHA-256 `400a8b7efc3d4c50e0beeb1f171a995a9d1a7d5a75250b7f0c3326767b98a1e0`, commit `435ce3c1`, log `debug_261113-103048`, bare board, P2/P3 with A = relative -2 read state (`CFG_MON $6000_0000`), never driven. Observer 2 is V3: `.bin` 22,746 bytes, SHA-256 `eef10240264095d8f2fb91bcecf03d9b0f3969c7a38f2c23ede8ef67c0e5edb4`, commit `435ce3c1`, log `debug_261113-103309`, 2026-11-13 10:33:09, jumpers P0→P2 and P1→P3 and nothing else, P2/P3 as plain inputs through the jumpers. The logs carry the size only; the hashes are the rebuilds', equal to the container `.bin` files.
*Coverage:*
- Words W0 `$CF5C` (D14 1, baud 3932), W1 `$8F5C` (D14 0, 3932), W2 `$C1EB` (D14 1, 491), W3 `$81EB` (D14 0, 491).
- Stream J×12, K×12, SE0×12, J×12, then SOP `$A5 $5A` with automatic EOP.
- 3 repeats per word per observer: 24 runs.
- c0 = pad code at sample 0 (the driven J). STRUCT (J, K = c0 xor 3, SE0 %00, J) in 24 / 24. IDLE = pad code at the last sample.
- V2 also: pads at record A (after DIRH + 20,000, before any WYPIN) %00 in 12 / 12, and at record B equal to c0 in 12 / 12 (gated for W0 and W3; W1 and W2 printed, not gated, design §5A).
- Printed, not judged: the pair's own receiver read %010 in the K hold and %001 in the J hold for all four words in both programs. It calls its own driven J "J" whatever D[14], which is why D[14] cannot be seen from the status of a self-sensing pair (EF-102).
- **not tested:**
  - device mode (D[14]'s pull-up choice, SD:4583);
  - a device's view of the line;
  - bauds other than 3932 and 491, and other system clocks;
  - D[14] changed on a running pair (every run is a fresh start);
  - analogue levels (digital pad reads only);
  - the bit time of the D[14]-alone words;
  - how the host IDLE level is produced (pull-down presence or value);
  - a separate receiver's classification (EF-240).

*Controls:*
- V2: MON 3 / 3; G5 CTL IDLE CHANGE on W0 and W3 (A %00, then a complementary B) 6 / 6.
- V3: CONT 3 / 3, both polarities on both jumpers (a crossed jumper would read `%0110` / `%1001`); PADKNOWN.
- No stretched hold, no missing SOP pattern and no SYNC retry in either program.
- The two observers agree on TRANSMIT 3932, TRANSMIT 491, c0 of every word, IDLE and KNOWN WORDS.

*Support:* single-run per program (one load each); two observers in two programs, agree on every line; 3 repeats each; re-derived by a second reader 2026-11-13 (`pg-second-read.md`).
*Verdicts:* execution completed (both) · observation EXCHANGED at 3932 and at 491; IDLE %00 for every word; KNOWN WORDS SD:4585 AGREE · conformance satisfies SD:4585 for W0 and W3; not applicable for D[14] alone (documents silent).
*Status:* accepted
*How proven:*
- V2 program (`campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pg-usb-status-start.spin2`): log `debug_261113-103048`, L542-577, L677-688.
- V3 program (`campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pg3-usb-d14.spin2`): log `debug_261113-103309`, L30-69, L142-153.

*Result:*
- `VERDICT G5-V2 TRANSMIT baud 3932 (VO-J-088; SD:4585): c0(D14=1) %10, c0(D14=0) %01 -> EXCHANGED: D14 alone swaps the DP/DM levels of a driven J and K` (V2:L684), and baud 491 (V2:L685).
- `VERDICT G5 TRANSMIT baud 3932 …: … -> EXCHANGED …` (V3:L149), and 491 (V3:L150).
- `VERDICT G5-V2 IDLE …: W0=%00 W1=%00 W2=%00 W3=%00 -> IDLE %00 for every word` (V2:L687; V3:L152).
- `VERDICT G5 KNOWN WORDS: c0(W0 $CF5C) %10, c0(W3 $81EB) %01 -> SD:4585 AGREE` (V2:L688; V3:L153).
- Raw V2 W1 r1 `runs 1:91 2:33 0:34 1:33 …`, A `$000C/%0001`, B `$0009/%0111` (V2:L551).

### EF-240 · A USB sniffer pair (`WRPIN %0_11011_0`, TT %00, host, the driver's baud) reads as J the line state whose pad code is DP high (%10, read in the PAD runs) when its own WXPIN D[14] = 1, and as J the DM-high state (%01) when D[14] = 0, for every driver word (D[14] 1 or 0) at baud 3932 and 491, and reads SE0 as %100 in both — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`wrpin_data` sniffer sentence, line 21; `caveat`, line 19; `wxpin_on_the_fly` lines 40-41)
*Kind:* characterization
*Relation to the documents:*
- Silent on the receiver. SD:4585 / HM:1492 state only that the designations "can be switched by swapping" the modes. VO-J-088 search as in EF-239.
- Consistent with SD:4585's sentence; the documents state no receive rule to test against.

*Applicability:* as EF-239, V3 only (`.bin` 22,746 bytes, SHA-256 `eef10240264095d8f2fb91bcecf03d9b0f3969c7a38f2c23ede8ef67c0e5edb4`, log `debug_261113-103309`; jumpers P0→P2 and P1→P3).
*Coverage:*
- 4 driver words × sniffer D[14] 1 / 0 × 3 repeats = 24 runs.
- The sniffer's [2:0] is read 3 bits before its own SE0-in (≥ 9.6 / 9.1 bits into the driver's K hold), at mid-SE0, and 9 bits after (≥ 8.4 / 8.8 bits into the J hold). Past 7 bits, both documents have the J/K bit set.
- The line's pad code in the SNIFF runs is not read in those runs, because P2/P3 are in sniffer mode. It is the PAD arm's c0 for the same driver word, from separate runs of the same feeder code (pre-registered, design §5.2). The driver's own receiver reading J (%001) at the sniffer's J read point in 24 of 24 SNIFF runs supports that the driver held its J there.
- Printed, not judged: the sniffer decoded `$A5 $5A` only when its D[14] equalled the driver's (3 / 3 in each of W0 s1, W1 s0, W2 s1, W3 s0; 0 / 3 in each mismatched cell); the driver's own receiver read %001 at its J in 24 / 24.
- **not tested:**
  - a sniffer at a baud other than the driver's;
  - whether TT %00 USB pins apply the host pull-downs (design §7 risk 9);
  - device mode;
  - D[14] changed on a running sniffer;
  - why a mismatched sniffer does not decode (only DECODED / NOT is printed).

*Controls:*
- CONT 3 / 3; PADKNOWN.
- SNIFFOK (D14-agnostic: W0 and W3 each read SE0 %100 with complementary J/K under some sniffer setting, and some cell decodes): PASS.
- The sniffer guard did not abort (abort = 0, 24 / 24).
- The read points sit past 7 bits, where both documents agree, so G2's open question could not move the reading. EF-237 then measured J/K following the line within 2 bits anyway.

*Support:* single-run, one observer (V3), 3 repeats; re-derived by a second reader 2026-11-13 (`pg-second-read.md`).
*Verdicts:* execution completed · observation FOLLOWS D14 (D14 = 1 calls %10 J, D14 = 0 calls %01 J, all four words, both bauds) · conformance not applicable (documents silent).
*Status:* accepted
*How proven:* the V3 program (as EF-239); log `debug_261113-103309`, L70-141, L154-168.
*Result:*
- `VERDICT G5 RECEIVE sniffer D14=1 (VO-J-088): code called J per driver word: W0=%10 W1=%10 W2=%10 W3=%10` (L164).
- `… D14=0 …: W0=%01 W1=%01 W2=%01 W3=%01` (L166).
- `VERDICT G5 RECEIVE: FOLLOWS D14 (D14=1 calls DP-high J, D14=0 calls DM-high J; SD:4585)` (L168).
- `CELL SNIFF W0 $CF5C s14=0: [K %001 SE0 %100 J %010 self %001 n 0 dec 0] …-> NOT DECODED; SELF J` (L156).

## 2026-11 evidence-trust campaign — Visit 4 (silicon, 2026-11-13, re-runs of the held items)

Campaign [2026-11 — evidence trust](campaigns/2026-11-evidence-trust/README.md); the per-program list and the unexplained observations are in its [RESULTS.md](campaigns/2026-11-evidence-trust/RESULTS.md) ("Visit 4"). Visit 4 was four RAM loads on 2026-11-13: P-M (`debug_261113-154709`, 15:47:09), P-N (`debug_261113-154722`, 15:47:22), P-G's bare-board program (`debug_261113-155646`, 15:56:46) and, 1 min 29 s later, P-G3 with jumpers P0→P2 and P1→P3 (`debug_261113-155815`, 15:58:15). Same board and clock as Visits 1 to 3: Rev C P2 Edge, bare unless stated, 200 MHz from the 20 MHz crystal (`_clkfreq 200_000_000`), `pnut-ts` v1.55.12 `-d`. The programs were edited in place after Visits 2 and 3 and built from commit `9825e495`; the Visit-2 and Visit-3 entries stay reproduced by their own commits. The logs carry the `.bin` size and modification time, not a hash; the SHA-256 in each entry is the container `tests/*.bin`'s, equal to a fresh rebuild, and the downloaded image is tied to it by size and modification time. No power-cycle between the loads; every program writes its own configuration before reading. Every entry was derived from the raw log by a first reader and re-derived by a second reader on 2026-11-13, whose rulings (Part B) it carries; the two reads (`pm-`, `pn-`, `pg-` `analysis.md` and `second-read.md`) are in `engineering/analysis/2026-11-13-evidence-trust-v4-results/`. Filed here: P-M EF-241 .. EF-243, P-N EF-244 .. EF-247, P-G EF-248 .. EF-251. Not filed as entries: P-M's DOC cells (held Visit-2 item (i)), which are the shared Controls cited by EF-242 and EF-243, and its M4R ADC loading cells (held item (h)), which are EF-241's premise; P-G's repeats of EF-239 and EF-240 and the own-receiver reading, which are support lines in [`EF-INDEX.md`](EF-INDEX.md); the P-G rate cells (NO READING by design); the P-N INTERIM REPORT, which the FINAL REPORT supersedes. `SD:` is `silicon-doc-text.txt`, `HM:` is `p2-hardware-manual-text.txt`, `S:` the program's source line, `L` a log line (`B:L` the bare-board P-G log, `J:L` the jumper log).

### EF-241 · In the ADC smart modes `%11000`, `%11001` and `%11010` (word with `P_ADC_1X`) with DIR low, TT `%00` left P4's pad floating and TT `%01` held it low at both OUT levels: at TT `%00` a pad pre-charged high read high in 1024 of 1024 reads and a pad pre-charged low read high in 530–531 of 1024, at OUT 0 and OUT 1, the counts P4 gave in normal mode with `P_ADC_1X` and DIR low; at TT `%01` both pre-charges read 0 of 1024 at both OUT levels, while the ADC read state (P3) showed the ADC converting in every cell — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (:492, :493); `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml`, `architecture/smart-pins/smart-pin-11001-adc-external-clock.yaml`, `architecture/smart-pins/smart-pin-11010-adc-scope-trigger.yaml`; VO-J-083 (M4-out)
*Kind:* characterization
*Relation to the documents:* silent.
- `SD:3796-3797` gives TT x0 / x1 as output disabled / enabled "regardless of DIR", and the mode list (`SD:3806-3843`) marks `%11000`–`%11010` as not overridden; no text states the pad's level in reset for the ADC modes (VO-J-083's search record: no reset line for `%11000`–`%11011`, `%11101`, `%11111`).
- Served `smart_pins.yaml:492-493`: "Not documented: the state during reset."

*Applicability:* Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers (operator); 200 MHz (`_clkfreq`, 20 MHz crystal); VIO of the P0..P7 group as the Edge supplies it, not measured (it matters for the ADC counts); `pnut-ts` v1.55.12 `-d`; `.bin` 21,678 bytes, SHA-256 `3fc6edbeecfc6e222e4c5da4a50587d533963a75017fa9329b0b80cd8e16777c`, built from commit `9825e495` (the log carries the size and mtime; the hash is the container file's, equal to a fresh rebuild); loaded to RAM as load 1 of 4 in Visit 4, no power-cycle (operator); log `debug_261113-154709`, 2026-11-13 15:47:09. Pins P3..P6 only: P4 under test, P3 observes P4's read state (`P_PLUS1_A`), P5 observes P4's pad in the ADC modes (`P_LOGIC_B_FB`), P6 a plain Hi-Z own-pad control. Every cell: P4, P5 and P6 pre-charged high or low in normal mode for 200 clocks and released (DIRL), OUT set, the mode word written with DIR low (reset), WXPIN to P4, then P3, P5 and P6 read 1024 times each (12 clocks per triple), release to last read about 62 µs; every cell's condition word (pre-charge, OUT, TT) read back on silicon (282 of 282 words equal the intended ones, 0 `!`). P4 words `$0011_8030` (`%11000`, X `%000111`), `$0011_8032` (`%11001`, same X) and `$0011_8034` (`%11010`, X `$C040`), each with `P_OE` (TT `%01`) or without (TT `%00`). Smart pins in reset only (DIR low).
*Coverage:*
- Three modes × TT `%00` / `%01` × OUT 0 / 1 × pre-charge high / low, 3 repeats per arm (9 arm-runs, 72 cells); the classes were identical in every repeat. TT `%00` pairs read class U (pre-high 1024, pre-low strictly inside 0..1024) at both OUTs in all 9 arm-runs; TT `%01` pairs read 0 / 0 (class L) at both OUTs.
- The pre-low pad's total was 530 or 531 in every one of the 18 pre-low TT `%00` cells (530 in 14, 531 in 4).
- The ADC read state (P3) was strictly inside 0..1024 in all 72 cells (class C): TT `%00` 434–605, TT `%01` 157–204. Normal-mode `P_ADC_1X` on the same pin in the same run read 860–864 driven high, 187–203 driven low and 444–607 in the loading cells.
- **not tested:** TT `%10` and `%11`; other ADC input modes (GIO, VIO, 3x..100x, FB modes) and no input mode; windows other than about 62 µs; IN or Z of the smart pin in reset; pins other than P4 (an odd pin was not measured); the state after DIRH; whether the TT `%01` low is a drive, a pull or the smart pin's own output at 0 (the rig does not separate the three; the strength is unmeasured); when within the window the pre-low pad crossed (the program prints totals only); arm order (fixed, on one load): smart-pin Y / Z carry-over between arms is not excluded and was not seen.

*Controls:*
- CTL PATH, CTL M4, M4R route and M4R ADC read state PASS (L29, L33, L37, L38); P6's own pad read its pre-charge in every cell; every cell's condition word read back equal to its intent.
- Plain Hi-Z P4 reads F on P5 (M4R cells 2/3, CTL M4 cells 2/3), so the rise is not the observer's.
- The same pad in normal mode (not a smart mode) with `P_ADC_1X`, DIR low, OUT 0 and OUT 1 (held Visit-2 item (h), the M4R loading cells): P3 444–607 of 1024 (ADC converting, premise EXERCISED), P5 1024 / 530 at OUT 0 and 1024 / 531 at OUT 1 in all three repeats, class U at both OUTs (L39-40). This is the premise reading of this entry and the reference its TT `%00` readings are compared with.
- The DOC cells (EF-242 *Controls*) do not test the ADC-bit route; its proof is the M4R read-state gate (860 / 187, 864 / 194, 862 / 203, driven high above driven low in every repeat).
- TT `%00`'s pre-high pad stayed at 1024 with the ADC converting, so the ADC input load alone does not pull a high pad down.

*Support:* single-run (one load), 3 repeats per arm; re-derived by a second reader 2026-11-13 (`pm-second-read.md`), who found every cell and printed line equal. The loading cells (h) were read once before, on another build (`65e67b23`), as class X with a pre-low total of 528 / 529; that reading was held and is not re-derived here. Unexplained, not claims: why the pre-low total is constant to ±1 within this build and 2 above Visit 2's (the second reader's explanation, a read start 38 clocks later after the build change, is a hypothesis and was not tested); why the USB pair floats at TT `%01` while these modes hold the pad low (EF-242).
*Verdicts:* execution completed · observation TT `%00` pad as normal-mode `P_ADC_1X` (class U at both OUTs; the attribution to the ADC input is inferred from the equality of class and count, not measured); TT `%01` held low regardless of OUT (class L at both) · conformance not applicable
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pm-smart-pin-modes.spin2`; log `debug_261113-154709`, L26-57 (L39-40 for the reference).
*Result:* `M4R ADC loading, OUT 0: read state on P3 (repeat 1) 556/453, pad on P5 1024/530, premise EXERCISED (ADC converting) -> LOAD SEEN (class U)`; `M4 %11000 ADC (P4's read state on P3): codes C C C C -> THE ADC CONVERTS IN EVERY SETTING`; `M4 %11000 P4 (pad on P5): codes U U L L -> TT=%00 THE FLOATING PAD MOVES AS M4R'S NORMAL-MODE ADC INPUT MOVED IT (attribution inferred; no hold claimed); TT=%01 HOLDS LOW REGARDLESS OF OUT [held = drive, pull or ADC input load, strength not measured]`; the same lines for `%11001` and `%11010`; `RAW %11000 1 590/1024/1024 $782 466/530/0 $000 588/1024/1024 $7E3 468/531/0 $061 187/0/1024 $78A 176/0/0 $008 172/0/1024 $7EB 177/0/0 $069`.

### EF-242 · In the USB pair `%11011` with DIR low, neither pad was moved by a drive or a pull within about 62 µs: with WXPIN `$CF5C`, `$81EB`, `$4F5C` and `$01EB` (D[15:14] = host full-speed, host low-speed, device full-speed, device low-speed), TT `%00` and `%01`, OUT 0 and 1, and the pads pre-charged high and low, DM (P4, read on P3) and DP (P5, read on P6) each read their pre-charge, 1024 of 1024 reads after a high pre-charge and 0 after a low one, in all 32 cells per pin of each of the 3 repeats — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (:494); `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml`; VO-J-083
*Kind:* characterization
*Relation to the documents:* silent for reset.
- `SD:4579` says the pair's OUTs and drive modes are overridden; `SD:4583` and `SD:4585` give the IDLE drive states (host: both pins pulled low via 15k; device: one pin pulled high via 1.5k, the other floated, the pulled pin set by D[14]). Those lines describe the IDLE state of an enabled pair, after DIRH; no text gives the pad's state with DIR low. The reading is therefore not "contrary to SD", and the run does not test SD's resistors.
- The program's header and its printed comparison line cite "SD:4581-4583" for that text; in `silicon-doc-text.txt` the D[15] text is at `:4583` and the D[14] text at `:4585` (`:4579` for the overridden drive and the sniffer), so the program's range is two lines off. The printed text is correct, the citation is not a reading, and it must not be copied.
- Served `smart_pins.yaml:494`: "Not documented: the state during reset."

*Applicability:* as EF-241; P4 and P5 both `$36` (TT `%00`) or `$76` (TT `%01`), WXPIN to P4 only; X `$CF5C`, `$81EB`, `$4F5C`, `$01EB`; P3 observes DM (P4's pad) and P6 observes DP through P5's read state (`P_MINUS1_A`).
*Coverage:* four WXPIN variants × TT `%00` / `%01` × OUT 0 / 1 × pre-charge high / low, 3 repeats; every row of the 12 was identical. **not tested:** a single WRPIN covering both pins (EF-238 used it after DIRH), TT `%10` / `%11`, the same pair after DIRH, other pairs (including an odd or even pin of another pair), windows other than about 62 µs, the pad's strength or resistance (a weak pull whose effect is slower than the window would not be seen); arm order (fixed, on one load): smart-pin Y / Z carry-over between arms is not excluded and was not seen.
*Controls:*
- CTL PATH (P4>P3 and P5>P6 read 1024 driven high and 0 driven low in every repeat) PASS (L29); every cell's condition word read back equal to its intent.
- **Shared M4-out controls, the DOC cells** (CTL M4 cells 4-11, held Visit-2 item (i); cited by EF-242 and EF-243): at TT `%01`, over a high and a low pre-charge and at OUT 1 and OUT 0, `%11100 | P_OE` (X `%0_00111`, word `$78`) read low (L L) and `%11110 | P_OE` (X `(1736 << 16) | 7`, word `$7C`) read high (H H) on P3, with P5 and P6 (plain Hi-Z own pads) reading their own pre-charge in every cell (L30-33, L41-42). AS DOCUMENTED: `SD:4660` ("held low") and `SD:4714` ("held high"), held = drive or pull, strength not measured; TT `%00`, IN in reset and the state after DIRH not tested. They are the in-run evidence that P3 reads a smart pin's held level correctly. The same cells were read once before, on a build that wrote them from literals (Visit 2, `65e67b23`), with the same classes.
- The USB pair has no free pad for an in-cell float control: the P6-reads-DP route with P5 in `%11011` has no proof of its own beyond CTL PATH (plain P5) and the rows themselves, which followed the pre-charge in all 96 cells (12 rows × 8).

*Support:* single-run (one load), 3 repeats per arm; re-derived by a second reader 2026-11-13 (`pm-second-read.md`). Unexplained, not claims: why the USB pair floats at TT `%01` while `%11100` and `%11110` hold their documented level and the ADC modes, `%11101` and `%11111` read low at TT `%01`; the `*` (OUT overridden) marking in `SD:3843` does not sort the modes into holding and floating (`%11011`, `%11100` and `%11110` are marked; the ADC, `%11101` and `%11111` are not).
*Verdicts:* execution completed · observation FLOATS BOTH PINS at both TT in all four variants · conformance not applicable
*Status:* accepted
*How proven:* as EF-241; log `debug_261113-154709`, L30-33, L41-42 (the DOC controls), L58-81.
*Result:* `M4 %11011-hFS P4 (DM, pad on P3): codes F F F F -> TT=%00 FLOATS; TT=%01 FLOATS (OUT overridden, SD:3843: OUT names the cell)`; `… P5 (DP, pad on P6): codes F F F F …`; `M4 %11011-hFS against the IDLE state of SD:4581-4583 (SD: host, DM and DP pulled low via 15k): TT=%01 FLOATS BOTH PINS; TT=%00 FLOATS BOTH PINS` (the citation range as printed, two lines off, see Relation); likewise `-hLS`, `-dFS`, `-dLS`; `RAW %11011-hFS 1 1024/-/1024 $782 0/-/0 $000 1024/-/1024 $7E3 0/-/0 $061 1024/-/1024 $78A 0/-/0 $008 1024/-/1024 $7EB 0/-/0 $069`.

### EF-243 · In synchronous serial receive `%11101` (WXPIN `%0_00111`) and asynchronous serial receive `%11111` (WXPIN `(1736 << 16) | 7`) with DIR low, TT `%00` left P4's pad floating and TT `%01` read it low whatever OUT was: a pad pre-charged high read high in 1024 of 1024 reads and one pre-charged low read 0 at TT `%00`; both pre-charges read 0 at TT `%01`, with OUT 0 and OUT 1 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (:496, :498); `architecture/smart-pins/smart-pin-11101-sync-serial-receive.yaml`, `architecture/smart-pins/smart-pin-11111-async-serial-receive.yaml`; VO-J-083
*Kind:* characterization
*Relation to the documents:* silent for reset.
- Served `smart_pins.yaml:496`, `:498`: "Not documented: the state during reset"; no reset line in `SD:4663-4681` or `SD:4717-4725`.
- `silicon-doc-text.txt:3804` (= `part4-smart-pins.txt:103`), "0x = SMART/OUT drives output", names the smart pin's own output (SMART), not OUT, as the driver at TT `%0x`. The document does not say what SMART outputs while the pin is in reset; the pad read low at OUT 0 and at OUT 1 (the OUT bits read back 1 in the OUT 1 cells, words `$7EB`, `$069`), which is consistent with it. `SD:3843` does not mark these two modes as OUT-overridden, which is not a statement that OUT reaches the pad.

*Applicability:* as EF-241; P4 `$3A` / `$7A` (`%11101`) and `$3E` / `$7E` (`%11111`) at TT `%00` / `%01`, P5 and P6 plain Hi-Z (word 0), the pad read on P3.
*Coverage:* two modes × TT `%00` / `%01` × OUT 0 / 1 × pre-charge high / low, 3 repeats, identical in every repeat and in both modes (P3: 1024, 0, 1024, 0 at TT `%00`; 0, 0, 0, 0 at TT `%01`). **not tested:** the state after DIRH, TT `%10` / `%11`, IN or Z of the pin in reset, other pins, windows other than about 62 µs, the strength; whether the TT `%01` low is a drive, a pull or the smart pin's own output at 0 (the rig does not separate the three); arm order (fixed, on one load): smart-pin Y / Z carry-over between arms is not excluded and was not seen.
*Controls:* P5 and P6 (plain Hi-Z own pads) read their own pre-charge in all 8 cells × 3 repeats of both modes; the shared M4-out controls (the DOC cells, EF-242 *Controls*) show P3 reading a smart P4's held level correctly; every cell's condition word read back equal to its intent; CTL PATH PASS (L29).
*Support:* single-run (one load), 3 repeats; re-derived by a second reader 2026-11-13 (`pm-second-read.md`). Unexplained, not a claim: why the USB pair floats at TT `%01` while these modes read low (EF-242).
*Verdicts:* execution completed · observation TT `%00` FLOATS; TT `%01` HOLDS LOW REGARDLESS OF OUT, both modes · conformance not applicable
*Status:* accepted
*How proven:* as EF-241; log `debug_261113-154709`, L82-89.
*Result:* `M4 %11101 P4 (pad on P3): codes F F L L -> TT=%00 FLOATS; TT=%01 HOLDS LOW REGARDLESS OF OUT [held = drive or pull, strength not measured]`; the same for `%11111`; `RAW %11101 1 1024/1024/1024 $782 0/0/0 $000 1024/1024/1024 $7E3 0/0/0 $061 0/1024/1024 $78A 0/0/0 $008 0/1024/1024 $7EB 0/0/0 $069`.

### EF-244 · In streamer pin capture, filt0 at timing taps T = 1..7 with N = 2, 3, 5 or 8 flip-flops delays its lane against an unfiltered lane by (N − 1)·2^T + ((2^(T−1) − c − ψ) mod 2^T) + 2 clocks, where ψ = g mod 2^T and g is the value a GETCT executed in cog RAM returns as the instruction directly after the DRVH or DRVL that makes the edge, and one constant c = 4 serves all seven taps; the delay filled the whole range (N − 1)·2^T + 2 .. N·2^T + 1 at lengths 2 and 8 at every phase of taps 1..7 and at all four lengths at taps 1..4 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`input_routing.global_digital_filters.filter_delay`, lines 234-236); `architecture/streamer/pin-capture.yaml` (`capture_behaviour.filter_delay`, lines 183-187)
*Kind:* characterization
*Relation to the documents:* silent on a delay figure (as EF-225: `SD:2780` gives the tap rate, `SD:2792` the tap list, no phase or delay). Served: "Not documented: the lag … for any other tap".
*Extends:* EF-225. Its per-tap e_T = 1, 0, 2, 14, 6, 22, 54 follow from this model as e_T = (2^(T−1) − 10) mod 2^T in the frame of the WAITCT1 target (c + δ = 4 + 6 = 10), and this load's cells give those values (Controls). EF-225's "no single e for all seven taps" stays true of e_T; it asserted a negative about the single-e form, not that no cross-tap rule exists. Its *not tested* "taps 5-7, phases other than the eleven" is closed for lengths 2 and 8. EF-225 is extended, not superseded, and is not edited.
*Applicability:* Rev C P2, one board, bare P2 Edge, nothing attached, no jumpers; 200 MHz (`_clkfreq`, 20 MHz crystal); VIO not relevant (digital input path); `pnut-ts` v1.55.12 `-d`; `.bin` 28,454 bytes, SHA-256 `e586d0486f37ae38e1c296566952ab6667918b384030520a66e0d7e1bceec770`, built from commit `9825e495` (the log carries the size and mtime; the hash is the container file's, equal to a fresh rebuild); loaded to RAM as load 2 of 4 in Visit 4, no power-cycle (operator); log `debug_261113-154722`, 2026-11-13 15:47:22. Pins P32 SRC (a plain pin driven by the cog's DRVH / DRVL from cog RAM at a CT target), P33 REF (A = relative −1, unfiltered), P34 FX (A = relative −2, `%FFF` under test), P35 low; 4-pin capture `X_4P_4DAC1_WFBYTE` at base P32; one sample per clock at taps 0..7, one per 2^(T−7) clocks above. **Model frame:** ψ = g mod 2^T, g the value a GETCT returns when it is the instruction directly after the DRVH or DRVL that changes the pin, executed in cog RAM; the formula is stated in that frame only.
*Coverage:*
- filt0, construction P (a CT-targeted DRVH / DRVL pulse pair on a plain pin), both edge directions (2 rises, 2 falls per cell), 568 cells: taps 1..4 at all four lengths and every phase; taps 5..7 at lengths 2 and 8 (L0, L3) and every phase (32 / 64 / 128 phases).
- c is fixed by taps 1..7 alone, as integers at one sample per clock: c mod 2 = 0, mod 4 = 0, mod 8 = 4 … mod 128 = 4, so one c mod 128 = 4, taken in −64..63 as c = 4. δ (g minus the rise's CT target) is 6 clocks, the same for the fall (EF-247).
- Every cell's edges have the same lag: the rise lag equals the fall lag in all 796 LAD and FT runs.
- The lag range at each tap and length equals the model band exactly (22 of 22 tap / length sets).
- **not tested:**
  - taps 5..7 at lengths 3 and 5 (covered at eleven phases by EF-225);
  - taps 0 and 23..31 with this model (tap 0 is N + 1, EF-095);
  - the B input; a pin in a smart-pin mode; capture modes other than 4-pin; pulses shorter than (N + 2)·2^T clocks;
  - hub-executed code, Spin2 `pinhigh()` / `getct()`, a GETCT that is not the next instruction after the DRVH / DRVL;
  - an edge not made by a cog DRVH / DRVL at a CT target (the band (N − 1)·2^T + 2 .. N·2^T + 1 is inferred from the model for it, not measured);
  - an absolute CT phase of the shift instant (c includes the OUT → pin → IN path);
  - other clock frequencies; other boards.

*Controls:* CTLT 15 of 15 (EF-095 tap-0 values 0 / 3 / 4 / 6 / 9), CTLP 10 of 10, NIB 4 of 4, SEL filt0, CTLT3 (S = {34..41}; construction T read 35 on all 10 edges of 3 runs, EF-095's 37 ∈ S), CAR and CW in 1,586 of 1,586 runs, GPH one value (δ = 6 in 1,568 of 1,568), FALL FRAME = δ. Unregistered cross-visit comparison (registered nowhere, so no verdict): this load's e = (D + φ) mod 2^T is one value per tap, 1, 0, 2, 14, 6, 22, 54 for T = 1..7 (32 / 64 / 128 / 256 / 256 / 512 / 1,024 edges), EF-225's values exactly; `RAW #139` / `#154` / `#324` / `#329` read 32 / 33 / 952 / 1016, as in EF-225.
*Support:* single-run (one load); re-derived by a second reader 2026-11-13 (`pn-second-read.md`), who re-derived every gate, ladder cell and reading from the raw rows and found each printed line equal. The mechanism of the P/2 term is not established (this run read no CT bit) and is not claimed.
*Verdicts:* execution completed · observation LAD MODEL HOLDS at each of taps 1..7 (0 out-of-band edges, 1 c per tap, 0 CAR fails), MODEL taps 1..7 HOLDS c = 4, BAND FILLS THE BAND (22 of 22 sets) · conformance not applicable (no documented figure)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2`; log `debug_261113-154722`, L33-L72 (controls), L73-L640 (LAD rows), L1777-L1778, L1784-L1813.
*Result:* `LAD tap 3: cells 32, out of band 0 edges, another c 0 edges, CAR failed 0 cells: MODEL HOLDS, c = 4 mod 8` … `LAD tap 7: cells 256 … MODEL HOLDS, c = 4 mod 128`; `MODEL taps 1..7 … HOLDS FOR TAPS 1..7, c = 4 (c mod 128 = 4, taken in -64..63; frame: the GETCT after the DRVH; target frame c + delta = 10)`; raw `RAW #69 LAD f0 L0 T3 ph5 … psi 3 | lag 15 15 15 15`, `RAW #544 LAD f0 L3 T7 ph64 … psi 70 | lag 1016`.

### EF-245 · The model of EF-244, with c = 4 fixed at taps 1..7 and not refitted, predicts filt0's capture lag at every tested tap from 8 to 22 to within one sample (K = 2^(T−7) clocks): at taps 8, 9, 11, 12, 13, 15, 16, 17, 18, 20 and 21 for 2 flip-flops and at taps 10, 14, 19 and 22 for 2, 3, 5 and 8 flip-flops; at each tap c is fixed to the clock, since a cell pair one clock apart across the wrap (ψ = P/2 − c and P/2 − c + 1, the least and the greatest lag) was placed in the tap's cells and no other c residue fits — `CONFIRMED`
*KB:* as EF-244: `architecture/smart_pins.yaml`; `architecture/streamer/pin-capture.yaml`.
*Kind:* characterization · boundary-map
*Relation to the documents:* silent (as EF-244).
*Extends:* EF-225, whose *not tested* "taps 8-31 with a model verdict" is closed for the taps listed; taps 23..31 stay untested.
*Applicability:* as EF-244. Prospective within the load: c was fixed from the taps 1..7 ladder, the wrap pair was placed at x = c + δ = 10 (the WRAP PLAN line, L869) before any tap 8..22 run, and the 15 taps were then judged without a refit. "c is fixed to the clock" assumes the pre-registered one-sample bound (|measured − true| < K) and the model's form (one sawtooth of slope −1 and period P): a one-clock shift of c moves the wrap cell by about P.
*Coverage:*
- SWEEP: filt0, 2 flip-flops, taps 8, 9, 11, 12, 13, 15, 16, 17, 18, 20, 21, 10 cells each (110): 8 phases at j·P/8, then the wrap pair; one pulse (a rise and a fall).
- LONG filt0: 2, 3, 5, 8 flip-flops at taps 10, 14, 19, 22, 10 cells each (160).
- The rise lag equals the fall lag in all 750 SWEEP and LONG runs.
- Largest |lag − model|: 1, 2, 6, 8, 24, 56, 120, 248, 504, 1,016, 2,040, 4,088, 8,184, 16,376, 32,760 at taps 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22 (each inside its K).
- Alternatives refuted by the same cells: every other residue c' mod P (scanned at every tap 8..22; exactly one, c' = 4, fits at all 15); c ± 1 (the wrap cell off by about P at taps 10 and 22); c ± 128 (off at taps 10 and 22); a model without the half-period term at one constant across taps (each tap alone fits only with c − P/2, −124 at tap 8 to −2,097,148 at tap 22, a different number at each tap: the same function shifted, which no single offset serves).
- **not tested:**
  - taps 23..31;
  - lengths 3, 5 and 8 at the SWEEP taps (8, 9, 11..13, 15..18, 20, 21); filt1..3 at the SWEEP taps;
  - an edge not made by a cog DRVH / DRVL at a CT target, a GETCT that is not the next instruction, hub-executed or Spin2 code;
  - the absolute phase of the shift instant; the B input; a smart-pin mode on the pin; other clock frequencies; other boards.

*Controls:* as EF-244; GPH one value δ = 6 in 1,568 of 1,568 runs; FALL FRAME = δ; CFIX passed (the WRAP PLAN x = 10 = c + δ). Unregistered cross-visit comparison (no verdict): this load's raw lags at taps 10, 14, 19 and 22 equal the 18 Visit-2 lags listed in the Visit-2 analysis (tap 10 L0 and L3, tap 14 L0 and L3, tap 19 L2 filt2, tap 22 L3 filt3, three phases each; the first reader checked all 18 against figures typed from that analysis, the second reader 6 of the 18). That shows the measurement repeats; the confirmation of the model is this load's own cells. The second reader's exact-quantisation check, not registered and adding no verdict: with c + d for d = ±1, ±2, ±128 and +4,096 none of the 32,768 grid offsets reproduces the 40 tap-22 filt0 cells, and d = 0 reproduces them at 8 of the 32,768.
*Support:* single-run (one load); re-derived by a second reader 2026-11-13 (`pn-second-read.md`).
*Verdicts:* execution completed · observation SWEEP FITS THE MODEL (11 of 11 taps, 10 of 10 cells each), LONG filt0 FITS THE MODEL (4 of 4 taps, 40 of 40 cells each) · conformance not applicable
*Status:* accepted
*How proven:* as EF-244; log L870-L1459, L1600-L1759 (rows), L1834-L1855, L1857, L1871, L1885, L1899 (readings).
*Result:* `LONG tap 22 filt0 2/3/5/8 flip-flops (K = 32768 clocks per sample; … model c = 4): reading: cells 40, fit 40, off 0, no reading 0, largest |lag - model| 32760 clocks: FITS THE MODEL (every edge within one sample, the wrap pair included)`; `SWEEP tap 8 … cells 10, fit 10, off 0, no reading 0, largest |lag - model| 1 clocks: FITS THE MODEL`; raw `RAW #1464 … T22 ph2097142 i8 … lag 29360128`, `RAW #1465 … ph2097143 i9 … lag 33554432`.

### EF-246 · filt1, filt2 and filt3 delay a streamer-captured lane exactly as filt0 does at every tap tested: at taps 1, 2, 4, 5, 6 and 7 (2 and 8 flip-flops; every phase at taps 1 and 2, eight phases at taps 4..7), cell for cell and edge for edge, and at taps 10, 14, 19 and 22 (2, 3, 5 and 8 flip-flops; ten phases each, the wrap pair included), where each filter fits the EF-245 model and its lag equals filt0's in all 480 cells — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (lines 211-214 `%FFF`, 221-224 HUBSET, 234-236 `filter_delay`); `architecture/streamer/pin-capture.yaml` (lines 183-188)
*Kind:* characterization
*Relation to the documents:* silent on the delay (no figure; VO-J-086's search; served "Not documented: the lag for filt1, filt2 and filt3"). Agrees with `SD:2784-2787` (the HUBSET words) and `SD:3757-3765` (`%FFF` = `%1rr`), as EF-226.
*Extends:* EF-226 (tap 0 and tap 3): its *not tested* "filt1..3 at every tap other than 0 and 3" is closed for taps 1, 2, 4..7 (L0 and L3 only) and for taps 10, 14, 19 and 22 (all four lengths). The Table 30 settings filt2 (5 flip-flops, tap 19) and filt3 (8 flip-flops, tap 22) are measured here by explicit HUBSET, which extends the delay at those settings; EF-227's as-found state is not re-tested.
*Applicability:* as EF-244; each filter set by the run's own HUBSET word.
*Coverage:*
- FT: filt1..3 × taps 1, 2, 4, 5, 6, 7 × L0, L3 (76 cells per filter, 228 in all), each compared with the filt0 LAD cell of the same length and phase: every phase at taps 1 (2) and 2 (4), eight phases j·P/8 at taps 4..7; 228 of 228 equal edge for edge.
- LONG: filt1..3 × L0..L3 × taps 10, 14, 19, 22 × 10 phases (480 cells), each against the model and against filt0's cell: 40 of 40 fit at each of the 12 filter-tap sets, and the lags equal filt0's exactly (difference 0) in 480 of 480.
- SEL: filter r at 2 flip-flops tap 0, the others at 8, FX `%FFF` = `%1rr`: lag 3 in 2 of 2 runs per filter.
- **not tested:**
  - filt1 at its Table 30 setting (3 flip-flops, tap 5): FT has L0 and L3 at tap 5 only;
  - filt1..3 at the SWEEP taps (8, 9, 11..13, 15..18, 20, 21) and at taps 23..31;
  - lengths 3 and 5 at taps 1..7 in FT (at taps 5..7 FT has eight of 32 / 64 / 128 phases);
  - the filters' state at program start (the as-found test was not in this build);
  - the B input; all four filters active on different pins at once (only P34 selected a filter).

*Controls:* SEL (the other three filters at 8 flip-flops would give 9; every run read 3); GPH, CFIX, CAR, CW as EF-244.
*Support:* single-run (one load); re-derived by a second reader 2026-11-13 (`pn-second-read.md`).
*Verdicts:* execution completed · observation FT SAME AS FILT0 (18 of 18 lines, 228 of 228 cells), LONG filt1..3 FITS THE MODEL (12 of 12, 40 of 40 cells each) and SAME AS FILT0 WITHIN ONE SAMPLE (12 of 12, 40 of 40; exactly equal in 480 of 480) · conformance satisfies `SD:3757-3765` and `SD:2784-2787`
*Status:* accepted
*How proven:* as EF-244; log L641-L868 (FT rows), L980-L1459, L1600-L1759 (LONG rows), L1767-L1770, L1815-L1832, L1859-L1912.
*Result:* `FT filt3 tap 7, 2 and 8 flip-flops x 8 phases: cells 16, equal to filt0 16, differ 0, no reading 0: SAME AS FILT0 AT TAP 7 (every cell, edge for edge)`; `LONG tap 22 filt3 vs filt0 (same length and phase, within one sample = 32768 clocks): reading: cells 40, within one sample 40, differ 0, no reading 0: SAME AS FILT0 WITHIN ONE SAMPLE`; raw `RAW #835 FT f3 L3 T7 ph112 … lag 968`, `RAW #1580 LONG f3 L3 T22 ph2097152 … lag 33521664`.

### EF-247 · Timing frames of the rig's construction P, on which the ψ of EF-244 and EF-245 rests: a GETCT executed as the very next instruction after `DRVH #pin` returned the CT target of the WAITCT1 before it plus 6, and after `DRVL #pin` also the target plus 6 (the same frame for rise and fall), in 1,568 of 1,568 runs at every tap and phase tested; and a pin read through relative-A routing (REF, A = pin − 1) was sampled on the same sample as the pin's own IN on all 3,272 edges of the one-sample-per-clock runs — `CONFIRMED`
*KB:* `architecture/streamer/pin-capture.yaml` (the capture sample frame); `architecture/smart_pins.yaml` (`input_routing`, relative A); no served line states these.
*Kind:* characterization (low weight, a rig frame)
*Relation to the documents:* silent. The claim that `drvl #pin` / `getct x` is in the same frame as `drvh #pin` / `getct x` is measured, not assumed.
*Applicability:* as EF-244; the DRVH / DRVL and the GETCT executed from cog RAM, the GETCT as the very next instruction, after a WAITCT1 target.
*Coverage:*
- δ and the fall frame: 1,568 construction-P runs (every NIB, CTLP, SEL, LAD, FT, SWEEP and LONG run), taps 0..22; δ = 6 in 1,568 of 1,568, the fall's offset 6 in 1,568 of 1,568.
- SRC vs REF: 3,272 edges (the K = 1 runs: NIB, CTLP, SEL, LAD, FT), the pin's own-IN sample minus the REF sample 0 on every edge, 0 direction mismatches; no unfiltered-versus-filtered comparison involved.
- **not tested:** hub-executed code; Spin2 `pinhigh()` / `getct()`; a GETCT that is not the next instruction; other clock frequencies; other boards. These are rig frames: the numbers 6 and the sample alignment depend on the rig's WAITCT1 sequence, not on the filter. EF-247 is the frame in which EF-244 and EF-245 state c = 4; within the rig, only c + δ = 10 is independent of where the GETCT is read.

*Controls:* NIB (each extra clock of XINIT lead moves every edge exactly one sample), CAR and CW as EF-244.
*Support:* single-run (one load); re-derived by a second reader 2026-11-13 (`pn-second-read.md`). The streamer's XINIT frame (tr − tx − xlead = −6 in every run) is the rig's own arithmetic and is not claimed here.
*Verdicts:* execution completed · observation GPH PASSED δ = 6, FALL FRAME SAME FRAME AS THE RISE, SRC VS REF SAME SAMPLE ON EVERY EDGE · conformance not applicable
*Status:* accepted
*How proven:* as EF-244; log rows, L1777, L1781-L1782.
*Result:* `GPH: … over 1568 construction-P runs with CAR: PASSED, one value 6 clocks`; `FALL FRAME … SAME FRAME AS THE RISE (6 clocks in every run)`; `SRC VS REF … over 3272 edges, direction differs on 0: SAME SAMPLE ON EVERY EDGE`.

### EF-248 · With the baud field fixed, WXPIN D[14] changed alone did not change the bit time of a USB host pair's transmitter: the hardware-timed SOP + `$A5 $5A` (24 bits) ran at the baud field's bit time (165 to 167 tenths of a clock at baud 3932, 1332 to 1343 at baud 491; nominal 166.7 and 1334.7, all within 3 %) for D[14] = 1 and D[14] = 0 at both bauds, with two observers (routed pad monitors and jumpered pads) agreeing on all four words — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`x_register.D_14`, line 55; `wxpin_data`, line 30; `wxpin_on_the_fly`, lines 40-41)
*Kind:* characterization
*Relation to the documents:* silent on D[14] alone with the baud fixed (VO-J-088's search, as EF-239); consistent with `SD:4587` ("D.[13..0] sets the baud rate"). `SD:4585` and `HM:1489` name D[14] "full-speed" / "low-speed" and state no rate. The served `D_14` line (:55) names the two modes with their USB speeds, which can be misread as D[14] setting the rate; that is a wording item for the corrections register, not a relation of this entry to the documents.
*Extends:* EF-239, whose *not tested* list names "the bit time of the D[14]-alone words". EF-102 measured W0 and W3 by packet duration (398–416 and 3,206 clocks against 400 and 3,203); W1 and W2 are new words. EF-239 stays frozen.
*Applicability:* Rev C P2, one board, P2 Edge, 200 MHz from the 20 MHz crystal (`_clkfreq`), host mode (D[15] = 1), pins P0 (DM) and P1 (DP) driven and P2 / P3 read only; VIO: the Edge board's default pin supply, not measured (digital pad reads); `pnut-ts` v1.55.12 `-d`; RAM loads with no power-cycle before or between them (operator); both programs built from commit `9825e495`. Observer 1 (Visit-4 load 3): `test-evidence-trust-pg-usb-status-start.spin2`, `.bin` 30,978 bytes, SHA-256 `1fd8b16902b3784a1c60f47001aa8aacc33da0ae43eed638d2ae5ee62a4dc781`, log `debug_261113-155646`, 2026-11-13 15:56:46, bare board, P2 / P3 with A = relative −2 read state. Observer 2 (load 4): `test-evidence-trust-pg3-usb-d14.spin2`, `.bin` 25,822 bytes, SHA-256 `ff9e31131f292d654d74e735c0335661e8b66e4cc848daca61ea9893f6047511`, log `debug_261113-155815`, 15:58:15, jumpers P0→P2 and P1→P3 and nothing else (CONT 3 of 3: both polarities on both jumpers). The logs carry the size and mtime; the hashes are the rebuilds', equal to the container `.bin` files.
*Coverage:*
- Words W0 `$CF5C` (D[14] 1, baud 3932), W1 `$8F5C` (0, 3932), W2 `$C1EB` (1, 491), W3 `$81EB` (0, 491), which differ in D[14] only; 3 repeats × 4 words × 2 observers = 24 spans.
- Bit time = the span from the first SOP K to the automatic-EOP SE0 (the 15-run pad pattern `1 1 1 1 1 1 3 2 1 2 2 2 3 2 1` found in all 24), divided by 24 bits; class BAUD FIELD = within 3 % of 655360 / baud tenths. Observer 1: 165 167 167 / 165 165 167 / 1332 1343 1332 / 1332 1343 1332; observer 2: 165 167 167 / 165 167 167 / 1332 1332 1332 / 1343 1343 1332. All 24 repeats read BAUD FIELD, within 0.9900..1.0064 of the baud field's bit; the worst deviation −1.0 % (165) and +0.6 % (1343).
- Rate cells (W1 sampled at the 491 cadence, W2 at the 3932 cadence, both observers): neither read a bit time (W1 no SOP pattern, W2 no structure), NO READING as predicted. The decision THE BAUD FIELD SETS THE RATE rests on the own-cadence BAUD FIELD cells, which exclude "D[14] sets the rate"; the rate cells alone prove nothing.
- Two observers: two signal paths to P2 / P3 (internal routing, then pad and jumper) with one sampler image and one time base (the sysclock); neither separates a sysclock error, so the result is a ratio to 200 MHz. They agree on every line (4 of 4 BIT TIME words, TRANSMIT, IDLE, KNOWN WORDS, the decision).
- **not tested:**
  - bauds other than 3932 and 491; other system clocks;
  - device mode;
  - D[14] changed on a running pair (every run is a fresh start);
  - a bit time differing from the baud field's by less than one sample of span (1.5 % at baud 3932, 0.8 % at 491); the class band is 3 %;
  - the sysclock's own accuracy.

*Controls:* the TRANSMIT and STRUCT of the same cells (EXCHANGED, STRUCT 1) show the stream drives; the SOP span is found by a check that needs no baud (the 15-run shares); load 4 CONT; PADKNOWN; load 3 MON and IDLE CHANGE.
*Support:* single-run per observer (one load each); two observers agree; 3 repeats each; re-derived by a second reader 2026-11-13 (`pg-second-read.md`), whose 24 spans equal the program's. Unexplained, not claims: `glt` = 1 (a merged switching-glitch sample) in the W1 rate runs only (3 of 3 in each log; 0 elsewhere); two SYNC tries in two runs of the load-4 W2 rate cell (the designed path, `sfail` 0; the cell is NO READING either way).
*Verdicts:* execution completed (both) · observation BAUD FIELD in all 8 word-observer cells; the baud field sets the rate · conformance not applicable (documents silent on D[14] alone)
*Status:* accepted
*How proven:* both programs; B:L79-132 and L168-172; J:L37-72, L145-162 and L168-178.
*Result:*
- `VERDICT G5-V2 BIT TIME … W0 [165 s132 BF, 167 s134 BF, 167 s134 BF] 165..167/166 BAUD FIELD; W1 … BAUD FIELD; W2 … 1332..1343/1334 BAUD FIELD; W3 … BAUD FIELD` (B:L171); the same form in J:L171.
- `VERDICT G5-V2 RATE … W1 @491 [none, none, none] NO READING -> THE BAUD FIELD SETS THE RATE (…); W2 @3932 … THE BAUD FIELD SETS THE RATE (…)` (B:L172); J:L178.

### EF-249 · On a USB host pair, the upper pin's IN was low 20,000 clocks after DIRH and did not rise in the next 4,000 clocks with nothing written (24 of 24 runs); the first J written after DIRH, written without waiting for IN, was output and raised the upper pin's IN 12 to 18 clocks later at baud 3932 and 22 to 106 clocks later at baud 491, and the IN was still high 4,064 clocks after the write (18 of 18 runs) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`upper_pin_in_after_dirh`, line 45; `send_sequence`, line 44; `packet_send`, line 68)
*Kind:* characterization · conformance (documents-conflict, in the tested window)
*Relation to the documents:* documents-conflict, in the tested window.
- `SD:4589` ("This pin's IN goes high whenever the two-level FIFO output buffer … has room for another byte") read as a level: contradicted in the tested window. The buffer was empty and IN was low for 24,000 clocks after DIRH.
- `SD:4595` ("wait for the upper pin's IN to be high" before writing): a wait for IN before the first write after DIRH would not have ended within the tested 24,000-clock window.
- `HM:1490` ("raised whenever the output buffer empties") and `HM:1501` ("first do a 'WYPIN #$80' … Then, after each IN rise …"): agree. IN rose after the first write.
- Served `upper_pin_in_after_dirh` (:45) says it is not documented whether IN rises after a J written first after DIRH; this entry answers that for the tested window.

*Extends:* EF-102's printed-not-judged observation (IN not risen within 10,000 clocks of a fresh DIRH in 70 of 75 arms, the J written regardless; EF-102 stays frozen) and EF-238's record A / record B fields (states, not times).
*Applicability:* as EF-248, observer 1 (load 3, bare board, routed monitors) only.
*Coverage:*
- A (nothing written): 8 cells (HWP at W0 / W3, SOP-first at W0 / W3, G5 W0..W3) × 3 repeats = 24 runs. Record A (RQPIN + INA) 20,000 clocks after DIRH: P1's IN low, 24 of 24; then a 4,000-clock wait for a rise with nothing written: no rise, 24 of 24. The SOP-first cells waited a further 4,000 clocks with nothing written: no rise and record B low, 6 of 6.
- B: 6 cells × 3 = 18 runs (HWP at W0 / W3, G5 W0..W3). The first write after DIRH is `WYPIN #3` (a J) with no IN test; the rise came 12..18 clocks (baud 3932; 0.72..1.08 bit) and 22..106 clocks (baud 491; 0.16..0.79 bit) later; record B, 4,064 clocks after the write, had IN high in 18 of 18 and the pads at the driven J (record A pads %00, B pads %10 or %01 = sample 0), 18 of 18. Both D[14] values at both bauds. The G5R rate cells gave the same (6 extra runs).
- **not tested:**
  - the first 20,000 clocks after DIRH (no read);
  - a rise later than 24,000 clocks with nothing written (28,000 for the SOP-first cells); no claim about IN at the later SOP write of those cells (by the program's construction about 100,000 clocks into the run), which rests only on the program's own premise flag (EF-250);
  - device mode; other bauds or clocks; the first start of a pair since power-up (every run is a fresh start of a pair already started many times);
  - IN after a write that is not the first; a J written while IN is already high;
  - the mechanism of the rise: the FS values are near the instruction floor, the LS values sweep 22..106 clocks falling 10 per run (unexplained).

*Controls:* positive: CTL DP IN RISE SEEN passed through term 2 (24 runs: a B-window rise with AIN low) and term 3 (6 SYNC releases with BIN low), term 1 none; the A and B windows run the same instruction sequence, so a B-window rise shows the sequence can see one (the A-window copy itself has produced no event). MON 3 of 3; CTL HWP 6 of 6 (the pair runs and a DP-IN-paced stream completes); G5 CTL IDLE CHANGE 6 of 6; no run with a non-clean premise.
*Support:* single-run (one load); single observer (the pair's own IN); 3 repeats; re-derived by a second reader 2026-11-13 (`pg-second-read.md`).
*Verdicts:* execution completed · observation A STAYS LOW; B RISES, WITHIN 4 BITS OF THE WRITE; FIRST J OUTPUT; DP IN RULE RAISED BY THE FIRST TAKE (with its tested-window wording) · conformance satisfies `HM:1490` / `HM:1501`; violates `SD:4589` read as a level, in the tested window; `SD:4595`'s wait-first is not satisfiable before the first write within the tested window
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pg-usb-status-start.spin2`; log `debug_261113-155646`, rows B:L43-114 and L141-155.
*Result:*
- `VERDICT A … -> STAYS LOW: record A DP IN low 20,000 clocks after DIRH and no rise in the next 4,000 (SOPF 8,000), every cell` (B:L151).
- `VERDICT B … -> RISES (and still high at record B)` (B:L152); `VERDICT B TIMING (… baud 3932 12..18, baud 491 22..106) … -> WITHIN 4 BITS OF THE WRITE` (B:L153).
- `VERDICT FIRST J ON THE PADS … -> OUTPUT` (B:L154); `VERDICT DP IN RULE … RAISED BY THE FIRST TAKE …` (B:L155).
- Raw FS HWP r1: `A=$000C/%0001 B=$0009/%1011`, RAWD `0 18 1 11 25 1 …` (B:L43, L45).

### EF-250 · A SOP (`WYPIN #$80`) written as the first write after DIRH on a USB host pair at host IDLE, with no J before it, was output: the pads carried IDLE, then the SOP, `$A5`, `$5A` and the automatic EOP in 6 of 6 runs, and the upper pin's IN rose 14 to 17 clocks later at baud 3932 and 105 to 125 clocks later at baud 491 (within 4 bits) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`upper_pin_in_after_dirh`, line 45; `packet_send`, line 68)
*Kind:* characterization · conformance (documents-conflict, in the tested window)
*Relation to the documents:* documents-conflict, as EF-249. `HM:1501` ("first do a 'WYPIN #$80' …") agrees: the first write after DIRH, a SOP, went out and raised IN with no IN rise before it. `SD:4595`'s wait for IN before the first write would not have ended within the tested window (EF-249). Served line 45 names the question as not documented.
*Extends:* EF-249; EF-102's note that a rig whose packets started from the host IDLE line produced no arrival at the receiver (a note about the receiver, see the not-separated item below).
*Applicability:* as EF-248, observer 1 (load 3); words W0 `$CF5C` (D[14] 1, baud 3932) and W3 `$81EB` (D[14] 0, 491) only.
*Coverage:*
- Sample 0 pad %00 and status `$000C` (host IDLE); the SOP is the SYNC write, bound 400 / 3,204 clocks (24 bits), one try, SYNC released in 6 of 6; no rise in either window before the SOP (held 6 of 6). Release clocks FS 17 15 14, LS 125 115 105 (0.79..1.02 bit).
- Pads, 6 of 6: run 0 IDLE, runs 1..15 the 15-run pattern `1 1 1 1 1 1 3 2 1 2 2 2 3 2 1` bits, then SE0 (30 or 36 clocks at FS, 260 or 286 at LS, about 2 bits), then J, then IDLE. The second reader's hand NRZI decode of that run list (not scripted) gives the sync `0000000 1`, then data bits `1 0 1 0 0 1 0 1` (LSB first, `$A5`) and `0 1 0 1 1 0 1 0` (`$5A`), then the SE0: the pads carry `$A5 $5A`, not only the run pattern.
- **Not separated (the pair's own receiver):** the receiver's status [3:0] followed the line (K, J, SE0 as the pads moved), but [7:4] stayed clear in every sample: no SOP-in, EOP-in, toggle or error bit in any of 512 samples, 0 bytes decoded, 6 of 6 (NOT DECODED), while in the same load a packet whose first write was a J decoded `$A5 $5A $3C $C3` in 6 of 6 (CTL HWP). The missing J and the host IDLE line at the start (status `$000C`, against a driven J, `$0009`) change together, so which one matters is not separated; the cause is unexplained and no rule is served. EF-102 records packets from the host IDLE line not arriving at a self-sensing receiver: consistent, not a claim of its own; the pads here show the transmitter does send from IDLE.
- **not tested:**
  - SOP first with W1 and W2; a SOP written after a delay longer than the tested one;
  - whether the FS rise is a take at the bit boundary or a fixed latency: the FS release is near the 14-clock instruction floor; the LS releases sweep 105..125, falling 10 per run (unexplained);
  - IN low at the SOP write: the raw rows prove 8,000 clocks of nothing written; the sample-0 IN bit at the write (by the program's construction about 100,000 clocks into the run) rests on the program's own premise flag (`prm` = 0) and is not in the printed rows;
  - a receiver other than the pair's own; a SOP after a J written earlier but not followed by an IN rise; device mode.

*Controls:* CTL DP IN RISE SEEN (also through these 6 SYNC releases); MON; CTL HWP, which also excludes "the receiver was not running" as the cause of the non-decode (HWP's SOP is written at the same time after DIRH and decoded).
*Support:* single-run (one load); single observer; re-derived by a second reader 2026-11-13 (`pg-second-read.md`).
*Verdicts:* execution completed · observation DP IN WITHIN 4 BITS; pads OUTPUT; own receiver NOT DECODED (6 of 6) · conformance satisfies `HM:1501`; `SD:4595`'s wait is not satisfiable before the first SOP within the tested window
*Status:* accepted
*How proven:* the load-3 program (as EF-249); log `debug_261113-155646`, B:L61-78 and L156-160.
*Result:* `VERDICT SOPF FS … DP IN after the SOP WITHIN 4 BITS; pads OUTPUT (IDLE, then the sync K J K J K J KK); own receiver NOT DECODED` (B:L159), LS the same (B:L160). Raw FS r1 B:L61-63.

### EF-251 · A USB sniffer pair (`WRPIN %0_11011_0`, TT %00, host, the driver's baud) decoded the driver's `$A5 $5A` packet only when its own WXPIN D[14] equalled the driver's: the matched cell decoded 3 of 3 and the mismatched cell 0 of 3 for each of the four driver words, at baud 3932 and 491 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml` (`wrpin_data` sniffer sentence, line 21; `caveat`, line 19), as EF-240
*Kind:* characterization
*Relation to the documents:* silent.
*Extends:* EF-240, which printed the decode and did not judge it. In the same 24 runs the sniffer called %10 J at D[14] = 1 and %01 J at D[14] = 0 for all four words (RECEIVE FOLLOWS D14, J:L193): a second load of EF-240's reading, same result (support, in the index).
*Applicability:* as EF-248, observer 2 (load 4) only; jumpers P0→P2 and P1→P3.
*Coverage:*
- 4 driver words × sniffer D[14] 1 / 0 × 3 repeats = 24 runs; the packet is the hardware SOP + `$A5 $5A` after the J / K / SE0 / J stream. PLACE (the driver's own K / SE0 / J at the sniffer's three read points, %010 %100 %001) held 24 of 24.
- Matched cells W0 s1, W1 s0, W2 s1, W3 s0: `$A5 $5A` × 3 each; mismatched cells: 0 bytes × 3 each. The sniffer's K / SE0 / J at the read points: %010 / %100 / %001 where matched, %001 / %100 / %010 where mismatched.
- **not tested:**
  - a sniffer at a baud other than the driver's;
  - why the mismatched sniffer does not decode (only its [2:0] at three points and the decoded bytes are recorded; that it sees J and K swapped, so that the SOP pattern it looks for is absent, is an expectation, not something these runs show);
  - whether TT %00 USB pins apply the host pull-downs;
  - device mode; D[14] changed on a running sniffer.

*Controls:* SNIFFOK; CONT 3 of 3; PADKNOWN; PLACE 24 of 24; each word's matched cell decoding is its own positive control (the packet was sent and is decodable).
*Support:* single-run, one observer, 3 repeats; re-derived by a second reader 2026-11-13 (`pg-second-read.md`), whose own decode of the 24 status traces equals the program's.
*Verdicts:* execution completed · observation ONLY WITH THE DRIVER'S D14 · conformance not applicable
*Status:* accepted
*How proven:* the load-4 program (as EF-248); log `debug_261113-155815`, J:L73-144, L179-194.
*Result:* `VERDICT G5 SNIFFER DECODE … W0=DEC/NOT W1=DEC/NOT W2=DEC/NOT W3=DEC/NOT -> ONLY WITH THE DRIVER'S D14 …` (J:L194). `VERDICT G5 RECEIVE: FOLLOWS D14 …` (J:L193).

## 2026-12 from-Chip bench — Group B, one bare wire P0 to P2 (silicon, 2026-12-15, VO-J-169 .. VO-J-172, VO-J-174)

Source references in this section: `S:n` is the line n of `campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` as committed in `9b8c24a16` (the run's version); `L<n>` is the line n of `campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-160516.log`; `SD:`, `DS:` and `HM:` are the Silicon Doc, the Datasheet and the Hardware Manual text files under `engineering/ingestion/sources/`. Arm TH (VO-J-173) of the same run is VOID (its finder legs failed) and has no entry.

### EF-252 · On P0 as a 990 ohm smart-off DAC (`P_DAC_990R_3V`, code `$80`, DIR and OUT high), P0's own 1x ADC read the pad as loaded by P2's 1.5 kohm drive, not the DAC's internal level: pulling the node from the 1.5 kohm drive's low to its high moved P0's own ADC by 393,635 to 393,700 ppm of its GIO..VIO span and P2's ADC on the same wire by 393,938 to 394,224 ppm (the two differ by 267 to 524 ppm, 0.07 to 0.13 % of the change), in 3 of 3 runs — `CONFIRMED`
*KB:* `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_dac_990r_3v`, line 1134, "DAC 990Ω, 3.3V peak, ADC 1x → IN"; the same "ADC 1x → IN" at lines 1147, 1160 and 1173 for the 600, 123.75 and 75 ohm modes); `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml` (`z_register`, lines 46-47; `feedback_mode`, line 175) and `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` (`z_register`, lines 49-50), which say the smart DAC modes' ADC accumulation "can be used to measure loading on the DAC pin". No served line states where a DAC pin's own ADC samples (search at filing over `deliverables/ai/P2`, terms `own ADC`, `ADC 1x`, `if OUT`, `OUT=1`: the matches are the lines named here and unrelated pin-drive pages).
*Kind:* characterization · conformance
*Relation to the documents:* agrees with `DS:1116`, which names the DAC pin's input as "ADC, Pin 1x" (the ADC followed the pad), and with the `SD:3790` enable rule ("OUT enables ADC, M.[7..0] sets DAC level"), which this arm's control measured and found held (P0's reading with OUT high, 501,375 to 501,444 ppm, in range). Silent on where the ADC samples when the pad is loaded (the search record above; VO-J-171's search of 2026-12-06, terms DAC, own ADC, OUT; ledger check EF-071, EF-219 to EF-221, which settled the smart DAC modes' enable at TT %01 only). The served smart-DAC pages' "measure loading on the DAC pin" is about modes `%00010` and `%00011` (not run here) and is not a statement this entry tests. Not a conflict of documents. Lead: from-Chip hint g1 `dac_pin_own_adc` asked the question; named as the lead, not as agreement.
*Applicability:* Rev C P2, one board (P2 Edge/Eval, from the operator and the run sheet; N = 1), one bare wire P0 to P2 and nothing else on P0 to P15, 200 MHz from the 20 MHz crystal (`_clkfreq`); VIO not measured (every value is a fraction of the pin group's own GIO..VIO span, which P0 to P3 share, a DAC code, a clock count or a nominal ohm); `pnut-ts` v1.55.13 `-d`; built binary `build/test-bv-15-pad-analog-jumpered.bin`, 45,615 bytes, SHA-256 `676ecd2927e89e8a97f059fa6f67f0c747506d8190147650319e72455ea79933` (the container file; the log carries name and size only; not rebuilt); loaded to RAM by `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`); source `campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` at commit `9b8c24a16`; log `campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-160516.log`, 2026-12-15 16:05. The one run covers arms SN, DR, DF, DO, AR, TH and ST (EF-252 .. EF-257 for the arms that gave a result).
*Coverage:*
- Row DO: P0 `P_DAC_990R_3V` with code `$80` in M[7:0], DIR high, OUT high (its own ADC on, `SD:3790`), P1 metering P0's read state and P3 metering P2's; P2's ADC 1x (`P_ADC_1X`) reading the node; steps U0 (P2 not driving), DN (P2 drives low through 1.5 kohm: `P_ADC_1X | P_HIGH_1K5 | P_LOW_1K5`, DIR high, OUT low), UP (OUT high), FLL and FLH (P2's float drive, OUT low and high), OFF (P0's OUT low, printed only). Each reading is the sum of 8 SINC2 4,096-clock windows after 3 discarded, as a fraction of the pin's own GIO..VIO span, bracketed by that pin's GIO and VIO at the start and the end of every run. 3 runs, each in a fresh cog (S:226-243, S:2229-2373).
- d0 = f0(UP) − f0(DN) and d2 = f2(UP) − f2(DN): run 1 393,700 / 394,224; run 2 393,635 / 394,032; run 3 393,671 / 393,938. |d0 − d2| = 524, 397, 267 against the class tolerance |d2| / 10 + 1,000 = 40,422, 40,403, 40,394. SAMPLES-INTERNAL-LEVEL needed |d0| ≤ 1,000; d0 is 393,6xx, so it is excluded by the values.
- Row DOP (the + leg): P0's ADC 1x (DIR low) and P2's own ADC (P2 a 990 ohm DAC, OUT high) read the same unloaded change, `$40` to `$C0`: 498,221 / 498,134, 498,394 / 498,006, 498,393 / 498,194.
- Observed outside the pre-registered classes (printed only, gates nothing): with P0's OUT low (the DAC stays on, P0's own ADC off) P0's reading was −262,220 / −262,284 / −262,301 ppm. Run 1's equals −G / (V − G) of its own bracket (11,346 and 54,615), −262,220 by the script: the reading of an all-zeros bitstream. OUT gates the own ADC in this smart-off mode, as `SD:3790` states.
- **not tested:** the 600, 124 and 75 ohm modes; DAC codes other than `$80` (and `$40`, `$C0` in DOP); loads other than P2's 1.5 kohm drive and pad voltages other than its low and high; the smart DAC modes (EF-071, EF-219); TT %01 (the cog DAC channel); the DAC pin's ADC at gains other than 1x (its own modes force 1x); pins other than P0 and P2; other boards, VIO, clocks and temperature; what the ADC samples when the load is far smaller (the pad moved by about 0.39 of the span only).

*Controls:* brackets Z0 0 < GIO 11,346 to 11,349 < mid < VIO 54,614 to 54,616 < Z1 65,536 (P0) and 11,697 to 11,701 / 54,322 to 54,328 (P2) at the start of every run (positive, both rails); no meter timeout; U0 inside 50,000 .. 950,000 ppm for both ADCs (501,375 to 501,444 and 502,087 to 502,193: the ADC-on condition, measured on the row); + leg DOP, d2 ≥ 10,000 and |d0 − d2| = 87, 388, 199 against a tolerance of about 50,800; − leg, FLH against FLL moves neither reading by more than 93 ppm (limit 1,000); the wire check FOUND at the start and end of the arm and at all 13 checks (L38 .. L170, WIRE GATE PASSED L224); the composed words equal the hand-decoded ones (L37). The negative alternative, SAMPLES-INTERNAL-LEVEL, would have given d0 near 0; the reading shows 393,6xx with d2 ≥ 10,000 on the same run (the D2 of that class).
*Support:* single-run, 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15.md`) and an independent second reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-second-read.md`), whose verdicts agree; the figures above recomputed from the printed raw values at filing by `campaigns/2026-12-from-chip-bench/analysis/recompute-bv15.py`; no external agreement.
*Verdicts:* execution completed (no control or leg failed; the program prints NO VERDICT for one that does) · observation SAMPLES-PIN: P0's own ADC change equals P2's within 524 ppm of a 394,000-ppm change in every run · conformance agrees with `DS:1116` ("Pin 1x"); not applicable to a rule the documents do not state
*Status:* accepted
*How proven:* `campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` arm DO (S:2229-2373; design S:226-243); log `headless_261215-160516`, L101-L112 (rows L104-L106, control and legs L108-L110, verdict L111), wire L102-L103, suite gate L224.
*Result:* `VERDICT g1-dac-own-adc DO: SAMPLES-PIN (P0's own ADC follows the loaded pad, every run); run 1 d0 393700 d2 394224; run 2 d0 393635 d2 394032; run 3 d0 393671 d2 393938` (L111); raw `DO P0 own / P2 at U0 DN UP FLL FLH, then P0 at OFF, per run: | 501375/502193 303704/304037 697404/698261 501328/502287 501259/502264 OFF -262220 | …` (L105).

### EF-253 · With P0 in each smart-off DAC mode at code `$80` (DIR high, OUT low) and P2's 1x ADC on the node, P2's 1.5 kohm drive pulling the node down and up read each mode's source resistance, in units of that drive taken at its nominal 1.5 kohm, at −1.5 % to +2.0 % of the nominal 990, 600, 123.75 and 75 ohm (down and up pulls, every mode, 3 of 3 runs), with P2's ADC input in parallel on every step — `CONFIRMED`
*KB:* `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_dac_990r_3v`, `p_dac_600r_2v`, `p_dac_124r_3v`, `p_dac_75r_2v`, lines 1134, 1147, 1160, 1173: nominal 990, 600, 123.75 and 75 ohm with their 3.3 V and 2.0 V peaks); `application-notes/p2an003-dac-analog-signal-generation.yaml` (`output_configs`, line 127, "trading drive impedance against peak voltage"); `architecture/smart_pins.yaml` (`dac_per_pin`, line 51, "120-ohm (3ns) and 1k-ohm 8-bit DACs", rounded wording this entry does not test). The served text states the nominal values only: no measured source resistance, no tolerance and no loaded reading (search at filing over `deliverables/ai/P2`, terms `source resistance`, `990`, `124R`, `75 ohm`).
*Kind:* characterization · conformance
*Relation to the documents:* agrees with `DS:1116` to `DS:1119` (nominal 990, 600, 123.75 and 75 ohm), within the pre-registered ±25 % band (S:210-213), a design band of the program and not a tolerance any document states; the measured deviations are far inside it. Silent on a measured loaded source resistance (VO-J-170's search of 2026-12-06, terms DAC, resistance, full scale, 990; ledger check, EF-054, EF-055 and EF-063 cover which bits drive a DAC, EF-024 used a DAC as a source without stating its loading). Lead: from-Chip hint g1 `dac_modes_resistance_and_full_scale` asked the question; named as the lead, not as agreement.
*Applicability:* as EF-252 (Rev C, one P2 Edge/Eval board, bare wire P0 to P2, 200 MHz, VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4, `.bin` 45,615 bytes, SHA-256 `676ecd2927e89e8a97f059fa6f67f0c747506d8190147650319e72455ea79933`, source commit `9b8c24a16`, log `headless_261215-160516`). Every value is a ratio to P2's own 1.5 kohm drive taken at its nominal (`DS:1140`), so it is in nominal ohms: no calibrated reference or resistor was on the bench and no absolute ohm is claimed. N = 1.
*Coverage:*
- Rows 990R, 600R, 124R and 75R (P0 DIR high, OUT low, P3 metering P2) and a leg row with P0 in Pin Logic driving high through its 15 kohm drive; steps FS (code `$FF`, P2 not driving), MID (`$80`), DN (P2 pulls down through 1.5 kohm), UP (pulls up), FL (P2's float drive), ZERO (code 0). Ro / Rl = (fMID − fDN) / fDN from the down pull and (fUP − fMID) / (1 − fUP) from the up pull, times 1,500 ohm (S:202-224, S:2104-2226).
- Ro by the script, ohm, down pull / up pull over the 3 runs, with the deviation from nominal: 990R 978.6 to 979.7 / 975.5 to 977.0 (−1.04 % to −1.47 %); 600R 597.3 to 598.8 / 595.1 to 595.3 (−0.20 % to −0.81 %); 124R (nominal 123.75) 124.8 to 125.0 / 123.9 to 124.2 (+0.12 % to +1.04 %); 75R 75.7 to 76.5 / 76.2 to 76.4 (+0.91 % to +1.97 %). Both pulls in one class in every run.
- Each mode's down-pull Ro against 990R's (the 1.5 kohm load cancels): 600R 0.610 to 0.612 (nominal 0.606), 124R 0.1275 to 0.1278 (0.125), 75R 0.0773 to 0.0781 (0.0758): 0.6 % to 3.1 % above the nominal ratios, independent of the load's value.
- The leg row, a nominal 15 kohm source: down-pull Ro 14,480 to 14,515 ohm (Ro / Rl 9.65 to 9.68, −3.2 % to −3.5 % of 15,000). Its up-pull values (13,500 to 17,922) rest on a reading 1.1 to 1.4 thousand ppm from the rail and are not used.
- **not tested:** DAC codes other than `$80` for Ro and `$FF` for full scale (EF-254); loads other than P2's nominal 1.5 kohm, so one loaded point per direction and no linearity of the source; the 1.5 kohm drive itself (taken at nominal; a common error in it would move all four modes together, which the ratios above do not show); the smart DAC modes; pins other than P0 as the source and P2 as the load; absolute volts and ohms; other boards, VIO, clocks and temperature. P2's 1x ADC input is on the node in every step and is inside the figures (both verdict texts say so).

*Controls:* bracket row 990R (the only row printed whole; the other rows hold as `brackets` in the control line): P0 GIO 11,344 to 11,355, VIO 54,610 to 54,616, P2 GIO 11,693 to 11,707, VIO 54,315 to 54,328, Z0 0 and Z1 65,536, in every run; no meter timeout; the DAC route, fFS > fMID > fZERO by at least 5,000 ppm per step: the least step in any mode and run is 300,943 ppm (FS − MID) and 303,505 ppm (MID − ZERO); + leg, the 15 kohm source reads Ro / Rl above 3 (9.65 to 9.68), resolved by 893,449 ppm in run 1; − leg, P2's float drive reads within 500 ppm of the unloaded MID in every mode and run (largest |FL − MID| 188 ppm); the wire check FOUND at the start and end of the arm (L79, L80) and at all 13 checks; words equal the hand-decoded ones (L37).
*Support:* single-run, 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15.md`) and an independent second reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-second-read.md`), whose verdicts agree; the figures above recomputed from the printed raw values at filing by `campaigns/2026-12-from-chip-bench/analysis/recompute-bv15.py` (the script's down and up Ro equal the program's printed values to the hundredth, within 0.01 ohm of truncation); no external agreement.
*Verdicts:* execution completed · observation AT-NOMINAL for 990R, 600R, 124R and 75R (up and down pulls both within the ±25 % band in every run, in fact within 2 %) · conformance agrees with `DS:1116` to `DS:1119` in nominal ohms, at the tested scope; the ±25 % band is not a documented tolerance, and nothing here is an accuracy figure
*Status:* accepted
*How proven:* arm DR of the test program (S:202-224, S:1970-2103, S:2104-2226); log `headless_261215-160516`, L78-L100 (bracket L81, rows L82-L86, control and legs L89-L91, verdicts L92-L95, sub-reading L100), wire L79-L80, suite gate L224.
*Result:* `VERDICT g1-dac Ro 990R: AT-NOMINAL (Ro from the up and the down pull within +/- 25 % of nominal, every run; Rl taken at 1.5 kohm nominal; with P2's 1x ADC input on the node)` and the same for 600R, 124R and 75R (L92-L95); raw `DR 990R: FS MID DN UP FL ZERO, Ro dn / up ohm (Rl 1.5 kohm nominal), per run | 999202 502111 303824 698498 502135 2393, Ro 978.95/977.04 -1.1%/-1.3% | …` (L82), 600R (L83), 124R (L84), 75R (L85).

### EF-254 · At code `$FF`, each smart-off DAC mode with P2's 1x ADC on the node read 998,873 to 1,000,000 ppm of P2's own GIO..VIO span in the 3.3 V modes (990 and 124 ohm) and 606,249 to 608,952 ppm in the 2.0 V modes (600 and 75 ohm), in 3 of 3 runs, inside the band the datasheet's peaks give over VIO 3.15 to 3.45 V (956,522 to 1,047,619 ppm and 579,710 to 634,921 ppm) — `CONFIRMED`
*KB:* as EF-253 (`language/spin2/symbols/spin2-builtin-symbols-complete.yaml`, lines 1134, 1147, 1160, 1173, the nominal peaks 3.3 V and 2.0 V; `application-notes/p2an003-dac-analog-signal-generation.yaml`, line 127). The served text states the peaks only as part of each mode's description; it gives no measured full scale and no fraction of VIO (search as EF-253).
*Kind:* characterization · conformance
*Relation to the documents:* agrees with `DS:1116` to `DS:1119` (the 3.3 V and 2.0 V peaks) over `DS:2161` (VIO 3.15, 3.3 and 3.45 V): the reading lies in the band those two give. The band is the program's derivation of them (S:660-694), a nominal-VIO test. Silent on a measured full scale (search as EF-253). Lead: from-Chip hint g1 `dac_modes_resistance_and_full_scale` asked the question; named as the lead, not as agreement.
*Applicability:* as EF-253 (and EF-252). Every value is a fraction of P2's own GIO..VIO span; VIO was not measured, so no absolute volt is claimed. N = 1, no calibrated reference.
*Coverage:*
- Full scale fFS at code `$FF` per mode and run, ppm of the span: 990R 999,202 / 999,084 / 998,873; 124R 1,000,000 / 999,953 / 999,906; 600R 608,625 / 608,830 / 608,952; 75R 606,249 / 606,259 / 606,311. A 124R reading of 1,000,000 equals the VIO reference's own reading (the node read as high as the VIO reference), not a rail: the 1x window's VIO reading is about 54,320 of 65,536.
- The 2.0 V modes against the 3.3 V modes: 600R / 990R 0.609 to 0.610, 75R / 124R 0.606; the nominal ratio is 2.0 / 3.3 = 0.606.
- **not tested:** codes other than `$FF` for full scale; DAC linearity; the VIO value (the band is for VIO 3.15 to 3.45 V as the datasheet gives it, and the reading is a fraction of the group's own span); absolute volts; the smart DAC modes; pins other than P0 as the source and P2 as the reader; other boards, clocks and temperature. P2's 1x ADC input stays on the node (both verdict texts say so).

*Controls:* as EF-253 (the same rows and runs): brackets, no meter timeout, the DAC route (fFS > fMID > fZERO by at least 300,943 ppm per step against a 5,000-ppm gate), the − leg (|FL − MID| at most 188 ppm), wire check FOUND at the start and end (L79, L80) and at all 13 checks, words (L37).
*Support:* single-run, 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15.md`) and an independent second reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-second-read.md`), whose verdicts agree; the figures above recomputed from the printed raw values at filing by `campaigns/2026-12-from-chip-bench/analysis/recompute-bv15.py`; no external agreement.
*Verdicts:* execution completed · observation IN-DS-BAND for 990R, 600R, 124R and 75R, every run · conformance satisfies `DS:1116` to `DS:1119` over `DS:2161` at code `$FF`, in fractions of VIO, at the tested scope
*Status:* accepted
*How proven:* arm DR of the test program (S:202-224, S:2088-2103, S:2104-2226; bands S:660-694); log `headless_261215-160516`, L81-L86 (rows L82-L85), verdicts L96-L99, wire L79-L80, suite gate L224.
*Result:* `VERDICT g1-dac FS 990R: IN-DS-BAND (band 956,522 .. 1,047,619 ppm: 3.3 V over VIO 3.45 .. 3.15 V, DS:1116 / :1118, DS:2161; with P2's 1x ADC input on the node)` (L96), 600R `579,710 .. 634,921 ppm` (L97), 124R (L98), 75R (L99); raw FS first column of L82-L85.

### EF-255 · Across the five ADC gains 1x to 100x, the null code of a pin's ADC read through the other pin's 124 ohm DAC (the DAC code at which the reading is half of the pin's own all-ones reading) was not fixed: it rose with gain by 1.44 to 1.50 codes (P2's ADC) and 1.88 to 2.00 codes (P0's ADC), in 3 of 3 runs, and each run's five nulls lay within 0.04 code of a fit n = c + a / g, inside the pre-registered half code; the test does not tell that fit from a step between 1x and 10x then flat, and does not separate the ADC's input load from its offset — `CONFIRMED`
*KB:* `application-notes/p2an001-single-pin-instrumentation-adc.yaml` (`gotchas`, line 100, "The pin-to-pin spread is unknown"; this entry does not measure that spread); `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (`gain_mode_window`, lines 223-225, the window centred near 1.64 V from EF-024). The served text states no null code, offset or its change with gain (search at filing over `deliverables/ai/P2`, terms `null code`, `offset` near `gain`, `nulls`: the one ADC hit is the p2an001 single-pin offset at line 100).
*Kind:* characterization
*Relation to the documents:* silent: no document gives an offset or null across the gain modes (VO-J-169's search of 2026-12-06, terms ADC, null, gain, offset, spread; ledger check, EF-024 measured the gain windows of one pin and the single-pin error, not a null across gains on one pin or across pins). `DS:1111` to `DS:1115` give the five gains. Not about the pin-to-pin spread of the GIO and VIO references (BV-12 arm SP) or the spread against an external reference, which stay open in the register. Lead: from-Chip hint g1 `adc_per_pin_spread`, its offset-versus-gain nulls only; named as the lead, not as agreement.
*Applicability:* as EF-252 (Rev C, one P2 Edge/Eval board, bare wire P0 to P2, 200 MHz, VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4, `.bin` 45,615 bytes, SHA-256 `676ecd2927e89e8a97f059fa6f67f0c747506d8190147650319e72455ea79933`, source commit `9b8c24a16`, log `headless_261215-160516`). The nulls are in codes of the other pin's 124 ohm DAC ladder, interpolated to 1/16 code; N = 1.
*Coverage:*
- Rows: P2's ADC at each of 1x, 3.16x, 10x, 31.6x and 100x with P0's 124 ohm DAC driving (P3 metering P2), and P0's ADC at each gain with P2's DAC driving (P1 metering P0); each scan codes 96 to 159 in steps of 4, the null the one code step where the reading crosses (Z0 + Z1) / 2 of the same run, interpolated to 1/16 code (S:151-200, S:1576-1610). 3 runs, each in a fresh cog; every pin bracketed by its own group's GIO and VIO at both ends.
- Nulls in codes over the 3 runs (printed hundredths, truncated; the script restored the sixteenths): P2 1x 126.00 to 126.06, 3.16x 127.00 to 127.06, 10x 127.37, 31.6x 127.43, 100x 127.50; P0 1x 126.37 to 126.50, 3.16x 127.75, 10x 128.18, 31.6x 128.31, 100x 128.31 to 128.37. Per run, null at 100x less null at 1x (max − min, as the nulls rise in gain order): P2 1.4375, 1.5000, 1.4375; P0 1.9375, 1.8750, 2.0000 codes, each above the 1-code NULL-FIXED bound. P0's null less P2's per gain 0.31 to 0.87 code (L76; each read through the other pin's ladder and ADC).
- The shape: the step from 1x to 3.16x is 0.94 to 1.06 code (P2) and 1.25 to 1.38 (P0); the 10x, 31.6x and 100x nulls lie within 0.13 code (P2) and 0.13 to 0.19 code (P0) of each other.
- Fits by the script, largest residual of the five nulls in a run, in codes: n = c + a / g (the program's form, x = 1000 / g) 0.040, 0.029, 0.024 (P2) and 0.034, 0.029, 0.010 (P0), the same to 0.001 with x = 1 / nominal gain; the program's printed `residual 0.00` is an integer truncation (under 1/16 code), not an exact fit. For comparison, not pre-registered: one step (1x alone against the other four, two parameters) 0.28 to 0.41 code; 1x and 3.16x free then one level from 10x to 100x (three parameters) 0.06 to 0.10 code. All are inside the pre-registered half code; the c + a / g residual and the three-parameter step's differ by 0.02 to 0.09 code, about one interpolation step (0.0625 code). The half-code bound does not exclude a step model, and this test does not tell the two forms apart.
- The ADC input load is not separated from the offset: P2's ADC input puts a gain-dependent load on the 124 ohm DAC's node (EF-256: about 500 kohm nominal at 1x, 16 to 61 kohm at 31.6x and 10x, 5.8 to 24 kohm at 100x depending on the drive). By the script, a load of that size returned to GIO shifts the DAC code that reaches a given node by 127.5 × 123.75 / Rx codes: 0.03 at 1x, 0.67 to 2.7 at 100x, and 0 if the load returns to the null's own level. That is the size of the 1.4 to 2 code movement, no leg varies it, and P0's ADC input load (the P0-side rows) was not measured. The known pull-up of the shift leg is not this effect. So the movement is not attributed to the ADC's offset, to its input load, or to both.
- **not tested:** the reciprocal-gain law as a law (no more than five points per pin and run, a total movement of 1.4 to 2 codes); ladder non-linearity between adjacent codes (the same codes serve every gain); offsets that depend on VIO or temperature; pins other than P0 and P2; DAC modes other than 124 ohm; the GIO and VIO reference spread (BV-12 arm SP); an external reference.

*Controls:* the program's control line (L61): every row's bracket Z0 < GIO < mid < VIO < Z1 for both pins at its start and end, every run, no meter timeout (only row 0 printed whole, L42; the other rows read `brackets yes`); + leg, the step per code at the null larger at 100x than at 1x, every run (P2 150 to 156 against 13,974 to 14,034; P0 154 to 160 against 14,592 to 14,608); − leg, ADC GND scanned the same way finds no null (printed as held; the scan is not printed); route legs, the 1x rise from code 96 to 159 is 10,460 to 10,472 (P2) and 10,638 to 10,646 (P0) of 65,536 against a threshold of 3,277, and no null is missing at any gain; shift leg, P0's and P2's own 1.5 kohm pull-up moved the null lower by 10.43 to 10.81 codes at 1x and 100x (nominal about 10, printed L53 and L54); the wire check FOUND at the start and end of the arm (L40, L41) and at all 13 checks; words (L37).
*Support:* single-run, 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15.md`) and an independent second reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-second-read.md`), whose verdicts agree; the fit figures above recomputed from the printed nulls at filing by `campaigns/2026-12-from-chip-bench/analysis/recompute-bv15.py` (equal to the first reader's hand figures to the digits shown); no external agreement.
*Verdicts:* execution completed · observation the nulls are not fixed (spread 1.44 to 2.00 codes against the 1-code bound, every run, both pins); NULL-FITS-RECIPROCAL-GAIN as the pre-registered class (every residual under half a code, both pins), a statement of fit within the pre-registered tolerance and not of a law or a mechanism · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* arm SN of the test program (design S:151-200; fit S:1707-1761; arm S:1763-1965); log `headless_261215-160516`, L39-L77 (bracket L42, nulls L43-L52, shift rows L53-L54, control and legs L61-L73, verdicts L74-L75, sub-reading L76, lend L77), wire L40-L41, suite gate L224.
*Result:* `VERDICT g1-spread SN P2: NULL-FITS-RECIPROCAL-GAIN (spread > 1 code, every residual of the hypothesis c + a / g <= 1/2 code, every run); run 1 spread 1.43 residual 0.00; run 2 spread 1.50 residual 0.00; run 3 spread 1.43 residual 0.00` (L74); P0 `spread 1.93 / 1.87 / 2.00` (L75); raw `SN P2 (P0's DAC drives) 1x: null code (slope) per run 126.06 (154) 126.00 (150) 126.06 (156)` (L43) through `SN P0 (P2's DAC drives) 100x: … 128.31 (14608) 128.37 (14592) 128.37 (14594)` (L52).

### EF-256 · P2's ADC input put a load on P0's drive at every gain from 1x to 100x: with P0's 1x ADC driving its own pad up and down through its 150 kohm drive, the up-minus-down reading was lower, with P2 in the ADC mode than with P2 in Pin Logic input, by 143,415 to 143,679 ppm of the span (1x), 323,840 to 324,094 (3.16x), 533,132 to 533,297 (10x), 674,049 to 674,179 (31.6x) and 733,228 to 733,850 (100x), in 3 of 3 runs; a known 150 kohm load on P2 read 148.5 k to 148.7 k ohm, and at 10x and above the extra load in nominal ohms of P0's drive depends on the drive used, so no single input resistance is claimed there — `CONFIRMED`
*KB:* none states it. `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (`operation`, line 10, "The A input is sampled on every clock") is the page it would sit on; no served line gives an ADC input resistance, impedance or load (search at filing over `deliverables/ai/P2`, terms `input resistance`, `input impedance`, `loads the`: no match; `impedance` in the ADC pages: no match).
*Kind:* characterization
*Relation to the documents:* silent (VO-J-172's search of 2026-12-06, terms ADC, input resistance, load: `DS:820` and `HM:584` show a 1-megohm figure in the crystal input configurations only; ledger check, EF-024 ran a DAC through a jumper into an ADC and did not state loading). Lead: from-Chip hint g1 `adc_input_resistance`, whose two series resistors are replaced here by the on-chip drive modes' nominal resistances because no resistors were on the bench; named as the lead, not as agreement.
*Applicability:* as EF-252 (Rev C, one P2 Edge/Eval board, bare wire P0 to P2, 200 MHz, VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4, `.bin` 45,615 bytes, SHA-256 `676ecd2927e89e8a97f059fa6f67f0c747506d8190147650319e72455ea79933`, source commit `9b8c24a16`, log `headless_261215-160516`). Every Rx is in nominal ohms of P0's on-chip drive (`DS:1141`, `DS:1142`); no calibrated resistor or reference; N = 1.
*Coverage:*
- Rows: P2 in each ADC gain mode (DIR low), AR+ (P2 in Pin Logic driving low through 150 kohm, a known load), AR− (P2 DIR high, float drive). Steps A (P2 in Pin Logic input, DIR low) and B (P2 in the row's state), each with P0 (ADC 1x with its own drive; P1 metering P0) driven up then down through 150 kohm, then through 15 kohm, then A again (drift). d = f(up) − f(down) = Rload / (Rload + Rd) whatever voltage the loads return to, so Rd / Rx = 1 / dB − 1 / dA (S:245-264, S:2378-2563).
- dA − dB, ppm, per gain over the 3 runs, 150 kohm drive: 1x 143,415 to 143,679; 3.16x 323,840 to 324,094; 10x 533,132 to 533,297; 31.6x 674,049 to 674,179; 100x 733,228 to 733,850; against the 1,000-ppm class margin. dA is 769,782 to 770,224 ppm on every row and run, and the largest |dA − dA2| (A against its repeat) is 185.
- Rx by the script, ohm of the nominal drive, over the 3 runs (the program's printed Rx equals the 150 kohm figure at 1x to 31.6x and the 15 kohm figure at 100x, where dB at 150 kohm, 36,367 to 36,664 ppm, is under the program's 50,000-ppm floor, within 1 ohm):

  | Gain | 150 kohm drive | 15 kohm drive |
  |---|---|---|
  | 1x | 503,534 to 504,495 | 498,994 to 500,167 |
  | 3.16x | 158,971 to 159,130 | 157,360 to 157,906 |
  | 10x | 51,258 to 51,286 | 60,998 to 61,056 |
  | 31.6x | 16,414 to 16,447 | 31,367 to 31,392 |
  | 100x | 5,725 to 5,775 (dB under the floor) | 23,738 to 23,748 |

  The two drives agree to 1 % at 1x and 3.16x (run 1 ratio 1.011, 1.010) and disagree at 10x (0.840), 31.6x (0.524) and 100x (0.242). The load P2's ADC input puts on the node therefore depends on the pad level or the drive, which the design left open ("a load that depends on the pad voltage", S:263-264); the mechanism is not established, and no single input resistance is claimed at 10x and above.
- The known load on the same path (AR+, P2 driving low through 150 kohm): 148,481 / 148,697 / 148,539 ohm on the 150 kohm drive and 147,376 / 147,415 / 147,873 on the 15 kohm drive, 0.9 % to 1.8 % under the 150,000 nominal: the method reads a linear known load to about 2 % on both drives.
- AR− (P2 float drive): dA − dB = 185, −23, 138 ppm, within the ±1,000 margin; no load is resolved above 88.8 M ohm (printed bound; the script gives 88.82 M for run 1, the program's integer arithmetic accounting for the difference).
- **not tested:** P2 only as the loaded pin (P0's ADC input as a load on a DAC was not measured); P0's 1x ADC as the only reader; Pin Logic input as the reference state, so the extra load is relative to it; two drives (150 kohm and 15 kohm) at nominal and one pad swing each, so the dependence on pad level is not mapped; static levels only (windows of 4,096 clocks), no dynamic input impedance; pins other than P2; other boards, VIO, clocks and temperature.

*Controls:* the reader sees its own drive, dA ≥ 769,782 ppm against the 50,000 floor, on every row and run; drift A against A2 at most 185 ppm (limit 1,000); brackets for both pins at both ends of every row (row 1x printed whole: P0 GIO 11,349 to 11,353, VIO 54,615 to 54,616, P2 GIO 11,694 to 11,697, VIO 54,311 to 54,319); no meter timeout; + leg, the known 150 kohm load read as LOADS and as 148.5 k to 148.7 k ohm in every run (dA − dB 336,670 to 336,979); − leg, the float drive read NO-EXTRA-LOAD-RESOLVED in every run, so re-configuring P2 does not by itself change dA − dB; the wire check FOUND at the start and end of the arm (L114, L115) and at all 13 checks; words (L37).
*Support:* single-run, 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15.md`) and an independent second reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-second-read.md`), whose verdicts agree; the Rx figures above recomputed from the printed raw values at filing by `campaigns/2026-12-from-chip-bench/analysis/recompute-bv15.py` (the first reader's hand figures for the 15 kohm drive, good to about 1 %, agree within 0.04 %); no external agreement.
*Verdicts:* execution completed · observation LOADS at 1x, 3.16x, 10x, 31.6x and 100x, every run (+ leg and − leg held); Rx not one resistance at 10x and above (drive-dependent) · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* arm AR of the test program (S:245-264; S:2378-2563); log `headless_261215-160516`, L113-L134 (bracket L116, rows L117-L123, repeats L124-L126, control and legs L127-L129, verdicts L130-L134), wire L114-L115, suite gate L224.
*Result:* `VERDICT g1-adc-load AR 10x: LOADS (Rx per run above, in ohms of P0's drive taken at nominal)` and the same for 1x, 3.16x, 31.6x and 100x (L130-L134); raw `AR 10x: dA dB dA2 (150k) dA15 dB15, extra load ohm (nominal Rd), per run | 769977 236680 769978 969696 783131 Rx 51257 | …` (L119), 100x `… 769958 36541 770027 969422 601165 Rx 23738 | …` (L121), AR+ (L122), AR− (L123).

### EF-257 · At 10x and 100x, with P2's ADC bitstream held on a rail for 100 µs (496 of 496 pre-window samples at 1 after P0's 124 ohm DAC at `$FF`, 0 of 496 after `$00`), P2's bitstream was off the rail and at the null's density within W + 28 = 540 clocks (2.70 µs at 200 MHz) of the step of P0's DAC to P2's null code (127 at 10x, 128 at 100x): the 256 samples from 512 clocks after the frame F held 125 to 126 ones at 10x and 152 to 155 at 100x, and their first 32 samples 15 to 16 and 18 to 20, in 3 of 3 runs on all four rows; the bound is 540 clocks and no finer — `CONFIRMED`
*KB:* none states it. No served line gives an ADC overdrive, recovery or step response (search at filing over `deliverables/ai/P2`, terms `overdrive`, `wind-up`: no match; `saturat` matches only unrelated hub-saturation and integer-clamp lines; `recover`, `step response`, `settl` in the ADC pages: no match). The nearest served statement, `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (`notes`, line 220, "accurate starting on the third sample"), concerns the filter's start-up, not an input held past the gain window.
*Kind:* characterization
*Relation to the documents:* silent (VO-J-174's search of 2026-12-06, terms ADC, overdrive, step, saturate; ledger check, EF-024 swept the gain windows slowly and no entry steps an input past the window and reads the return). The capture basis is `SD:3767` (a non-smart pin's A drives its IN) with `SD:1372` and `SD:1296` (the 1-pin capture). Lead: from-Chip hint g1 `adc_step_response_and_overdrive` asked the question; named as the lead, not as agreement.
*Applicability:* as EF-252 (Rev C, one P2 Edge/Eval board, bare wire P0 to P2, 200 MHz, VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4, `.bin` 45,615 bytes, SHA-256 `676ecd2927e89e8a97f059fa6f67f0c747506d8190147650319e72455ea79933`, source commit `9b8c24a16`, log `headless_261215-160516`). P2's IN captured by the streamer, 1 pin to hub bytes, 8,192 samples one per clock; W = 512 clocks is the program's design window; the null codes are SN's (arm SN of this run, EF-255), rounded.
*Coverage:*
- Rows at 10x and at 100x: ODH (P0's 124 ohm DAC at `$FF` for 100 µs, then the null code), ODL (`$00`, then the null), each with the saturation finder, the late-action finder (ODT and ODTL, the action 2,000 clocks later), the visibility rows ODX and ODXU, ODN (the null held, the − leg) and ODS (an in-range step). F = 1,541 from CAP0's DRVL edge; the action of the OD rows is a WRPIN of P0's DAC word, so the window placed W after F also holds that chain's lag (S:305-406, S:3372-3568).
- Pre window (F − 512 .. F − 17): constant on the right rail in every run, ODH at 1 (496 of 496) and ODL at 0 (0 of 496). Class window `[F + 512, +256)` ones, first 32 samples, tail density (samples 4096 to 8191), over the 3 runs: 10x ODH 125 to 126, 15 to 16, 2,006 to 2,009; 10x ODL 125 to 126, 15 to 16, 2,009 to 2,010; 100x ODH 152 to 153, 18 to 20, 2,444 to 2,453; 100x ODL 154 to 155, 18 to 19, 2,477 to 2,479. The null held (ODN) reads 126 at 10x and 154 to 155 at 100x in the same window, so from either rail the stream is at the null's density, 49 % (10x) and 59 % to 61 % (100x) of 256, by F + 512.
- First sample off the rail S, clocks after F, printed only (a single stray bit moves it, and it is counted from CAP0's DRVL edge, not the pad): 10x ODH 309, 10x ODL 345, 100x ODH 438 to 440, 100x ODL 344 to 345. The in-range step S (ODS) at 100x is 127 to 128, the lag of a WRPIN step from an in-range level; the 10x ODS has no defined S (null − 4 is inside the 10x window). So at 100x the first departure from the rail came 216 to 313 clocks after an in-range step's. The claim is the 540-clock bound; S is the first off-rail sample as observed and no return time.
- **not tested:** overdrive lengths other than 100 µs; gains other than 10x and 100x; 20 and 80 MHz; a return time finer than W + 28 = 540 clocks (a lag under W is not told from a prompt return, and the action chain's lag is inside F); a return that begins more than 28 samples into the window; the modulator's internal state (the bitstream is read, not the integrator); a drive other than P0's 124 ohm DAC; other boards, VIO and temperature.

*Controls:* CAP0 one edge at F = 1,541 in all three runs (accepted 1,008 to 3,000); CAP13 edge 1,554 (+13), CAPJ 1,542 (+1), CAPR 1,541 (+0), and the action stamp less the edge 1 in all four rows; every capture XFI set at the first poll and 1,013 to 1,023 of 1,024 bytes changed; STG 179 to 181 ones before and 835 to 837 after, STV 834 to 836 before and 179 to 180 after (the right order); the borrowed control, SN's controls, P2 legs and P2 shift leg held, and the lent nulls 127 and 128 (L77); + leg, the finder hold (ODT wd 256 and ODTL wd 0 at both gains: a held rail reads held), the finder late window (wl and el in range: the late action is seen within W + 28) and the visibility rows (ODX wd 0, ODXU wd 256, pre not constant: ones 242 to 244 at 10x, 298 to 299 at 100x); − leg, ODN pre not constant with the tail density in range (2,008 to 2,009 at 10x, 2,465 to 2,467 at 100x); the wire check FOUND at the start and end of the arm (L169, L170) and at all 13 checks; words (L37).
*Support:* single-run, 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15.md`) and an independent second reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-second-read.md`), whose verdicts agree; the figures above taken from the printed raw rows by script at filing; no external agreement.
*Verdicts:* execution completed · observation RETURN-WITHIN-W for 10x ODH, 10x ODL, 100x ODH and 100x ODL, every run (returned within W + 28 clocks; a lag under W not told apart) · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* arm ST of the test program (design S:305-406; arm S:3372-3568; classes S:3259-3283); log `headless_261215-160516`, L168-L223 (F L171, capture rows L172-L179, OD rows L180-L195, controls and legs L196-L207, L211-L219, verdicts L208-L209 and L220-L221, ODS sub-readings L210 and L222), wire L169-L170, suite gate L224.
*Result:* `VERDICT g1-overdrive ST 10x ODH: RETURN-WITHIN-W (returned within W + 28 clocks; W = 512, a design window: wd 26 .. 230, we 4 .. 28, tail in range, every run; a lag under W not told apart; D2: pre, finder hold, visibility, CAP); run 1 S 309 ones 496 wd 126 we 16 fin 496/125/16; run 2 S 309 ones 496 wd 126 we 16 fin 496/126/16; run 3 S 309 ones 496 wd 125 we 15 fin 496/125/16` (L208); 10x ODL (L209), 100x ODH (L220), 100x ODL (L221); raw `OD 10x ODH: | edge -1 st 1542 xfi 1 wr 1020 pre 1 ones 496 S 309 B 3 tail 2008 wd 126 wl 125 we 16 el 16 | …` (L180), 100x ODS `… pre 0 ones 0 S 128 …` (L193).

## 2026-12 from-Chip bench — Group B re-run, one bare wire P0 to P2 (silicon, 2026-12-15, VO-J-173; second load of VO-J-170 .. VO-J-172, VO-J-174)

Source references in this section: `S:n` is the line n of `campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` as committed in `8986c5e37` (the re-run's version); `L<n>` is the line n of `campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-163856.log`; `R1:L<n>` is the line n of `headless_261215-160516.log` (the first load, EF-252 .. EF-257); `SD:`, `DS:` and `HM:` are the Silicon Doc, the Datasheet and the Hardware Manual text files under `engineering/ingestion/sources/`. The first load's arm TH was VOID (its finder legs failed); this load's program fixed the finder (design S:65-106) and is the first to give arm TH a verdict.

### EF-258 · With P0's 990 ohm DAC swept 0 to 255 to 0 through one wire and P2 reading its own pad in Pin Schmitt (`P_SCHMITT_A`, DIR low), P2's IN first read high at DAC code 163 on the rising sweep and last read high at code 88 on the falling sweep, a hysteresis of 75 codes (about 0.29 of the pin group's VIO nominal; 74 to 76 codes at the one-code resolution of each trip), the same to the sixteenth of a code in 3 of 3 runs, while Pin Logic, Pin > D and Pin > Adj read the same sweep with no rising-against-falling difference — `CONFIRMED`
*KB:* `architecture/io_pin_timing.yaml` (`input_logic_threshold_Vih`, `not_stated_by_any_source`, lines 207-212: "Schmitt-trigger switching thresholds, and hysteresis in millivolts ... the hysteresis they produce is not documented"); `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_schmitt_a`, line 985, "Schmitt trigger A → IN, output OUT"); `architecture/pin-drive-configuration.yaml` (line 98, the logic / Schmitt / comparator mode family). Search at filing 2026-12-15 over `deliverables/ai/P2`: `hysteresis` matches `architecture/io_pin_timing.yaml` only (the statement above); `Schmitt` matches the symbol and pin-drive pages, smart-pin mode lists, two application-note and OBEX mentions of using the mode, and board pages' LED buffers; none states a Schmitt trip point or a hysteresis.
*Kind:* characterization
*Relation to the documents:* silent. `DS:1103` and `DS:1104` list the Pin Schmitt modes and `DS:2163` gives one input logic threshold band (Vxxyy x 0.3 / 0.5 / 0.7); neither gives a Schmitt trip point or a hysteresis (VO-J-173's search of 2026-12-06, terms threshold, comparator, Schmitt; the filing search above). Ledger check: no EF reads a pad threshold. Both measured trips, 0.345 and 0.639 of VIO nominal (88 and 163 of 255), lie inside the 0.3 to 0.7 band `DS:2163` gives for the logic threshold; that is an observation, not a conformance claim (the band is not a statement about the Schmitt mode). Lead: from-Chip hint g1 `pad_input_thresholds` asked the question; named as the lead, not as agreement.
*Applicability:* Rev C P2, one board (P2 Edge/Eval, from the operator and the run sheet; N = 1), one bare wire P0 to P2 and nothing else on P0 to P15, 200 MHz from the 20 MHz crystal; VIO not measured (the unit is a DAC code of P0's 990 ohm DAC, 1 code = VIO / 255 nominal, whose linearity and offset are unstated; the DR rows of the same load give 3,908.6 ppm of the group's span per code against the nominal 3,921.6); `pnut-ts` v1.55.13 `-d`; built binary `build/test-bv-15-pad-analog-jumpered.bin`, 48,103 bytes, SHA-256 `525c3dd432f1feefcd827fa40e0480695556aaf01243d148ce1497eb2b3b4b4a` (the container file `bench/build/test-bv-15-pad-analog-jumpered.bin`; the log carries name and size only; not rebuilt); loaded to RAM by `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`); source `campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` at commit `8986c5e37`; log `campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-163856.log`, 2026-12-15 16:38.
*Coverage:*
- Row PS (S:3075, S:3126-3156): P0 `P_DAC_990R_3V` (DIR high, OUT low) stepped by WRPIN through codes 0 to 255 then 255 to 0 (512 steps), each step waiting 2,000 clocks and then reading P2's IN 16 times 22 clocks apart; P2 `P_SCHMITT_A`, DIR low, no smart mode. Per half, U = 256 − (rising sum) / 16 and Dn = 256 − (falling sum) / 16, in 1/16 code; H = U − Dn. 3 runs, each in a fresh cog.
- Raw, every run: U 163.00 (code 162 read low, code 163 read high), Dn 88.00 (code 88 read high, code 87 read low), H 75.00, ends 0/16/16/0 (0 of 16 at code 0 and 16 of 16 at code 255, both halves), band 0/0 (no step read 1 to 15 of 16), cross 1/1 (one change per half), sum 4,176 = (93 + 168) x 16. The class boundary is H >= 2 codes; H is 75.
- Size: 75 codes = 75 / 255 = 0.294 of VIO nominal; with the DR rows' measured slope 0.293; one code of resolution at each trip gives 0.289 to 0.298. The size rests on a DAC whose linearity and offset are unstated; N = 1, Rev C, P2's pad only. No absolute volt is claimed.
- No generic sweep lag: on the same sweep, engine and reduction, Pin Logic reads U = Dn = 121.00 (L139) and Pin > D and Pin > Adj read U = Dn at all six levels (L145-L150), levels that bracket PS's trips ($40 to $C0 contains 88 and 163). A settling lag or any direction-dependent shift of the path (P0's DAC, the wire, P2's pad, the 2,000-clock settle) would give those rows U > Dn too; they give U = Dn. This is an argument from equal rows, not a leg.
- **What the finder legs are, and are not.** The finder legs (SN and SNP, L153-L154) are digital: P1, with no wire, drives its pad in Pin Logic from the same `OUTNC` at each step, and P2 reads it through A = relative -1 at DIR low. They proved the sweep loop, the `OUTNC` addressing, the A = -1 selector, the 16 reads and the reduction (a known 64-code hysteresis came back exactly). They did not run P2's own pad, its Schmitt input path or P0's DAC. So **a lag specific to the Schmitt input path is not excluded**; a generic sweep lag is (PL, PD and PC read U = Dn).
- **not tested:** P0's own thresholds, other pins, P2's other groups, a second board; Pin Schmitt with DIR high or an output driven; the Adj Schmitt (BV-13); inverted-input and `P_SYNC_IO` options; other sweep rates (the step is 2,000 clocks, 10 microseconds, and 16 reads); the 600, 124 and 75 ohm DACs as the source; a step finer than one code; VIO and temperature; absolute volts.

*Controls:* the finder legs (digital, as above): SNP U $A0 (160), Dn $60 (96) exactly, inside, SN U = Dn = $80 exactly, inside, every run (L153-L154, held L159-L160; a hysteresis of 64 codes resolved exactly); BRACKET PL: Pin Logic reads 0 at code 0 and 16 at code 255 in both halves, every run (L158); PS control: its own route reads 0 and 16 at the ends in both halves, every run (L165); band rule: bands 0 (limit 2); the wire check FOUND at the start and end of the arm (L137, L138) and at all 13 checks (L39 to L178, WIRE GATE PASSED L232); the composed words equal the hand-decoded ones (L38). The negative alternative, NO-HYSTERESIS, would give H of about 0, as Pin Logic, Pin > D and Pin > Adj do on the same sweep.
*Support:* single-run (the re-run), 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); the same raw rows were also printed, and withheld, by the first load of this program (its finder failed: VOID), identical to the sixteenth in all three runs, which is load-to-load identity of raw rows and not support for a verdict; re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-rerun.md`) and an independent second reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-rerun-second-read.md`), whose verdicts agree; the figures above recomputed from the printed raw values at filing by `campaigns/2026-12-from-chip-bench/analysis/rerun-bv15.py`; no external agreement.
*Verdicts:* execution completed (no RIG FAIL; every control and leg held) · observation HYSTERESIS: H = 75.00 codes against the 2-code boundary in every run (about 0.29 of VIO nominal) · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* `campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` arm TH row PS (design S:316-362; reduction S:2788-2845; verdict S:3126-3156; the finder fix S:65-106); log `headless_261215-163856`, L136-L175 (rows L139-L157, legs and control L158-L165, verdict L166, sub-readings L169-L172), wire L137-L138, suite gate L232.
*Result:* `VERDICT g1-thr PS: HYSTERESIS (H >= 2 codes in every run); run 1 U 163.00 Dn 88.00 H 75.00; run 2 U 163.00 Dn 88.00 H 75.00; run 3 U 163.00 Dn 88.00 H 75.00` (L166); raw `PS Pin Schmitt: | run 1 U 163.00 Dn 88.00 ends 0/16/16/0 band 0/0 cross 1/1 sum 4176 | ...` (L144).

### EF-259 · P2's Pin > D (`P_LEVEL_A`, D = $40, $80, $C0) and its pin-to-pin comparator Pin > Adj (`P_COMPARE_AB`, against P3's 990 ohm DAC at $40, $80, $C0), each reading P2's own pad (DIR low) while P0's 990 ohm DAC was swept 0 to 255 to 0 through one wire, tripped at the identical DAC code as its reference's own code, within one code (an offset in (−1, 0] code of P0's ladder), on the rising and the falling sweep alike, at all three levels in both modes, in 3 of 3 runs; the sweep does not resolve finer, and the result is not a pad-input threshold in volts or in per mille of VIO — `CONFIRMED`
*KB:* `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_level_a`, line 1180, "A > Level → IN, output OUT"; `p_compare_ab`, line 998, "A > B → IN, output OUT"); `architecture/pin-drive-configuration.yaml` (line 98, the logic / Schmitt / comparator mode family; line 125, the drive fields' `applies_to` for the logic, Schmitt, comparator and level-comparison families); `architecture/io_pin_timing.yaml` (lines 207-212, no threshold documented). No served line states where a level or pin-to-pin comparator trips relative to its reference, or which ladder `Pin > D` uses as its reference (search at filing 2026-12-15 over `deliverables/ai/P2`, terms `level comparator`, `8-bit-level`, `DAC-comparison`, `compar` near `Pin > D`: the hits are the mode-family lists and the SMPS page's "internal-DAC-comparison (level-comparison) mode", which names no ladder).
*Kind:* characterization
*Relation to the documents:* silent on a trip point or an offset: `DS:1106` lists Pin > Adj and `DS:1120` Pin > D (the 8-bit-level comparator, `DS:112`), `HM:745` says each pin circuit sees its partner (P2 and P3); none states where either trips against its reference or whether it has an offset (VO-J-173's search of 2026-12-06, terms threshold, comparator; ledger check: no EF reads a pad threshold). **Gap, not an assumption:** no source states which ladder `Pin > D` uses as its reference (`SD:4090` says "internal-DAC-comparison mode" and names none); that it is P2's own 8-bit DAC is the reading, not a stated fact. Not a conflict of documents. Lead: from-Chip hint g1 `pad_input_thresholds` asked the question; named as the lead, not as agreement.
*Applicability:* as EF-258 (Rev C, one P2 Edge/Eval board, bare wire P0 to P2, 200 MHz, VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4, `.bin` 48,103 bytes, SHA-256 `525c3dd432f1feefcd827fa40e0480695556aaf01243d148ce1497eb2b3b4b4a`, the container file; source commit `8986c5e37`, log `headless_261215-163856`). Every value is in DAC codes of P0's 990 ohm DAC against the level's own code; the comparison is of codes of three ladders on one supply group (P0's, and P2's level or P3's DAC), not of volts. N = 1.
*Coverage:*
- Rows PD x 3 and PC x 3 (S:3076-3079, S:3157-3168, S:2944-3014): the sweep and reduction as in EF-258; P2 `W_LVL | D << 8` (PD) or `W_CMP` with P3 a 990 ohm DAC at R, DIR high (PC), P2 DIR low.
- Raw, every run: PD $40 U = Dn = 64.00, sum 6,144; $80 128.00, 4,096; $C0 192.00, 2,048; PC the same row for row; ends 0/16/16/0, band 0/0, cross 1/1 on all six rows. U − level is raw 0 sixteenths at every level, both modes, every run (spread 0 against the 2-code class boundary).
- **What the zero is and is not.** Every step read 0 or 16 of 16, so U and Dn are whole codes: code D − 1 read low and code D read high on both halves of every run; the trip is in (D − 1, D] codes of P0's ladder, an offset in (−1, 0] code at each of the six cases. A printed `0.00` is exactly zero sixteenths (`ln_q`, S:1371-1386): quantisation at the one-code step, not a measured offset of a hundredth of a code. The reading at the equal code was high, so the sweep cannot say whether the comparator reads high at equality or the pad stood higher by a sub-code amount. The class "OFFSET-CONSTANT" means a spread within 2 codes; the data are tighter (spread 0), but only "within one step" is shown.
- **Only three mid-scale levels** (25, 50 and 75 % of the range); trips near the rails and between these are not read.
- **Shared ladder errors cancel.** Any non-linearity or gain error common to P0's, P2's and P3's ladders, or a common supply error, cancels in a code-to-code comparison; U = D shows the ladders agree with each other, not that any equals the ideal.
- **A comparator offset cannot be told from a ladder mismatch.** For PD the zero lumps P0's ladder against P2's level; for PC, P0's against P3's, plus the comparator's own offset; an offset and a mismatch of opposite sign could cancel at all three levels, and a zero at three levels does not separate them.
- **not tested:** levels other than $40, $80, $C0 and trips near the rails; a step finer than one code; separating the comparator offset from the ladder mismatch; the Adj > D and Adj Schmitt inputs (BV-13); other pins and groups; a second board; VIO and temperature; absolute volts.

*Controls:* the finder legs, the PL bracket, TF1, TF0, CF1, CF0 and the band rule as in EF-258 (L153-L154, L158-L164; held; TF1 and CF1 sum 8,192, TF0 and CF0 sum 0); no half outside the sweep; the wire check FOUND at the start and end of the arm and at all 13 checks (L137, L138, L232); words (L38). The negative alternative, OFFSET-VARIES (a spread above 2 codes), is excluded by a spread of 0; TRIP-OUTSIDE-SWEEP by `ends 0/16/16/0`. U moves with the level (64, 128, 192, against Pin Logic's 121), so the comparator output, not the pad's logic threshold, was read.
*Support:* single-run (the re-run), 3 repeats in fresh cogs (stability under one condition, §1.5.5; no added coverage); the raw rows are identical to those the first load withheld (VOID); re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-rerun.md`) and an independent second reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-rerun-second-read.md`), whose verdicts agree; the figures above recomputed from the printed raw values at filing by `campaigns/2026-12-from-chip-bench/analysis/rerun-bv15.py`; no external agreement.
*Verdicts:* PD OFFSET-CONSTANT (U − level 0 at $40, $80, $C0, every run) · PC OFFSET-CONSTANT (U − level 0 at R = $40, $80, $C0, every run); the two verdicts are separate and agree · execution completed (no RIG FAIL; every control and leg held) · observation the trip sits at the identical ladder code, within one code, in both modes, rising and falling alike (no hysteresis at this resolution) · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* arm TH rows PD and PC of the test program (design S:343-354; reduction S:2788-3014; verdicts S:3157-3168); log `headless_261215-163856`, L136-L175 (PD L145-L147, PC L148-L150, legs L158-L164, verdicts L167-L168, sub-readings L169-L171), wire L137-L138, suite gate L232.
*Result:* `VERDICT g1-thr PD: OFFSET-CONSTANT (U - level spread <= 2 codes in every run); level $0000_0040 U - level per run 0.00 0.00 0.00; level $0000_0080 U - level per run 0.00 0.00 0.00; level $0000_00C0 U - level per run 0.00 0.00 0.00` (L167); PC pin-to-pin (L168) the same; raw `PD Pin > $40: | run 1 U 64.00 Dn 64.00 ends 0/16/16/0 band 0/0 cross 1/1 sum 6144 | ...` (L145).

### EF-260 · BV-15 second load: every arm that has an entry repeated its class. The second load of the same wire and board, 33 minutes later with a different binary, gave the same verdicts as EF-252, EF-253, EF-254, EF-256 and EF-257 in every row (DO SAMPLES-PIN; DR AT-NOMINAL x 4; DF IN-DS-BAND x 4; AR LOADS x 5; ST RETURN-WITHIN-W x 4), with four of those entries' ranges wider when pooled and two full-scale shifts larger than the spread within a load — `CONFIRMED`
*KB:* as the extended entries, EF-252 .. EF-254, EF-256 and EF-257, which list the lines (none states these): `language/spin2/symbols/spin2-builtin-symbols-complete.yaml`; `application-notes/p2an003-dac-analog-signal-generation.yaml`; `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml`.
*Kind:* characterization (a second load of the same arms)
*Relation to the documents:* as the extended entries: EF-252 agrees with `DS:1116` ("ADC, Pin 1x"); EF-253 and EF-254 agree with `DS:1116` to `DS:1119` over `DS:2161` in nominal ohms and fractions of the span; EF-256 and EF-257 are silent. Nothing changes.
*Extends:* EF-252, EF-253, EF-254, EF-256 and EF-257, together. Each is a result of the first load (`headless_261215-160516`, `.bin` 45,615 bytes); this entry is the second load's reading of the same arms. They are extended, not superseded, and are not edited; where a range below is wider than the one an entry states, the wider range is this entry's pooled reading. EF-255 (arm SN) is not extended here.
*Applicability:* the second load only; the same board, the same one bare wire P0 to P2 and PropPlug as EF-252, loaded 16:38, 33 minutes after the first (16:05); whether the wire was reseated between the loads is not recorded. `.bin` 48,103 bytes, SHA-256 `525c3dd432f1feefcd827fa40e0480695556aaf01243d148ce1497eb2b3b4b4a` (as EF-258), a different binary from the first load's; source commit `8986c5e37`, log `headless_261215-163856`; `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4, Rev C, N = 1, 200 MHz, VIO not measured. The rows of these arms are unchanged between the two programs.
*Coverage:* nothing new: the same pins, gains, codes, loads and conditions as the extended entries; each arm 3 repeats in fresh cogs. Spreads below are "within load" (3 runs of this load) and "between loads" (this load against the first); the first load's figures are the extended entries'. All derived by `rerun-bv15-summary.py` from the printed rows.
- **DO (EF-252).** d0 393,086 to 393,276 (first load 393,635 to 393,700); d2 393,290 to 393,497 (first 393,938 to 394,224); |d0 − d2| 14 to 353 (first 267 to 524); pooled d0 393,086 to 393,700, d2 393,290 to 394,224, |d0 − d2| 14 to 524 (0.004 to 0.133 % of d2). **Widens EF-252's d0 range** (393,635 to 393,700). Both d0 and d2 sit lower than the first load by 359 to 614 ppm and 441 to 934 ppm, more than the spread within a load (d0 65 first load, 190 here); the shift is common to both ADCs. Control U0: P0 501,456 to 501,583, P2 502,065 to 502,263 (both inside 50,000 to 950,000); + leg |d0 − d2| 446, 375, 350 (first 87, 388, 199); − leg, FLH − FLL moves under 1,000 ppm; OFF reads −262,843 to −262,885 here (first −262,220 to −262,301), each equal to −G / (V − G) of its own load's bracket (−262,844 and −262,220).
- **DR (EF-253).** Ro down / up pulls, nominal ohm: 990R 975.64 to 977.08 / 972.33 to 974.30 (first 978.57 to 979.72 / 975.46 to 977.04), 600R 595.04 to 596.51 / 594.68 to 595.40 (first 597.34 to 598.78 / 595.13 to 595.33), 124R 124.68 to 124.80 / 124.12 to 124.69 (first 124.79 to 125.03 / 123.90 to 124.21), 75R 76.22 to 76.28 / 76.09 to 76.30 (first 75.69 to 76.48 / 76.17 to 76.40). Deviation from nominal: this load −1.79 % to +1.74 %, first −1.47 % to +1.97 %; **pooled −1.8 % to +2.0 %, widening EF-253's low end from −1.5 % to −1.8 %** (the 990R pulls). Each mode's down Ro against 990R's: 600R 0.609 to 0.611 (first 0.610 to 0.612), 124R 0.1276 to 0.1278, 75R 0.0780 to 0.0781 (first 0.0773 to 0.0781). Legs: the DAC route steps at least 301,020 / 303,719 ppm (first 300,943 / 303,505) against the 5,000 gate; the 15 kohm source reads Ro / Rl 9.64 to 9.66 (first 9.65 to 9.68), resolved by 893,301 to 893,415 ppm; largest |FL − MID| 212 ppm (first 188) against 500.
- **DF (EF-254).** Full scale at `$FF`, ppm of P2's span: 990R 999,061 to 999,155 (first 998,873 to 999,202), 124R 999,953 to 1,000,070 (first 999,906 to 1,000,000), 600R 609,499 to 609,732 (first 608,625 to 608,952), 75R 606,449 to 606,510 (first 606,249 to 606,311); all inside the datasheet-peak bands, every run. **Widens EF-254's ranges**: the 3.3 V modes' maximum to 1,000,070 (the 124R maximum; 70 ppm above the VIO reference's own reading, inside the program's 500-ppm resolution) and the 2.0 V modes to 606,249 to 609,732. **The 600R and 75R shifts exceed their within-load spreads**: 600R is 547 to 1,107 ppm above the first load (within-load spread 233 here, 327 first), 75R 138 to 261 ppm above (within-load 61 and 62). The within-load repeats therefore understate the load-to-load spread for these two modes.
- **AR (EF-256).** dA − dB, ppm, this load (first load): 1x 143,469 to 143,751 (143,415 to 143,679); 3.16x 324,138 to 324,193 (323,840 to 324,094); 10x 533,404 to 533,472 (533,132 to 533,297); 31.6x 673,950 to 674,104 (674,049 to 674,179); 100x 733,170 to 733,317 (733,228 to 733,850). Printed Rx, nominal ohm of P0's drive: 1x 502,792 to 503,719 (503,533 to 504,495); 3.16x 158,627 to 158,780 (158,970 to 159,129); 10x 51,141 to 51,189 (51,257 to 51,286); 31.6x 16,394 to 16,419 (16,413 to 16,447); 100x (15 kohm drive) 23,937 to 23,962 (23,738 to 23,747); every cell within 1 % of the first load's. The cross-drive disagreement at 10x and above reproduces: 150 kohm / 15 kohm ratio of run 1 of each load 0.840, 0.523, 0.240 here (0.840, 0.524, 0.242 first). Known 150 kohm load 148,492 to 148,644 (first 148,481 to 148,696); − leg dA − dB −47, −162, 0 (first 185, −23, 138), within 1,000; control dA at least 769,541, |dA − dA2| at most 208 (limit 1,000).
- **ST (EF-257).** Windows at 10x / 100x, this load (first): wd 124 to 126 / 152 to 156 (125 to 126 / 152 to 155), we 15 to 16 / 18 to 20 (15 to 16 / 18 to 20); **EF-257's wd ranges widen by one count at the edges** (10x 124 to 126, 100x 152 to 156). First off-rail sample S: 10x ODH 308 (309), 10x ODL 343 (345), 100x ODH 436 to 438 (438 to 440), 100x ODL 344 to 345 (344 to 345), printed only. Pre window on the right rail in every row (496 of 496 and 0 of 496), CAP0 edge 1,541, CAP13 1,554, CAPJ 1,542, CAPR 1,541 as in the first load; the borrowed control from arm SN held in this load too (see below).
- **not tested:** everything the extended entries list as not tested; the extended entries' cause questions; replication on another board, wire, VIO or temperature.

*Controls:* the program's own controls and legs for each arm held in this load (rows above); the wire check FOUND at all 13 checks (L39 to L178), WIRE GATE PASSED (L232); log integrity: 212 report lines claimed and counted, no `[CUT]`, `=== END ===` present; the composed words equal the hand-decoded ones (L38). ST's borrowed control (arm SN's controls and lent nulls, L78) held; arm SN's own result is not used or extended by this entry.
*Support:* repeated (2 loads, same board and wire, 33 minutes apart, different binary): it adds support, not coverage, and tests reproducibility across a reload, not other boards, wires, VIO or temperature; re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-rerun.md` §4) and an independent second reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-rerun-second-read.md` §2 to §7), whose verdicts agree on every arm; the ranges above recomputed from the printed raw values at filing by `campaigns/2026-12-from-chip-bench/analysis/rerun-bv15-summary.py` (reading `rerun-bv15.py`); no external agreement.
*Verdicts:* execution completed · observation every verdict of EF-252, EF-253, EF-254, EF-256 and EF-257 reproduced (class unchanged in all 18 verdict rows: DO 1, DR 4, DF 4, AR 5, ST 4); no row changed class; the load-to-load shifts above are larger than the within-load spreads for DO, 600R and 75R full scale and the 990R Ro low end · conformance as the extended entries
*Status:* accepted
*How proven:* the same arms DO, DR, DF, AR and ST of the test program at commit `8986c5e37`; log `headless_261215-163856`, DO L103-L113, DR and DF L80-L101, AR L115-L135, ST L177-L230, wire checks L39 and as listed, suite gate L232.
*Result:* `VERDICT g1-dac-own-adc DO: SAMPLES-PIN (...)`; `VERDICT g1-dac Ro 990R: AT-NOMINAL (...)` and the three other modes; `VERDICT g1-dac FS 990R: IN-DS-BAND (...)` and the three other modes; `VERDICT g1-adc-load AR 1x: LOADS (...)` to 100x; `VERDICT g1-overdrive ST 10x ODH: RETURN-WITHIN-W (...)` and the other three rows (DO verdict L112; DR L93-L96; DF L97-L100; AR L131-L135; ST L216-L217 and L228-L229).

## 2026-12 from-Chip bench — re-runs C and 4: replacements for entries whose pins this board does not break out (silicon, 2026-12-15 to 2026-12-16, VO-J-005, VO-J-086)

Source references in this section: `L<n>` is the line n of the log named in the entry (`campaigns/2026-12-from-chip-bench/bench/logs/headless_<stamp>.log`); the analysis files are under `campaigns/2026-12-from-chip-bench/analysis/` (`RERUN-C.md`, `RERUN-C-second-read.md`, `RERUN-4.md`, `RERUN-4-second-read.md`). Each entry here replaces a result of an earlier entry that was taken on pins P32 and above, which the bench board does not break out (the board breaks out P0 to P31 only); the replaced entry stays, with its status in `EF-INDEX.md` (`superseded` or `partly superseded`), and is not edited. Common to every entry here: Rev C P2 Edge, one board (N = 1), 200 MHz from the 20 MHz crystal, VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load, no wire on any pin used. Sources are the repository state at the run's HEAD (re-run C `61058d90`, re-run 4 `1bc2715d`). Re-run C binaries equal `bench/build/*.bin` except `pn` and `vo-j-005r`, which were rebuilt at `61058d90` and match the run summary's sizes; re-run 4 binaries are the files in `bench/build/`. The KB-line search of each entry (a served-line class search over `deliverables/ai/P2`) was not repeated at filing; the served lines are named where the register already names them (`P2KB-CORRECTION-FINDINGS.md`).

### EF-261 · With the universal init order on one plain pin P4, the old-versus-new counts were: pulse `%00100` 0 → 1 (PASS-REQUIRED), NCO `%00110` 200 / 200 (PASS-SAFE), async TX `%11110` 0 → 1 (PASS-REQUIRED), DAC-noise `%00001` 305 / 305 (PASS-SAFE), one run per rig — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00101-transition-output.yaml`; `language/pasm2/wrpin.yaml`; `language/spin2/methods/pinstart.yaml` (the set-wide reorder named by EF-011).
*Kind:* characterization · regression
*Relation to the documents:* not recorded in the replaced entry; no document statement is tested. Replaces the test60..test63 part of EF-011 only. **The `test4` (transition) clause of EF-011 stands** (arbiter ruling, 2026-12-16): it is a historic run with the P0→P2 and P1→P3 jumpers documented as fitted, so its pins' attachment is known; "stays void" in the readers' files means only that it was not re-run here.
*Supersedes:* EF-011, test60..test63 only (partly superseded in `EF-INDEX.md`).
*Applicability:* as the section note; `test60-pulse-universal-order` `.bin` 9,815 bytes SHA-256 `87f4c6d26422af20bdfaec5e5ee50b6bcdee343cbc3cab4c4d7a4afaad389c3a` (log `headless_261215-214424`); `test61-nco-universal-order` 9,812 bytes `a411714adc81b8c67760594c439b82330ff77f7a97b0fc52b0e06979f1671ebf` (`-214425`); `test62-asynctx-universal-order` 9,824 bytes `aa9a643af91223ed603296e3fb6b22dd1f2524ca0cdf7af1aa2a0a1a197f29f1` (`-214427`); `test63-dacnoise-universal-order` 9,828 bytes `690c57b771e66cba87ed407726be1ec3f98abf56c63c99b04475208d98f1b142` (`-214428`); the container files; pin P4, 2026-12-15 21:44.
*Coverage:* pulse, NCO, async TX and DAC-noise on P4, one run each; each rig counts its own pin's IN flag. **not tested:** the transition arm (`test4`, not in the manifest); other pins; other modes.
*Controls:* the two counts decide the verdict (`new > 0 and old = 0` PASS-REQUIRED; both > 0 PASS-SAFE); test61's 200 and test63's 305 equal the rig constants (a 2 kHz NCO over 100 ms; 20,000,000 / 65,536 = 305.2); all logs whole (N counted = N declared, `END` once, no `[CUT]`).
*Support:* single-run per rig; re-derived by a first and an independent second reader, verdicts agree.
*Verdicts:* execution completed · observation PASS-REQUIRED, PASS-SAFE, PASS-REQUIRED, PASS-SAFE as stated · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-C.md` §1; `RERUN-C-second-read.md` (test60 .. test63); logs as above.
*Result:* old 0, new 1 (test60); old 200, new 200 (test61); old 0, new 1 (test62); old 305, new 305 (test63).

### EF-262 · A running NCO pin counted 200 IN events in 100 ms; after `WRPIN #0` with no DIR cycle it counted 0 — `CONFIRMED`
*KB:* `language/pasm2/wrpin.yaml`; `language/spin2/methods/pinclear.yaml` (`pinclear.yaml:18`, `:31`, `smart_pins.yaml:37-38` are the lines register F-701 names).
*Kind:* conformance
*Relation to the documents:* agrees with Titus cross-audit RA-06 as the replaced entry states; no other document statement is tested.
*Supersedes:* EF-012 (void: its rig ran on P32).
*Applicability:* as the section note; `iosp-titus-verification-batch1` `.bin` 10,382 bytes SHA-256 `2f8634fbd300cf7008c90d2144581ebf81208e58b580b61ca65e105c0e4f57c8` (container file), log `headless_261215-214430`, arm RA-06, pin P4, one run, 2026-12-15 21:44.
*Coverage:* one NCO pin, one run. **not tested:** other modes, other pins.
*Controls:* the running count c1 > 0 is the positive control for c2 = 0; log whole (5 of 5 lines).
*Support:* single-run; re-derived by two readers, agree.
*Verdicts:* execution completed · observation c1 = 200, c2 = 0 · conformance agrees with the replaced entry
*Status:* accepted
*How proven:* `RERUN-C.md` §2; `RERUN-C-second-read.md` (batch1).
*Result:* running 200, after 0.

### EF-263 · NCO with Y = 0 gave 0 IN events in 100 ms; the same pin with Y > 0 gave 200 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`.
*Kind:* conformance
*Relation to the documents:* not recorded in the replaced entry; Titus cross-audit RA-12.
*Supersedes:* EF-013 (void: its rig ran on P32).
*Applicability:* as EF-262, arm RA-12, log `headless_261215-214430`.
*Coverage:* one NCO pin, Y = 0 and Y > 0, one run. **not tested:** other X, other modes.
*Controls:* the Y > 0 pin counted 200 (control).
*Support:* single-run; re-derived by two readers, agree.
*Verdicts:* execution completed · observation 0 against 200 · conformance as the replaced entry
*Status:* accepted
*How proven:* `RERUN-C.md` §2; `RERUN-C-second-read.md` (batch1).
*Result:* Y = 0 events 0, control (Y > 0) 200.

### EF-264 · DAC-noise `%00001` with X = 0: the IN-flag period was 65,542 clocks; the poll loop resolves 8 clocks and the earlier reading was 65,534, so the value is about 65,536, as claimed — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml` (IOSP ch18 §18.3; Titus RA-17).
*Kind:* conformance
*Relation to the documents:* agrees with the "about 65,536" statement of the replaced entry; the "reduces switching power" half stays with Chip. The rig measures the IN-flag period, not the ADC (EF-221).
*Supersedes:* EF-014 (void: its rig ran on P32).
*Applicability:* as EF-262, arm RA-17, log `headless_261215-214430`, band 65,000 .. 66,072.
*Coverage:* one run. The poll loop is `TESTP` (2) + not-taken `JMP` (2) + taken `DJNZ` (4) = 8 clocks a pass. The +8 against 65,534 is consistent with one poll pass; **that it is one poll pass is not proven** (second reader). **not tested:** other X.
*Controls:* the rig's own band; log whole.
*Support:* single-run; re-derived by two readers; the constant differs from the replaced entry by +8.
*Verdicts:* execution completed · observation 65,542 clocks · conformance agrees at the quantum of 8 clocks
*Status:* accepted
*How proven:* `RERUN-C.md` §2; `RERUN-C-second-read.md` (RA-17 note).
*Result:* period 65,542 clocks.

### EF-265 · A timer on P4 reading its neighbour P5 (NCO, X = 1, Y = 42,950) took two successive 1,000-rise measurements without reconfiguration: Z1 = 99,949,008 and Z2 = 99,999,239; the RDPIN acknowledge restarts the measurement — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-10010-time-x-a-events.yaml` (IOSP ch13).
*Kind:* conformance
*Relation to the documents:* not recorded in the replaced entry (Titus cross-audit RA-24).
*Supersedes:* EF-015 (void: its rig ran on P32/P33).
*Applicability:* as the section note; `test50-eventtiming-rdpin-restart` `.bin` 9,830 bytes SHA-256 `562c89aa06e3aa3305c925b9d6f444fdd58d11427b68c2fc7b68be84cfc684b4` (container file), log `headless_261215-214431`, timer P4, source P5, one run.
*Coverage:* two measurements in one run. **Narrower wording:** Z1 is 2 below the replaced entry's 99,949,010; Z2 is identical. The first reader classes that REPRODUCED, the second reader REPRODUCED-WITH-DIFFERENT-CONSTANT for Z1 (the start phase is set by Spin2 statement timing, not measured); the narrower reading is filed. 1,000 NCO cycles at Y = 42,950 are 99,999,238.6 clocks, Z2 99,999,239.
*Controls:* both measurements arrived (ok1 = ok2 = 1); log whole.
*Support:* single-run; re-derived by two readers.
*Verdicts:* execution completed · observation ok1 = ok2 = 1, Z1, Z2 as stated · conformance as the replaced entry
*Status:* accepted
*How proven:* `RERUN-C.md` §3; `RERUN-C-second-read.md` (test50).
*Result:* `ok1 = 1 Z1 = 99_949_008`, `ok2 = 1 Z2 = 99_999_239`.

### EF-266 · (a) Two NCOs on P4–P7, 90° apart by WXPIN: period T = 2,000 clocks, A-to-B offset 1,580 clocks in each of 4 repeats (0.79 T, spread 0). (b) `%11100` continuous TX on P4/P5: steady inter-word gaps 1,600 / 1,600 / 1,608 / 1,616 clocks (spread 16; the earlier reading was 1,584 .. 1,600), gapless — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`; `architecture/smart-pins/smart-pin-11100-sync-serial-transmit.yaml`.
*Kind:* regression · characterization
*Relation to the documents:* not recorded in the replaced entry. The F-554 scope note on EF-019 (b) is carried unchanged: (b) is the cadence only, never the word content.
*Supersedes:* EF-019 (void: its rigs ran on P40–P43 / P40–P41).
*Applicability:* as the section note; `test72-nco-phaselock` `.bin` 10,083 bytes SHA-256 `afa7b583837b4b29a2202db0422277fb0f45f921823df0389969592aac57dd84` (log `headless_261215-214434`); `test73-syncserial-gapless` 10,238 bytes `dbe1114a5210764e428c70ba9b01dc25f2563bdc06ef78d71e2972d4e9381fce` (log `headless_261215-214435`); container files; one run each.
*Coverage:* (a) 4 repeats, (b) 4 steady gaps plus a warm-up gap of 1,768. Every gap in (b) is exactly +16 against the replaced entry (not explained: the Spin2 poll loop's constant sizes changed with the pin literals; not measured). The offset 1,580 against the ideal 1,500 is unexplained too; a Spin2 call gap of about 80 clocks between the two `WYPIN` calls is a hypothesis, not tested. **not tested:** word content in (b).
*Controls:* (a) the rig's own check (T in 1,900 .. 2,100, spread ≤ 50, cluster in 700 .. 800 per mille) passed; (b) all gaps within 1,600 ± 200 and spread < 100 passed; the informational IN after the prime word read 0.
*Support:* single-run per rig; re-derived by two readers.
*Verdicts:* execution completed · observation as stated · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-C.md` §4; `RERUN-C-second-read.md` (test72, test73).
*Result:* T = 2,000, offsets 1,580 ×4; gaps 1,600 1,600 1,608 1,616.

### EF-267 · Streamer pin capture on the INA side, base P16, pin group `%010`: 4-, 8- and 16-pin captures of 1,024 samples at NCO 1:16 to 1:1 were EXACT in 4 of 4 repetitions at every rung (one sample per clock, no ceiling reached); 4-pin samples are packed low nibble first; filt0 at tap 0 with 2, 3, 5 and 8 flip-flops delays its lane 3, 4, 6 and 9 clocks (N + 1), rise equal to fall, and the engagement leg (5 flip-flops, tap 3) read 41 clocks — `CONFIRMED`
*KB:* `architecture/streamer/pin-capture.yaml` (`:172` scope, `:186-187`); `architecture/smart_pins.yaml` (`:235`).
*Kind:* characterization · boundary-map
*Relation to the documents:* silent on the ceiling and the skew (as EF-095). Restates EF-095 for INA, base P16, group `%010` (a new measurement, not a reproduction: rig review NIT 4). The served "lags by 37 clocks" is one phase's value of a 34 .. 41 set (this entry: 41; EF-225 maps the set).
*Supersedes:* EF-095 (void: its rig ran on P32–P47, group `%100`).
*Applicability:* as the section note; `test-vo-j-005r-streamer-capture-ceiling-and-skew` `.bin` 23,666 bytes SHA-256 `613d918dbcf8fbaa66ba48b15e8addd38344d92d035e67739bc5ff7b74d07aa9` (container file), log `headless_261216-000120`, pins P16–P31 only, one run, 2026-12-16 00:01 (run after the `pn` rig of the same session; filters at Table 30 as its restore left them). Support run: re-run C, the same program at `61058d90` rebuilt, `.bin` 22,982 bytes SHA-256 `f11c7d3f9aee83bc7f411d6092789a9b72e2d62fd980e586b2c5c0286f760382` (matches the run summary's size), log `headless_261215-214436`.
*Coverage:*
- Stimulus P16 TRANSITION, one transition per 64 clocks; MON_R P17 (A = rel −1), MON_F P18 (A = rel −2), NULL P19, P20–P31 held low. Ladder: 15 of 15 rungs EXACT 4 of 4 (intervals 4, 8, 16, 32, 64 samples; bytes 512 / 1,024 / 2,048; late 0; NULL silent); 8P and 16P rungs identical field for field to re-run C's.
- Gate O decided at the second capture (sampler delayed one 1:16 sample; first MON_R edge at sample 4 then 3): low nibble first; 60 odd-sample edges in the skew captures read at exact 64 spacing.
- Skew: control (both unfiltered) 0 / 0; filt0 tap 0 at 2 / 3 / 5 / 8 flip-flops 3 / 4 / 6 / 9 clocks, rising and falling, 3 of 3 repetitions, 0 direction mismatches; the rig prints class OTHER only because its pre-registered classes were N, N − 1 and 0.
- Re-run C gave the 8P and 16P rungs only (gate O undetermined there in 8 of 8 tries; 4-pin ladder and skew arm VOID). **not tested:** the 32-pin rate (stays open); other bases; other bit periods; the filter at other taps in this rig.
*Controls:* gate A, six static patterns exact in 4P, 8P and 16P (18 of 18), sample 0 = pattern, lane N = P(16 + N); gate C 1 / 40 (documented IN rule); gate D 1 / 10 / 10 / 0; PAD guard 0 of 99 captures changed; CERT passed; `=== GATES: all passed ===`; no RIG FAIL.
*Support:* single-run (one load; 4 repetitions per rung inside); corroborated for 8P and 16P by re-run C; the skew values are also read by the `pn` rig on P4–P7 in 25 runs; re-derived by two readers.
*Verdicts:* execution completed · observation EXACT at every rung, N + 1 skew, low nibble first · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §2, §2.2, §2.3; `RERUN-4-second-read.md` (vo-j-005r); `RERUN-C.md` §5; log L-lines of `headless_261216-000120`.
*Result:* all 15 rungs EXACT 4 of 4; skew 3 / 4 / 6 / 9; engagement 41 / 41.

### EF-268 · At every 4-pin capture base (P16, P20, P24, P28) and every 2-pin base (P16 to P30) the capture read the group or pair the base names (groups 0 .. 3, pairs 0 .. 7); with the first groups' levels swapped, base P20 decoded group 0 and base P18 pair 0 — `CONFIRMED`
*KB:* `architecture/streamer/pin-selection.yaml`; `architecture/streamer/pin-capture.yaml` (`:101`, `:176`).
*Kind:* conformance · boundary-map
*Relation to the documents:* as EF-105 (capture clause only); the limit "Bases P32..P47 only" becomes **bases P16..P31 only**. The plain-pin and smart-pin clauses of EF-105 stand; their re-run on P4–P6 (same numbers: plain 0, 1, 1, 0; smart 0, 200, 200, 0, 200, 0, 200, 200, 0) is corroboration and is not re-filed here.
*Supersedes:* EF-105, capture clause only (partly superseded in `EF-INDEX.md`).
*Applicability:* as the section note; `test-f361-f564-subpin-cogstop` `.bin` 13,415 bytes SHA-256 `b979440f74491ac3d918ac9c53420d01ee4ae507d19f3531425a08b947247a33` (container file), log `headless_261215-214438`, P16–P31 (INA side; pin codes `%010` and `%011`), one run. The arm names in the log ("P0 no worker", "P1 alive", "P2 stopped") are arm names, not pins.
*Coverage:* static levels at 1:16; 4-pin bases 16, 20, 24, 28 read groups 0 .. 3 under pattern S1 and its complement S2; 2-pin bases 16, 18, ..., 30 read pairs 0 .. 7; rails 0 / 255. **not tested:** the 1-pin and 8-pin families (EF-064, EF-065); bases above P31.
*Controls:* the swapped-level tail decodes a wrong base when there is one (base 20 → group 0; base 18 → pair 0); S1 xor S2 = $FF each; no gate failed.
*Support:* single-run; re-derived by two readers.
*Verdicts:* execution completed · observation 4P and 2P RULE HOLDS · conformance as EF-105's capture clause on the new bases
*Status:* accepted
*How proven:* `RERUN-C.md` §6; `RERUN-C-second-read.md` (f361-f564).
*Result:* `VERDICT 4P RULE HOLDS`; `VERDICT 2P RULE HOLDS`.

### EF-269 · A `SETQ #3` separated from `WRPIN`, `WXPIN`, `WYPIN` or `AKPIN` (immediate operand) by one, two or four executed `ADD`s, a cancelled `ADD` or a skipped `ADD` is not applied: the span covers one pin and Q still reads 3 afterwards, in 20 of 20 cases — `CONFIRMED`
*KB:* `language/pasm2/wrpin.yaml`; `language/pasm2/wxpin.yaml`; `language/pasm2/wypin.yaml`; `language/pasm2/akpin.yaml` (register F-664 names the 44 span pages).
*Kind:* characterization
*Relation to the documents:* as EF-138 (the four smart-pin arms); the served AKPIN text calls a SETQ separated from the instruction "not documented".
*Supersedes:* EF-138, the WRPIN / WXPIN / WYPIN / AKPIN arms only (originally on P32–P39); the `DIRx` .. `BITx` arms of EF-138 stand (their re-run on P8..P15 gave the same result).
*Applicability:* as the section note; `test-evidence-trust-pj-setq-spans` `.bin` 28,623 bytes SHA-256 `d427df12fd05a8f4a140b4cccc073c66176dabe407ba81688127031b7e6d11e8` (container file), log `headless_261215-214717`, pins P16–P23, nothing attached, one run, 359 CASE lines, 3 fresh-cog repeats × 32 trials per case.
*Coverage:* layouts NOSQ, FIELD, S0, S1, S2, S4, CANC, SKIP for each of the four instructions: S1, S2, S4, CANC and SKIP are NOT TAKEN (mask one pin, Q after 3). **Read the class, not the mask:** the program's header says masks are relative, the DIRx..DRVx family prints absolute bits (TAKEN `$0000_0F00`). **not tested:** the EF-202 / EF-203 register block (`NOT RUN` ×3 by design); non-immediate operands.
*Controls:* adjacent SETQ (S0) TAKEN with 4 pins; NOSQ NOT TAKEN; count in the instruction's own field (FIELD) TAKEN; probe Q = 2 in all 45 PROBE lines; EF-108 control (RDLONG) reproduced; 0 deviations from the pre-registered layout expectations.
*Support:* single-run; re-derived by two readers.
*Verdicts:* execution completed · observation 20 of 20 NOT TAKEN, Q after 3 · conformance as EF-138
*Status:* accepted
*How proven:* `RERUN-C.md` §8; `RERUN-C-second-read.md` (pj).
*Result:* S1 .. SKIP: one pin, Q after 3, identical for the four instructions.

### EF-270 · filt0 at timing taps 1 to 7 delays a captured lane by the cross-tap model lag with c = 4 on every edge: this includes N = 3 and 5 flip-flops at taps 5 to 7 at eleven phases (66 of 66 cells exact, e_T = 6 / 22 / 54), and the delay fills the band at taps 1 to 4 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`:235`); `architecture/streamer/pin-capture.yaml` (`:186-187`).
*Kind:* characterization · boundary-map
*Relation to the documents:* silent (no delay or phase figure); as EF-225.
*Supersedes:* EF-225 (void: its rig ran on P32–P35).
*Applicability:* as the section note; pins P4 SRC, P5 REF (A = rel −1), P6 FX (A = rel −2), P7 low, CERT P4–P15, 4-pin capture base P4 (INA side). `test-evidence-trust-pn-filter-lag-wrap-order`: re-run 4 `.bin` 32,118 bytes SHA-256 `5168d0331653eff14f78b122844334803714ffda5675d04e26059e44e66cddbd` (container file), log `headless_261215-235830` (1,810 runs, 0 hung); re-run C `.bin` 28,438 bytes SHA-256 `b0a089e5f65c9b6cc5a130857535e1c13793ce2fde5267b4500c95972987b969` (rebuilt at `61058d90`, size matches the run summary), log `headless_261215-214440` (1,586 runs, 0 hung).
*Coverage:*
- Model lag = (N − 1)·2^T + ((2^(T−1) − c − ψ) mod 2^T) + 2 with c = 4 (ψ = g mod 2^T, g the `GETCT` after the `DRVH`; g − target = 6): exactly equal at taps 1 to 7 (980 runs in re-run 4, 0 clocks off), e_T = 1, 0, 2, 14, 6, 22, 54 for T = 1 .. 7 (unchanged from EF-225 and EF-244).
- LADX, re-run 4 only: taps 5, 6, 7 × N = 3 and 5 × the eleven phases 0, 1, 2, 3, P/4, P/2, 3P/4, P−4 .. P−1: 66 of 66 cells equal the model at c = 4, e_T = 6, 22, 54 as for N = 2 and 8; rise lag = fall lag; the eleven phases do not fill the band. Judged at the ladder's c = 4 (held in 796 of 796 runs of taps 1 to 7), not at a c of its own.
- Band: the lag range is (N − 1)·2^T + 2 .. N·2^T + 1 exactly at taps 1 to 4 for all four lengths (every phase); at taps 5 to 7 N = 2 and 8 every phase also filled the band in both runs.
- **Control datum:** the CTLT3 control (construction T, tap 3, 5 flip-flops, phase not controlled) read 41, 35, 37 and 35 in EF-225, EF-244, re-run C and re-run 4. All four lie in 34 .. 41, so the value is not a constant.
- **not tested:** other lengths at taps 5 to 7; filt0 above tap 22 (see EF-274); the board's power-up state.
*Controls:* gates CFG, CERT, CW, CTLT (15 of 15), NIB (4 of 4), CTLP (10 of 10), SEL (2 of 2 each filter, lag 3), CTLT3, GPH, CFIX: all 1; CAR ok and CW ok in 1,810 of 1,810; the printed lag equals (FX − REF) × K recomputed from the edge words in all runs.
*Support:* repeated (2 loads, same board, different binary); re-derived by two readers.
*Verdicts:* execution completed · observation FITS THE MODEL EXACTLY at taps 1 to 7 · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §1.1, §1.4, §1.5; `RERUN-4-second-read.md` (pn); `RERUN-C.md` §7.
*Result:* LADX 66 of 66; LAD 568 of 568; c = 4.

### EF-271 · filt1, filt2 and filt3 at tap 0 delay N + 1 clocks at 2, 3, 5 and 8 flip-flops (24 of 24 runs); at tap 3 each equals filt0 cell for cell over four lengths and eight phases (96 of 96) and the model — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`:235`); `architecture/streamer/pin-capture.yaml`.
*Kind:* characterization · conformance
*Relation to the documents:* agrees (SD:3757-3765, SD:2784-2787: the selector and HUBSET words); silent on the delay (as EF-226).
*Supersedes:* EF-226 (void: its rig ran on P32–P35).
*Applicability:* as EF-270, re-run 4 (`.bin` 32,118 bytes SHA-256 `5168d0331653eff14f78b122844334803714ffda5675d04e26059e44e66cddbd`, log `headless_261215-235830`); the selector and the filt1..3 = filt0 cells at taps 1, 2, 4..7 were also read in re-run C (`.bin` 28,438 bytes SHA-256 `b0a089e5f65c9b6cc5a130857535e1c13793ce2fde5267b4500c95972987b969`, log `headless_261215-214440`).
*Coverage:* ID: filt1, filt2, filt3 × 2, 3, 5, 8 flip-flops, 2 runs each: every edge N + 1 (3, 4, 6, 9) in 24 of 24 runs (96 of 96 edges), as filt0. T3: 96 of 96 cells (32 per filter) equal the filt0 tap-3 cell of the same length and phase edge for edge and equal the model exactly; lag ranges 10 .. 17, 18 .. 25, 34 .. 41, 58 .. 65. **not tested:** other taps in the T3 construction.
*Controls:* SEL: `%FFF = %1rr` selects filter r (lag 3, 2 of 2 each); every HUBSET word equals `$4000_0000 | f << 7 | L << 5 | T` (CW 1,810 of 1,810).
*Support:* single-run (one load) for ID and T3; re-derived by two readers.
*Verdicts:* execution completed · observation IDENTICAL TO FILT0 at tap 0 and at tap 3 · conformance agrees at the tested scope
*Status:* accepted
*How proven:* `RERUN-4.md` §1.1, §1.5; `RERUN-4-second-read.md` (pn, ID, T3).
*Result:* ID 24 of 24; T3 96 of 96.

### EF-272 · The cross-tap model (c = 4) reproduced a second and third time on the INA side: 1,583 of 1,586 lag lists are identical between re-run C and re-run 4, and the 3 that differ are the phase-uncontrolled CTLT3 control — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`:235`).
*Kind:* regression
*Relation to the documents:* silent (as EF-244).
*Supersedes:* EF-244 (void: its rig ran on P32–P35).
*Applicability:* as EF-270 (both loads); pins P4–P7, INA side.
*Coverage:* c = 4 and δ = 6 unchanged on the INA side; the phase ψ identical in 1,586 of 1,586 runs; 568 LAD cells; rise = fall in 796 of 796 runs; CAR and CW in all. **not tested:** as EF-270.
*Controls:* as EF-270.
*Support:* repeated (2 loads); re-derived by two readers.
*Verdicts:* execution completed · observation 1,583 of 1,586 identical · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §1.2, §1.4; `RERUN-C.md` §7.
*Result:* the three differing lists are CTLT3: 35, 35, 35 on rise and fall in re-run 4 against 37 in re-run C.

### EF-273 · The same model fits filt0 at taps 8 to 22 to within one sample (750 of 750 cells, c = 4 the only residue that fits at each of the 15 taps), and the largest deviation at each tap equals EF-245's list number for number — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml`; `architecture/streamer/pin-capture.yaml`.
*Kind:* characterization · boundary-map
*Relation to the documents:* silent (as EF-244).
*Supersedes:* EF-245 (void: its rig ran on P32–P35).
*Applicability:* as EF-270 (both loads).
*Coverage:* taps 8, 9, 11, 12, 13, 15 to 18, 20, 21 (2 flip-flops, 10 cells each) and 10, 14, 19, 22 (2 / 3 / 5 / 8 flip-flops, 10 phases each, wrap pair included). Largest |lag − model| at taps 8 .. 22: 1, 2, 6, 8, 24, 56, 120, 248, 504, 1,016, 2,040, 4,088, 8,184, 16,376, 32,760 clocks. The wrap pair separates by about P at every tap (tap 8: lags 258 and 512; tap 22: 4,194,304 and 8,388,608). The within-one-sample criterion is loose at the top taps (worst ratio 0.9999 K at tap 22). **not tested:** a finer phase map at taps above 7.
*Controls:* as EF-270.
*Support:* repeated (2 loads); re-derived by two readers.
*Verdicts:* execution completed · observation FITS THE MODEL · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §1.2; `RERUN-C.md` §7.
*Result:* as Coverage.

### EF-274 · filt1, filt2 and filt3 equal filt0 at taps 1, 2, 4, 5, 6, 7 (228 of 228 cells, edge for edge) and at taps 10, 14, 19, 22 (480 of 480 cells equal to filt0's lag exactly, each within one sample of the model) — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml`; `architecture/streamer/pin-capture.yaml`.
*Kind:* characterization
*Relation to the documents:* silent on the delay; agrees on the selector (SD:3757-3765, SD:2784-2787).
*Supersedes:* EF-246 (void: its rig ran on P32–P35).
*Applicability:* as EF-270 (both loads).
*Coverage:* FT 76 cells per filter at lengths 2 and 8; LONG 160 cells per filter (4 lengths × 4 taps × 10 phases); the largest difference from filt0 is 0 samples. **not tested:** other taps.
*Controls:* as EF-270; SEL 4 of 4.
*Support:* repeated (2 loads); re-derived by two readers.
*Verdicts:* execution completed · observation EQUAL · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §1.2, §1.3; `RERUN-C.md` §7.
*Result:* FT 228 of 228; LONG 480 of 480.

### EF-275 · Rig frames: a `GETCT` directly after `DRVH` or `DRVL` returned the `WAITCT1` target + 6 (δ = 6) in 1,792 of 1,792 construction-P runs, the fall frame equals the rise frame, and the pin read through relative-A routing (P5 for P4) was sampled on the same sample as the pin's own IN on 4,120 of 4,120 edges — `CONFIRMED`
*KB:* `architecture/streamer/pin-capture.yaml`; `architecture/smart_pins.yaml`.
*Kind:* characterization (a rig frame; low weight)
*Relation to the documents:* silent.
*Supersedes:* EF-247, clause 2 only (the relative-A REF pin sampled on the same sample as the pin's own IN: its rig ran on P32–P35); clause 1 (the `GETCT` frame, δ = 6) stands, and its reproduction here is corroboration (partly superseded in `EF-INDEX.md`).
*Applicability:* as EF-270 (both loads).
*Coverage:* δ = 6 in 1,792 of 1,792 (re-run 4; 1,568 of 1,568 in re-run C), fall frame 6, XINIT frame −6; SRC (own IN) against REF on the same sample on 4,120 of 4,120 edges (3,272 of 3,272 in re-run C), direction differs on 0. **not tested:** other pins and taps.
*Controls:* as EF-270.
*Support:* repeated (2 loads); re-derived by two readers.
*Verdicts:* execution completed · observation δ = 6 · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §1.2; `RERUN-C.md` §7.
*Result:* δ = 6; SRC = REF on 4,120 of 4,120 edges.

## 2026-12 from-Chip bench — BV-15 second re-run (Group B, one bare wire P0 to P2; silicon, 2026-12-15, VO-J-169, VO-J-170 .. VO-J-174, VO-J-176)

Source references in this section: `S:n` is the line n of `campaigns/2026-12-from-chip-bench/tests/test-bv-15-pad-analog-jumpered.spin2` at commit `f47e9e69` (the run's version; the ARM TABLE line numbers in the program header are stale and are cited by function name); `L<n>` is the line n of `campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-180925.log`; `R1:` and `R2:` are the first and second loads (`headless_261215-160516`, `-163856`). Common to every entry here: Rev C P2 Edge (N = 1), one bare wire P0 to P2 and nothing else on P0 to P15, 200 MHz, VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless, `.bin` 55,603 bytes SHA-256 `8346204d2f43751de8a45e4b22350fe4821450021483568895776d77ba5c4905` (the container file; mtime equals the run's build), 2026-12-15 18:09, 15 of 15 wire checks FOUND (WIRE GATE PASSED, L284), log whole (264 report lines claimed and counted, no `[CUT]`). The KB-line search of each entry was not repeated at filing.

### EF-276 · Each pin's ADC reading the other pin's 124 ohm DAC has a null near mid-code, where the null is the DAC code at which the reading equals that pin's calibrated midspan (the mean of its GIO and VIO readings): P2 127.50 to 127.56 code at all five gains (spread 0.0625 code, one interpolation step) and P0 127.56 to 127.69 at 1x rising to 128.38 at 31.6x and 100x (spread 0.69 to 0.81 code), in 3 of 3 runs; the 1.4 to 2 code rise recorded by EF-255 came from crossing 32,768, which is 218 to 250 counts below the calibrated midspan — `CONFIRMED`
*KB:* `application-notes/p2an001-single-pin-instrumentation-adc.yaml` (`gotchas`, line 100); `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (`gain_mode_window`).
*Kind:* characterization
*Relation to the documents:* silent, as EF-255 (`DS:1111` to `DS:1115` give the five gains).
*Supersedes:* EF-255's definition of the null (half of the pin's all-ones reading, 32,768) and its finding that the null rises with gain by 1.44 to 1.50 code (P2) and 1.88 to 2.00 code (P0). EF-255's measured raw nulls are reproduced in this load (raw spread P2 1.43, P0 2.06 to 2.12) and are printed beside the calibrated ones.
*Applicability:* as the section note; source commit `f47e9e69`; log `headless_261215-180925`, L42-L99. Nulls are in codes of the other pin's 124 ohm ladder, interpolated to 1/16 code.
*Coverage:*
- Nulls over the 3 runs: P2 1x 127.5625, 3.16x 127.5000 to 127.5625, 10x, 31.6x, 100x 127.5000; P0 1x 127.5625 to 127.6875, 3.16x 128.1250, 10x 128.3125, 31.6x and 100x 128.3750; spread per run P2 0.0625 ×3, P0 0.7500, 0.8125, 0.6875; largest residual of n = c + a / g 0.009 to 0.036 code. P0 less P2 per gain 0.00 to 0.12 (1x), 0.56 to 0.62 (3.16x), 0.81, 0.87, 0.87.
- The calibrated midspan lies above 32,768 by +237 to +250 counts on P2 (the second reader recomputed all 48 midspan lines: +237 .. +251) and +218 to +238 on P0; they vary 6 to 11 counts across the five gain rows of a run.
- **Narrower wording (second reader):** NULL-FIXED relative to the calibrated midspan; P0 moves 0.7 to 0.8 code, monotonic (1x 127.62, 3.16x 128.12, 10x 128.31, 31.6x and 100x 128.37), and NULL-FIXED is the pre-registered class, not an absence of gain dependence. **Against the raw 32,768 reference both pins would read NULL-FITS-RECIPROCAL-GAIN**: the class depends on the reference.
- Cross-check, same log: DR's 124R row read by the same ADC puts the fraction 0.5 of the pin's span at code 127.59 to 127.61.
- **not tested:** that the calibrated midspan is the pivot of the gain-g transfer (the definition; P2's flat nulls support it, P0's leave 0.7 to 0.8 code); ladder differential non-linearity at codes 127 .. 129 (P0's 1x to 3.16x step crosses a code boundary of P2's ladder); the cause of P0's rise (its ADC at gain, its load on P2's ladder, an unequal pivot); the ADC input load as a shift; VIO and temperature; other pins and DAC modes.
*Controls:* L81 and L82-L93: every row's bracket Z0 < GIO < mid < VIO < Z1 at start and end; + leg slope at the null 160 to 180 at 1x against 13,924 to 14,656 at 100x; route legs (1x rise 10,460 to 10,656 of 65,536 against 3,277); shift leg (a known 1.5 kohm pull moved the null 10.43 to 10.68 code, nominal about 10); the - leg's scans are not printed (`held` taken from the program); wire checks at start and end of the arm (L44, L45); words equal the hand-decoded ones (L40); the 30 printed calibrated nulls agree with raw null + offset / slope within −0.051 to +0.079 code.
*Support:* single-run (one load of this definition), 3 repeats in fresh cogs; the raw nulls repeat EF-255's in a third load; re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-15-rerun2.md` §2) and an independent second reader (`BV-15-rerun2-second-read.md` §1), verdicts agree; the post-hoc recompute of the first two loads (`analysis/scripts/sn_cal.py`) agrees to 0.06 code per gain.
*Verdicts:* execution completed · observation P2 NULL-FIXED (0.0625 code); P0 NULL-FIXED by the pre-registered order (0.69 to 0.81 code against the 1-code bound; the reciprocal-fit condition also holds) · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* arm SN of the program (`sn_mid`, `sn_null`, `sn_fit`; fix S:116-133); log L42-L99 (nulls L47-L56, shift rows L57-L58, midspans L65-L80, control and legs L81-L93, verdicts L94-L95, sub-readings L96-L98, lend L99).
*Result:* `VERDICT g1-spread SN P2: NULL-FIXED (...); run 1 spread 0.06 residual 0.00; run 2 spread 0.06 ...; run 3 spread 0.06 ...` (L94); P0 `spread 0.75 / 0.81 / 0.68` (L95).

### EF-277 · On P1 and P3, the own-OUT A selector (`%0100`) read DIR AND OUT through an 11-step DIR / OUT sequence, in Pin Logic (float and fast drive), in Pin Schmitt and through the B selector: it read 1 only at (DIR, OUT) = (1, 1), within 10 µs of each change, and 0 at (0, 1); with P2 on float drive and P0 driving the pad opposite to OUT, P2's selector followed OUT, not the pad (the control, A = own pad, read the pad in 8 of 8 states), in 3 of 3 runs — `CONFIRMED`
*KB:* `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`P_OUTBIT_A` `:200-211`, `P_OUTBIT_B` `:920-931`); `language/pasm2/wrpin.yaml` (`:58-60`, `:68`); `architecture/smart_pins.yaml` (`:197`, `:277`, `:329`); `architecture/io_pin_timing.yaml` (`:118-119`, `:126`); `architecture/streamer/pin-capture.yaml` (`:82`); `application-notes/p2an004…yaml` (`:108`). The lines `:277`, `pin-capture:82` and `p2an004:108` come from VO-J-176's list and were not reopened (register F-746).
*Kind:* characterization
*Relation to the documents:* silent: the served pages state no DIR condition for the selector (VO-J-176's search; ledger check, no entry reads the selector). Scope: **on this board**, for the pins and modes read.
*Applicability:* as the section note; log `headless_261215-180925`, L253-L283; pins P1, P2, P3 (one VIO group); source `f47e9e69`.
*Coverage:*
- Sequence (DIR, OUT): 00 11 01 11 01 00 01 11 10 00 01; five rows (OBL1, OBL3, OBF1, OBS1, OBB1) read `01010001000` ×3 each (15 of 15 strings identical), equal to the LIVE (DIR AND OUT) mask; the REGISTER (loaded while DIR is high: 1 at steps 2, 4, 5, 6) and UNGATED (OUT alone: 1 at steps 2, 4, 6, 10) models are each excluded. The reading is taken once, 2,000 clocks (10 µs) after both writes. The program's − leg omits step 5; it read 0 in 15 of 15.
- Wired pad (c): OBCS (P2, A = OUT, float drive, P0 driving the pad with the fast drive) read `00000011` ×3 (OUT gated by DIR, pad ignored); control OBCP (A = own pad) read `01010101` ×3. State 5 (DIR 1, OUT 0, pad 1) read 0, state 6 (DIR 1, OUT 1, pad 0) read 1.
- The sequence and the pad may be read together: one entry (arbiter and readers allow it).
- **not tested:** OUT rising while DIR is already high in this arm (TH's D1H and D1F cover it on P1 only); P0; other VIO groups; the inverted selector (`%1100`); `OUTH`/`OUTL`/`DRVH`/`DRVL`; smart modes; a register that clears at DIR low and loads from OUT while DIR is high (not told from the AND by this timing); a pad read through P2's own driven pad.
*Controls:* every step written 0 or 1 (an unwritten step would fail the control); + leg (steps 1, 3, 7 = 1) and − leg (steps 0, 8, 9 = 0) held on every row; OBCP + leg 12 of 12 and − leg 12 of 12; no unstable flag.
*Support:* single-run, 3 repeats (identical to the character: one condition repeated); re-derived by a first reader (`BV-15-rerun2.md` §3.1, §3.2, §3.4) and an independent second reader (`BV-15-rerun2-second-read.md` §7.1, §7.2, §7.4), verdicts agree.
*Verdicts:* execution completed · observation LIVE-DIR-GATED ×5 rows; READS-OUT-NOT-PAD, GATED-BY-DIR · conformance not applicable (documents silent on the DIR condition)
*Status:* accepted
*How proven:* arm OB of the program (engine `p_ob`; masks `OM_LIVE`, `OM_REG`, `OM_UNG`, `OM_CAND`); log L253-L283 (sequence rows L257-L261, (c) rows L263-L264, verdicts L277-L282).
*Result:* `01010001000` ×3 on OBL1, OBL3, OBF1, OBS1, OBB1; OBCS `00000011` ×3; OBCP `01010101` ×3.

### EF-278 · On P1, with cog 0 and one engine cog each setting their own DIR and OUT, the own-OUT selector read 1 in states {3, 7, 11, 12, 13, 14, 15} of 16, in 3 of 3 runs; none of the four pre-registered models gives this, and it equals "each cog's DIR AND OUT, ORed over the cogs", a model formed after the reading (lower confidence) — `CONFIRMED`
*KB:* as EF-277 (register F-746): `language/spin2/symbols/spin2-builtin-symbols-complete.yaml`; `language/pasm2/wrpin.yaml`; `architecture/smart_pins.yaml`; `architecture/io_pin_timing.yaml`.
*Kind:* characterization
*Relation to the documents:* silent (as EF-277).
*Applicability:* as EF-277 (log L265-L267, L283); P1, float drive, Pin Logic, writes by `DIRA`/`OUTA` (cog 0) and `DIRC`/`OUTC` (engine); the engine's cog number is not logged.
*Coverage:* 16 states (cog 0 DIR × 8 + cog 0 OUT × 4 + engine DIR × 2 + engine OUT) read `0001000100011111` ×3. The four pre-registered models (own + own; own DIR + OR OUT; OR DIR + own OUT; OR + OR) each differ at 2 or 3 states. States 6 (cog 0 OUT, engine DIR) and 9 (cog 0 DIR, engine OUT) read 0. **The model is post hoc**: a fit to one 16-bit string, N = 1 pin, 2 cogs, no mechanism offered. **not tested:** other cogs, other pins, other write instructions, Pin Schmitt in this arrangement, a second board.
*Controls:* OBDC (P1 in Pin Logic, fast drive, cog 0 alone): `01` ×3, so cog 0's `DIRA`/`OUTA` writes reach the pin; + leg (state 3 reads 1) and − leg (state 0 reads 0) held 3 of 3; engine alone reads 1, nothing driven reads 0.
*Support:* single-run, 3 repeats identical; re-derived by two readers, who agree on the pattern and that the class is OTHER.
*Verdicts:* execution completed · observation OTHER (the printed class); the post-hoc description fits all 16 states · conformance not applicable
*Status:* accepted
*How proven:* arm OB (d); log L265-L267 (control L275, L276), verdict L283; `BV-15-rerun2.md` §3.3; `BV-15-rerun2-second-read.md` §7.3.
*Result:* `0001000100011111` ×3 (OBD); `01` ×3 (OBDC).

### EF-279 · BV-15 third load: every arm that has an entry repeated its class — DO, DR, DF, AR, PS, PD, PC and ST — with the TH rows identical to the sixteenth across three loads; ranges widen (DR to −1.79 … +2.27 %, DF 990R maximum 999,249 ppm and 600R maximum 609,764, AR at 1x, 3.16x and 31.6x); the R1 to R2 shifts in DO d0, 600R full scale and AR 100x persisted; ST 10x ran at lent code 128, not 127, a different condition — `CONFIRMED`
*KB:* as EF-252 .. EF-259, which list the lines (none states these): `language/spin2/symbols/spin2-builtin-symbols-complete.yaml`; `application-notes/p2an003-dac-analog-signal-generation.yaml`; `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml`; `architecture/io_pin_timing.yaml`.
*Kind:* characterization (a third load of the same arms)
*Relation to the documents:* as the extended entries.
*Extends:* EF-252, EF-253, EF-254, EF-256, EF-257, EF-258 and EF-259. They are extended, not superseded, and are not edited; where a range below is wider than one an entry states, the wider range is this entry's pooled reading. EF-260 already widened DR's low end to −1.8 %. EF-255 is superseded by EF-276, not extended here.
*Applicability:* the third load only, 2 hours after the first (16:05, 16:38, 18:09); the same board and wire; whether the wire was reseated is not recorded; three binaries (45,615, 48,103 and 55,603 bytes). Log `headless_261215-180925`.
*Coverage:* nothing new: the same pins, gains, codes, loads and conditions.
- DR (EF-253): down / up pulls, nominal ohm: 990R 976.05 to 977.15 / 972.88 to 974.22, 600R 596.73 to 597.31 / 594.68 to 595.29, 124R 124.82 to 125.05 / 124.02 to 124.19, 75R 76.21 to 76.70 / 75.94 to 76.08; pooled over three loads −1.79 % to +2.27 %: **the high end widens to +2.3 %**, from 75R's down pull in run 1 (76.70 ohm).
- DF (EF-254): 990R 999,108 to 999,249 (new maximum, +47 ppm above EF-260's), 600R 609,526 to 609,764, 124R 999,906 to 1,000,046, 75R 606,373 to 606,508; the 600R full-scale shift between R1 and R2 (about +0.1 %) persists.
- DO (EF-252): d0 393,106 / 393,368 / 393,096, d2 393,560 / 393,534 / 393,477, |d0 − d2| 454 / 166 / 381 against tolerances of about 40,350; pooled d0 393,086 to 393,700, d2 393,290 to 394,224; the load-to-load shift of the first load persists. The OFF step reads −262,710 / −262,885 / −262,842, equal to −G / (V − G) of the run's own bracket, a third time.
- AR (EF-256): dA − dB 1x 143,670 to 143,772; 3.16x 324,092 to 324,270; 10x 533,293 to 533,401; 31.6x 673,819 to 674,082; 100x (15 kohm drive) 733,302 to 733,518; printed Rx 502,707 to 503,382; 158,706 to 158,867; 51,181 to 51,218; 16,407 to 16,429; 23,932 to 23,940; the 10x-and-above cross-drive disagreement reproduces (ratios 0.840, 0.524, 0.240).
- TH (EF-258, EF-259): PS U 163.00, Dn 88.00, H 75.00; PD and PC U − level 0 at $40, $80, $C0; every one of 19 rows prints identical raw summaries to R2's in every run.
- ST (EF-257): 10x wd 131 to 132, we 16 to 17, S 321 / 329 (the lent code is 128, so the pre-window density at the lent code is 0.5134 against 0.4906 at 127, a step of 0.023 per code against 0.024 predicted); 100x wd 152 to 156, we 18 to 20, inside EF-257's ranges.
- **not tested:** as the extended entries; replication on another board, wire, VIO or temperature.
*Controls:* the program's own controls and legs for each arm held; the shift of the 10x ST condition is shown by the density step above.
*Support:* repeated (3 loads, same board and wire, over about 2 hours, three binaries): adds support, not coverage; re-derived by a first reader (`BV-15-rerun2.md` §4 to §6, §8) and a second reader (`BV-15-rerun2-second-read.md` §2 to §6), verdicts agree on every arm.
*Verdicts:* execution completed · observation every verdict of the extended entries reproduced; no row changed class · conformance as the extended entries
*Status:* accepted
*How proven:* arms DO, DR, DF, AR, TH, ST of the program; log DO, DR/DF, AR, TH and ST rows L103-L250 (verdicts: DR/DF L114-L121, DO L133, AR L152-L156, TH L187-L195, ST L237-L250).
*Result:* the printed VERDICT lines of the extended entries, class unchanged in every row.

## 2026-12 from-Chip bench — Group A and re-runs 2 and 3: cog, hub and multi-cog programs, no pins (silicon, 2026-12-15, VO-J-089 .. VO-J-128)

Source references in this section: `L<n>` is the line n of the log named in the entry (`campaigns/2026-12-from-chip-bench/bench/logs/headless_<stamp>.log`); `S:n` is the line n of the program under `campaigns/2026-12-from-chip-bench/tests/`; `SD:` is the Silicon Doc text under `engineering/ingestion/sources/`; the analysis files are under `campaigns/2026-12-from-chip-bench/analysis/` (`BV-NN.md` the first reader, `BV-NN-second-read.md` the second; `-rerun2`, `-rerun3` for the re-runs). Common to every entry here: Rev C P2 Edge (N = 1), bare board (no wire; the manifests list none), no pin instruction in the programs, 200 MHz from the 20 MHz crystal, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load. The Group A load (2026-12-15 16:02 to 16:04), re-run 2 (18:09) and re-run 3 (21:37) each use the binary named in the entry; a `.bin` marked "rebuilt" is not the file now in `bench/build/` (that file belongs to a later load): it was rebuilt from the source at the commit the run used (Group A `9b8c24a1`, re-run 2 `f47e9e69`) and its size equals the run summary's. Every log is whole (report lines counted = claimed, `END` once, no `[CUT]`). The KB-line search of each entry (a served-line class search over `deliverables/ai/P2`) was not repeated at filing; the register names the served lines where it has them.

### EF-280 · `GETBRK D WC` puts the CT-passed-CT1 flag in D[01], CT-passed-CT2 in D[02] and CT-passed-CT3 in D[03] (the event-number order), in 10 of 10 fresh-cog runs — `CONFIRMED`
*KB:* `language/pasm2/getbrk.yaml` (`:46-47` serves D[03] = CT1 and D[01] = CT3; register F-736).
*Kind:* characterization · conformance
*Relation to the documents:* documents-conflict, and the silicon follows one side: the Silicon Doc's event numbers (SD:2040-2042, bit n = event n) against its GETBRK table (SD:2581 "D[03] = CT-passed-CT1", SD:2583 "D[01] = CT-passed-CT3"). The measurement agrees with the event numbers and contradicts the table, for these two flags.
*Applicability:* as the section note; `test-bv-01-getbrk-ct` `.bin` 13,335 bytes SHA-256 `527ba43715c80267ffc420df7f84af7c6d4ae69ad5282d16bb40cf754a63a8ed` (the container file, Group A; the same size as the pilot's 2026-12-02 build), log `headless_261215-160218`, 2026-12-15 16:02. The pilot log `headless_261202-002902` has identical report text (82 lines); its board is not identified as the same.
*Coverage:* each flag armed alone (CT1, CT2, CT3) and all three, plus a base phase, 10 runs × 5 phases, 1,000 clocks ahead, read 3,000 clocks later: after-D `$2` (CT1), `$8` (CT3), `$4` (CT2), `$E` (all), `$0` (base), no other bit set in 100 prints. **not tested:** the WZ and WCZ forms; the 13 other trap flags; other target distances; a cog that has already run; other boards.
*Controls:* K1 POLL (each phase's POLLCT bits equal the armed set, 50 of 50); K2 PRE (pre D = 0, 50 of 50); K3 BASE %000; K4 CT2 %010 (D[02] under both readings); K5 ALL %111; `failed controls: 0` (L88). Residual: the GETBRK pass is not itself polled (the POLL pass is a separate cog start with the same code).
*Support:* repeated (10 runs, one condition; stability, no added coverage); re-derived by a first reader (`BV-01.md` §2, §3, §8) and an independent second reader (`BV-01-second-read.md` §1), who agree.
*Verdicts:* execution completed · observation READING-EVENT-NUMBERS (EVENT 10 of 10, LAYOUT 0) · conformance agrees with SD:2040-2042, contradicts SD:2581-2583 for CT1 and CT3
*Status:* accepted
*How proven:* the program's arm A (S:553-558, S:600-605); log L36-L102 (records L36-L85, controls L87-L88, classes L90-L101, verdict L102).
*Result:* `VERDICT … READING-EVENT-NUMBERS` (L102).

### EF-281 · In cog execution, `LOC PA,#label` applies its relative 20-bit field as longs (PC + 1 + field); 6 of 6 cases (3 fresh-cog runs × 2 cases), and a byte-unit patched copy landed at the longs address — `CONFIRMED`
*KB:* `language/pasm2/loc.yaml` (`:14-15`, "A counts longs in cog"); `language/pasm2/concepts/branch_addressing.yaml` (`:82-86`); register F-738.
*Kind:* conformance
*Relation to the documents:* agrees with the served unit and with CP-031; silent in the Silicon Doc (no unit for LOC). No PNut-TS punch-list item arises.
*Applicability:* as the section note; `test-bv-02-cog-core`: Group A `.bin` 29,323 bytes SHA-256 `091c49ebe902ba5ac7a997dcc7064bc94235a5eeeb847ed20a57ee749543b6ae` (rebuilt at `9b8c24a1`), log `headless_261215-160219`; re-run 2 `.bin` 30,951 bytes SHA-256 `41ff5e58ec2408a3699e82de93a6bd55cc0b2e1ae309e75b3887cea022c5afc2` (container file), log `headless_261215-180959`.
*Coverage:* −3, +5 and +1 cases; patched copies at cog 40 and 52 whose byte-unit field is −160 land at `$F_FF89` and `$F_FF95` as the longs reading predicts (a bytes reading would land on the labels `$1`, `$D`); the raw values are identical in both loads. **not tested:** PB, PTRA, PTRB destinations; hub execution (where the unit is bytes); LOC to a register; the copy addresses 40 and 52 are the reader's count from the source (the printed PAs confirm them).
*Controls:* field = label − (LOC + 1) in all three cases; + absolute LOC on the label; − absolute to label + 1 reads `$E`, not `$D`; the patched copies ran and wrote PA.
*Support:* repeated (3 runs × 2 loads, identical); re-derived by two readers (`BV-02.md` §3, §13.1; `BV-02-rerun2.md` §4), who agree.
*Verdicts:* execution completed · observation LONGS-UNIT · conformance agrees with the served unit
*Status:* accepted
*How proven:* arm A of the program; log `headless_261215-160219` L43-L62 (verdict L62); `headless_261215-180959` L43-L62.
*Result:* `VERDICT … LONGS-UNIT` (L62).

### EF-282 · `ALTR` before `LOC`, `CALLD` or `CALLPA` redirects the instruction's result to the ALTR register, and the instruction's own register is untouched (3 runs × 2 loads) — `CONFIRMED`
*KB:* `language/pasm2/altr.yaml`; `language/pasm2/loc.yaml`; `language/pasm2/calld.yaml`; `language/pasm2/callpa.yaml`.
*Kind:* characterization
*Relation to the documents:* silent. Only the result register was read.
*Applicability:* as EF-281 (Group A `.bin` 29,323 bytes SHA-256 `091c49ebe902ba5ac7a997dcc7064bc94235a5eeeb847ed20a57ee749543b6ae`, log `headless_261215-160219`; re-run 2 `.bin` 30,951 bytes SHA-256 `41ff5e58ec2408a3699e82de93a6bd55cc0b2e1ae309e75b3887cea022c5afc2`, log `headless_261215-180959`).
*Coverage:* LOC (ALTR register `$47`), CALLD (`$15`), CALLPA (`$5A`); each instruction's own register keeps the sentinel `$5A5A_0002`. **not tested:** CALLD's and CALLPA's flag, stack and jump effects (the branch is to the next instruction, so a CALLD that did not branch would look the same); one ALTR form; ALTD/ALTS/ALTI.
*Controls:* + ALTR before `MOV` redirects its result; − the three instructions with no ALTR write their own register only; engine addresses (`bl_mark` 71, `bl_cd1` 21) are the reader's count, confirmed by the printed values.
*Support:* repeated (3 runs × 2 loads, identical); re-derived by two readers.
*Verdicts:* execution completed · observation REDIRECTED ×3 · conformance not applicable
*Status:* accepted
*How proven:* arm B; log `headless_261215-160219` L63-L79 (verdicts L76-L78); `headless_261215-180959` L63-L79; `BV-02.md` §4, §13.2; `BV-02-rerun2.md` §5.
*Result:* `VERDICT … REDIRECTED` for LOC, CALLD, CALLPA.

### EF-283 · An `ALTR` before a `SKIPF`-skipped instruction in cog applies to the next executed instruction (CARRIES-ON), while the `SKIP` form uses it up (3 runs × 2 loads, pattern `%010`) — `CONFIRMED`
*KB:* `language/pasm2/skipf.yaml`; `language/pasm2/altr.yaml`.
*Kind:* characterization
*Relation to the documents:* silent; related to EF-110 (the control: the SKIP form reads USED-UP).
*Applicability:* as EF-282.
*Coverage:* one SKIPF pattern (`%010`) and one ALTR form; the ALTR register `$22` holds the next executed instruction's value, neither the skipped nor the executed instruction's own register changed. **not tested:** other patterns; ALTD/ALTS/ALTI. The contrast SKIPF CARRIES-ON against SKIP USED-UP is recorded with no mechanism.
*Controls:* the SKIP form reads USED-UP (EF-110); + and − legs of EF-282's arm.
*Support:* repeated (3 runs × 2 loads); re-derived by two readers.
*Verdicts:* execution completed · observation CARRIES-ON · conformance not applicable
*Status:* accepted
*How proven:* arm B; log `headless_261215-160219` L63-L79 (verdict L79); `BV-02.md` §4, §13.2.
*Result:* `VERDICT … CARRIES-ON` (L79).

### EF-284 · `WAITCT2 WCZ` with a `SETQ` timeout writes Z = C (1 on timeout, 0 on event); with no `SETQ`, an event gave Z = 0; the timeout ends 1 clock earlier than the event (target + 3 against target + 4) — `CONFIRMED`
*KB:* `language/pasm2/waitct2.yaml` (the WAITCTn family).
*Kind:* characterization
*Relation to the documents:* silent. "Z = timeout flag" and "Z = C" are not separated (Z equals C in every SETQ case).
*Applicability:* as EF-281 (BV-02 loads and hashes).
*Coverage:* five SETQ cases (two timeouts at Z preset 0 and 1, three events) and one no-SETQ event, "C Z end-target" `1 1 3` (timeouts) and `0 0 4` (events), identical in every case and run. **not tested:** WAITCT1, WAITCT3 and the rest of the wait family. The 1-clock difference is as seen at the GETCT after the wait.
*Controls:* seven legs held: C = 1 on both timeouts; a target one clock later ends one clock later; no-SETQ C reads 1 after its preset and 0 after the wait; C = 0 on every event; Z capture reads 1 after Z preset 1 and 0 after `MODZ _clr`.
*Support:* repeated (3 runs × 2 loads, identical); re-derived by two readers.
*Verdicts:* execution completed · observation Z-FOLLOWS-C; NO-SETQ-Z0; TIMEOUT-EARLIER by 1 · conformance not applicable
*Status:* accepted
*How proven:* arm C; log `headless_261215-160219` L80-L107 (verdicts L105-L107); `BV-02.md` §5, §13.3.
*Result:* `VERDICT … Z-FOLLOWS-C`; `NO-SETQ-Z0`; `TIMEOUT-EARLIER` by 1.

### EF-285 · With INT1 on CT1 and a `SETQ`-bounded `WAITINT`, the instruction after `WAITINT` runs once before the ISR is entered (IRET1 is the second instruction after `WAITINT`) in 3 runs × 2 loads — `CONFIRMED`
*KB:* `language/pasm2/waitint.yaml`.
*Kind:* characterization
*Relation to the documents:* silent.
*Applicability:* as EF-281.
*Coverage:* one WAITINT placement, one CT1 delay (2,000 clocks), INT1 only; ISR entries 1, marker 1 at entry, IRET1 `$D`, WAITINT at `$B`, marker at `$C`, C 0. **Narrower wording (second reader):** the "+22 waited" figure is read after the ISR returned (the GETCT at `$D` ran after the ISR), so it includes the ISR's own length (estimated of the order of 20 clocks, not measured); the waited check's slack is about the ISR's length, wider than the header states. The marker-before-entry reading does not depend on that check.
*Controls:* + leg (marker 1, IRET1 `$8000_0012`) and − leg (marker 0, IRET1 `$4000_0014`) held.
*Support:* repeated (3 runs × 2 loads); re-derived by two readers.
*Verdicts:* execution completed · observation AFTER-RUNS-FIRST · conformance not applicable
*Status:* accepted
*How proven:* arm D; log `headless_261215-160219` L108-L124 (verdict L124); `BV-02.md` §6, §13.4; `BV-02-second-read.md` §11.2.
*Result:* `VERDICT … AFTER-RUNS-FIRST` (L124).

### EF-286 · In two XBYTE placements (`TRGINT1` directly before `RET`; `TRGINT1`, `NOP`, `RET`) no INT1 branch fell between `RET` and its XBYTE fetch: the entries were at the next routine's first instruction and at the `RET`, never IRET1 = `$1FF` (3 runs × 2 loads) — `CONFIRMED`
*KB:* `architecture/xbyte_engine.yaml`.
*Kind:* characterization (an observation in these placements, not a safety property)
*Relation to the documents:* silent.
*Applicability:* as EF-281.
*Coverage:* ISR entries 3, abort 0; IRET1 + leg `$15`, P1 `$E` (the next routine's first instruction), P2 `$12` (its `RET`); the placements run after six bytecodes with the FIFO already reading. **not tested:** a branch window at XBYTE's start or at other RET-relative offsets; other XBYTE table sizes. "Never" means not observed in these configurations (§1.5.5).
*Controls:* + the TRGINT1-then-NOPs routine's IRET1 = its second NOP (`$15`, EF-153); − the plain routine raised no ISR; control: three entries, no other.
*Support:* repeated (3 runs × 2 loads); re-derived by two readers.
*Verdicts:* execution completed · observation NEVER-AT-1FF · conformance not applicable
*Status:* accepted
*How proven:* arm E; log `headless_261215-160219` L125-L139 (verdict L138); `BV-02.md` §7, §13.5.
*Result:* `VERDICT … NEVER-AT-1FF` (L138).

### EF-287 · At the first instruction of a `-d` image after a serial RAM load, cog 0 reads CT2, CT3 and SE1 set and CT1 and SE2..4 clear (a never-used cog: CT1 to CT3 set, SE clear); a `WAITCT1` with no `ADDCT1` ended on the EVENT after 872,819 clocks (load 1) or 806,112 clocks (load 2) — `CONFIRMED`
*KB:* `architecture/event_system.yaml`; `architecture/cog_state.yaml`.
*Kind:* characterization
*Relation to the documents:* consistent. The Silicon Doc clears a CT flag only on its `ADDCTn` or its poll, wait or jump, and not on cog start (`silicon-doc-text.txt:2126-2215`), so cog 0's flags read what the code before `main` left; related to EF-146. This load path only; the other load paths were struck as a property of the software that runs before `main`, not of the chip (VO-J-175, 2026-12-16).
*Applicability:* as EF-281 (BV-02 Group A, log `headless_261215-160219` L35-L42; re-run 2, log `headless_261215-180959` L35-L42).
*Coverage:* one reading of cog 0 per load (`%0001110`, bit 0 = CT1), two loads; the two POLLCT1 after the wait read 1, 1 (not cleared; unexplained, §5). The count differs by 66,707 clocks (7.6 %) between loads (not gated, not explained). The reading cannot say whether the boot ROM, the Spin2 start-up or the debugger left the residue; a flag set by the program's own first instructions cannot be told from a residue. **not tested:** other load paths; a repeat on cog 0 within one load.
*Controls:* + CT1..3 set in the never-used cog (EF-146's control); + SE1..4 set by `RDLUT $1FD`; − all seven 0 after `ADDCT1..3` far and `SETSE1..4`; − SE1..4 0 on a second poll.
*Support:* repeated (2 loads, one reading each); re-derived by two readers.
*Verdicts:* execution completed · observation DIFFERS (`%0001110` against `%0000111`); EVENT after 872,819 / 806,112 clocks · conformance not applicable
*Status:* accepted
*How proven:* arm F; `BV-02.md` §2, §13.6; `BV-02-rerun2.md` §3.
*Result:* `VERDICT … DIFFERS` (L42 of each log).

### EF-288 · A cog's `SETSE1` setting survives that cog stopping itself and cog 0 restarting it with an explicit `COGINIT`: the restarted program, with no `SETSE1`, sees SE1 fire on `RDLUT $1FD` after `$01` and on `WRLUT $1FE` after `$06`, never on `$1FC`, and the flag is clear on entry (3 of 3 runs, one cog) — `CONFIRMED`
*KB:* `architecture/event_system.yaml`; `architecture/cog_state.yaml` (related EF-149, EF-216).
*Kind:* characterization
*Relation to the documents:* silent. Restart here is the cog stopping itself and cog 0 starting that same cog with an explicit COGINIT of its id (cog 1); it does not speak for COGINIT new, a stop by another cog, a chip reset, or other cogs. Group A's arm G was VOID (the + leg failed in all 3 runs); this entry is re-run 2 only.
*Applicability:* as the section note; `test-bv-02-cog-core` re-run 2 `.bin` 30,951 bytes SHA-256 `41ff5e58ec2408a3699e82de93a6bd55cc0b2e1ae309e75b3887cea022c5afc2` (container file), log `headless_261215-180959`, L140-L172, source `f47e9e69`.
*Coverage:* two settings (`SETSE1 $01` read `$1FD`; `$06` write `$1FE`); esb (restarted, cog 1) pattern (RDLUT `$1FD`, RDLUT `$1FC`, WRLUT `$1FE`) = `%100` and `%001`: SURVIVES (not RESET-TO-ZERO `%010`/`%010`, not CLEARED-OFF). Only SETSE1; SETSE2..4 not run. A flag later than 42 clocks would read SILENT. The default is not printed separately; "not the default" rests on the `$1FC` rows.
*Controls:* all six cycles held: + esa's read (cycle `$01`) and write (cycle `$06`) FIRE; − the other event SILENT; esb's first POLLSE1 reads 0 in all six cycles (no leftover flag); esb's own SETSE1 appears only in the last positive leg; the first run's failing leg is now measured, not assumed.
*Support:* repeated (3 runs identical); re-derived by two readers (`BV-02-rerun2.md` §2, §12.1; `BV-02-rerun2-second-read.md`, SURVIVES, VOID no).
*Verdicts:* execution completed · observation SURVIVES · conformance not applicable
*Status:* accepted
*How proven:* arm G (S:1351-1375, S:1464-1535, S:2391-2550); log L140-L172 (verdict L172).
*Result:* `VERDICT … SURVIVES` (L172).

### EF-289 · `POLLSE1` first sees the SE1 flag of a `RDLUT` on the next instruction and of a `WRLUT` one instruction later (lag +1 against +2), in both the first and the restarted program (3 runs) — `CONFIRMED`
*KB:* `architecture/event_system.yaml`; `language/pasm2/pollse1.yaml`.
*Kind:* characterization
*Relation to the documents:* silent. Corroborated by BV-04a arm L4 LATE-EVENT (`BV-04a-rerun3.md` §12.6), folded in as support.
*Applicability:* as EF-288.
*Coverage:* lag read from the printed masks for all 36 printed actions; read +1 (V `%1111`, R `%0000`), write +2 (V `%1110`, R `%0001`). The lag is measured, gated by no leg. **not tested:** SETSE2..4; other event sources.
*Controls:* as EF-288.
*Support:* repeated (3 runs); corroborated by a second arm; re-derived by two readers.
*Verdicts:* execution completed · observation read +1, write +2 · conformance not applicable
*Status:* accepted
*How proven:* arm G sub-reading, log L171; `BV-02-rerun2.md` §2, §12.2.
*Result:* `LUT read +1, LUT write +2` (L171).

### EF-290 · `RDLONG … ptra++` and `ptrb--` wrap within bits 19..0 and leave bits 31..20 unchanged (`$123F_FFFC` → `$1230_0000`; `$ABC0_0000` → `$ABCF_FFFC`), 3 runs × 2 loads — `CONFIRMED`
*KB:* `language/pasm2/rdlong.yaml`.
*Kind:* characterization
*Relation to the documents:* silent.
*Applicability:* as EF-281.
*Coverage:* RDLONG with `++` and `--` only (scale 4); the reads land at hub `$FFFFC` and `$00000`; a carry would give `$1240_0000`, a borrow `$ABBF_FFFC`. **not tested:** byte and word forms; `ptra++[n]` indexes; other upper bits.
*Controls:* + `ptra++` inside a block steps by 4; − no update leaves the pointer unchanged.
*Support:* repeated (3 runs × 2 loads); re-derived by two readers.
*Verdicts:* execution completed · observation WRAP-20 · conformance not applicable
*Status:* accepted
*How proven:* arm I; log `headless_261215-160219` L160-L171 (verdicts L170, L171); `BV-02.md` §9, §13.7.
*Result:* `VERDICT … WRAP-20` ×2.

### EF-291 · After `SETQ2 #1`, `RDBYTE` and `RDWORD` left D, D+1, LUT[D] and LUT[D+1] at their sentinels (without `SETQ2`, `RDBYTE` writes D); where the data went is not measured (3 runs × 2 loads) — `CONFIRMED`
*KB:* `language/pasm2/setq2.yaml`; `language/pasm2/rdbyte.yaml`; `language/pasm2/rdword.yaml`.
*Kind:* characterization
*Relation to the documents:* silent.
*Applicability:* as EF-281.
*Coverage:* D `$5A5A_D00D`, D+1 `$5A5A_D11D`, LUT sentinels `$3C3C_C3C3` unchanged for both; plain `RDBYTE` D `$F0`. **not tested:** where the byte went (no other LUT entry or cog register was read).
*Controls:* + `SETQ2 #1` + `RDLONG` writes the LUT (`$C3B2_A1F0`, `$1122_3344`); − plain `RDBYTE` writes D; three legs held.
*Support:* repeated (3 runs × 2 loads); re-derived by two readers.
*Verdicts:* execution completed · observation NO-WRITE ×2 · conformance not applicable
*Status:* accepted
*How proven:* arm J; log `headless_261215-160219` L172-L189 (verdicts L188, L189); `BV-02.md` §10, §13.8.
*Result:* `VERDICT … NO-WRITE` (RDBYTE, RDWORD).

### EF-292 · In cog group 0 to 3, `GETCT WC`'s high long reads H + 1 from when `GETCT`'s low long reads −2 (the pair as read); shown on two cogs of opposite sampling parity at two consecutive wraps, in 2 loads — `CONFIRMED`
*KB:* `language/pasm2/getct.yaml`.
*Kind:* characterization
*Relation to the documents:* silent; related to EF-068 (its stale window is avoided: both engines run across the wrap). A constant offset is not separated from a skew; "leads by 2" describes the (GETCT, GETCT WC) pair as read.
*Applicability:* as EF-281.
*Coverage:* even-target cog first low `$FFFF_FFF8`, odd `$FFFF_FFF9`, step at read 2, burst span 34 clocks; the largest low still reading the old high is −3, the smallest reading the new high −2, so s = −2 exactly, both wraps; the wraps are 21.2 and 21.5 s apart (the 32-bit low long at 200 MHz). **not tested:** cog groups other than 0..3 (engine cog numbers are not printed); other burst shapes.
*Controls:* span 34 and brackets the wrap; + the high steps once by +1 inside the burst; − a burst with no wrap reads one high value.
*Support:* repeated (2 wraps × 2 loads); re-derived by two readers.
*Verdicts:* execution completed · observation LEADS by 2 clocks · conformance not applicable
*Status:* accepted
*How proven:* arm K; log `headless_261215-160219` L190-L211 (verdict L211); `BV-02.md` §11, §13.9; `BV-02-rerun2.md` §11.
*Result:* `VERDICT … LEADS by 2 clocks` (L211).

### EF-293 · After a register-operand `QMUL`, a `GETQX` started 56 or more clocks after the `QMUL`'s end takes 2 clocks; one started 55 or fewer clocks after stalls and ends 58 clocks after the `QMUL`'s end (10 of 10 runs at each of 31 points); from the `QMUL`'s issue the step is at 62, 63 or 64 clocks, varying with the load's hub phase — `CONFIRMED`
*KB:* `architecture/cordic.yaml` (`:22`, `:27`; register F-740).
*Kind:* characterization · boundary-map
*Relation to the documents:* silent on the observable frame; the documents' 52 and 55 are counted from the hand-off to the solver, which no instruction reports (E-099 stays a documents-conflict; 52 against 55 is not separated). **Extends EF-053** (the 58-clock stall); related to EF-117.
*Extends:* EF-053 (not edited).
*Applicability:* as the section note; `test-bv-03-cogs-locks-cordic`: Group A `.bin` 27,407 bytes SHA-256 `65f88defd2678264f2533011c8cebeb0bb4ca788b293cf3142644db2131e515d` (rebuilt at `9b8c24a1`), log `headless_261215-160304`; re-run 2 `.bin` 29,619 bytes SHA-256 `865dcb4e48b87bb2d792910e4bc72484528eb20825a5e5a8e9e131594aa5f654` (rebuilt at `f47e9e69`), log `headless_261215-181043`; re-run 3 `.bin` 31,851 bytes SHA-256 `765a1227fd40e435db1a0eb7b15c3b6b55851a6cbfdb51f7078e476e09498ff9` (container file), log `headless_261215-213755`.
*Coverage:* 31 points N_end 40..70, 10 runs each; stalled 10 of 10 at 40..55 (N_end + GETQX = 58 at all 16 stalled points), 0 of 10 at 56..70; no point partly stalled. The QMUL's own length was 7, 6 and 8 clocks in the three loads (not explained), so N_issue 62, 63 and 64 carry the load's hub phase; N_end 56 replicates across three loads. QMUL with register operands, X only, cog execution, one hub phase per load. **not tested:** other CORDIC commands; GETQY; the hand-off clock.
*Controls:* + leg N_end 86 (2-clock GETQX in 10 of 10); − leg no `WAITX` (stalled 10 of 10, GETQX 54); X is the run's own product; N_end = n + 6 and GETQX ≥ 2 every run.
*Support:* repeated (3 loads, 10 runs per point); re-derived by two readers.
*Verdicts:* execution completed · observation CLEAN-STEP at N_end 56 · conformance not applicable
*Status:* accepted
*How proven:* arm H; `BV-03.md` §2, §10; `BV-03-rerun3.md` §2, §14.3; log `headless_261215-213755` L38-L77 (verdict L77).
*Result:* N_end 56 (largest stalled 55); N_issue 64 (largest stalled 63).

### EF-294 · A `QMUL` in flight when the cog restarts itself with `COGINIT` at a cog address: the first `GETQX` 21 clocks after the `QMUL`'s end returned the old result with QMT 1 in 2 clocks; the `JMP` leg stalled 48 clocks and returned the new product (3 runs × 3 loads) — `CONFIRMED`
*KB:* `architecture/cordic.yaml`; `language/pasm2/coginit.yaml`.
*Kind:* characterization
*Relation to the documents:* silent. One restart mechanism, one command (`QMUL #6,#7` over a held 15), one restart point; no later `GETQX` was made, so whether the dropped command's result still reaches the held-result register after clock 56 is not observed.
*Applicability:* as EF-293 (the three loads, logs `headless_261215-160304`, `-181043`, `-213755`, with the hashes above).
*Coverage:* arm read at E = 21 (the + leg's result was ready at E = 56, so the command was in flight); (X, QMT) = (15, 1) EMPTY-OLD.
*Controls:* + leg `JMP` (E 10, 48 clocks, X 42, QMT 0); − leg empty restart (E 37, 2 clocks, X 15, QMT 1); every restarted program kept its registers.
*Support:* repeated (3 runs × 3 loads, line for line the same); re-derived by two readers.
*Verdicts:* execution completed · observation EMPTY-OLD ·  conformance not applicable
*Status:* accepted
*How proven:* arm F; `BV-03.md` §3, §10.3; `BV-03-rerun3.md` §3, §14.4; log `headless_261215-213755` L78-L97 (verdict L97).
*Result:* `VERDICT … EMPTY-OLD` (L97).

### EF-295 · A hub-exec cog's first-instruction `GETCT` lead depends on its start address: eight aligned starts 28 bytes apart give leads falling by 1 per step; a start at A+1..A+3 gives the lead of the long at A (3 loads) — `CONFIRMED`
*KB:* `language/pasm2/coginit.yaml`; related EF-217 (a different ruler, not compared).
*Kind:* characterization
*Relation to the documents:* silent.
*Applicability:* as EF-293 (hash per load); arm G of `test-bv-03-cogs-locks-cordic`; log `headless_261215-213755` L98-L107.
*Coverage:* re-run 3 base `$0000_7280`: leads 41 48 47 46 45 44 43 42 at offset 0, k = 0..7; offsets 0, 28 .. 196 at k = 0: 41 40 39 38 37 36 35 34; unaligned 1, 2, 3 and 85, 86, 87: 41 41 41 38 38 38. The numbers move with the load address (re-run 2 base `$0000_69C0`, leads 47 .. 40; Group A base `$0000_6120`, leads 48 .. 41). **not tested:** other bases; the start phase in the rotation.
*Controls:* + leg (eight different leads at one address) and − leg (each k repeats) held; every aligned launch reported and stopped itself.
*Support:* repeated (3 loads); re-derived by two readers.
*Verdicts:* execution completed · observation ADDRESS-DEPENDENT; SAME-AS-LONG · conformance not applicable
*Status:* accepted
*How proven:* arm G; `BV-03.md` §4; `BV-03-rerun3.md` §4, §14.5 (verdicts L106, L107).
*Result:* `VERDICT … ADDRESS-DEPENDENT`; `SAME-AS-LONG`.

### EF-296 · `COGINIT` new over eight busy sets picks cogs 1, 2, 5, 1, 7, 1, 3, 5: a free cog whose pair partner is busy is chosen first (PAIR-FILL), 3 runs × 3 loads — `CONFIRMED`
*KB:* `language/pasm2/coginit.yaml`; `architecture/cog_state.yaml`.
*Kind:* characterization
*Relation to the documents:* silent. Only {0,1} has no half-used pair, so the clause "else the even cog of the lowest empty pair" is not separated from lowest-free.
*Applicability:* as EF-293; arm B; log `headless_261215-213755` L108-L117.
*Coverage:* eight busy sets (`%00000001` pick 1; `%00000011` 2; `%00010011` 5; `%00000101` 1; `%01000011` 7; `%00010001` 1; `%00010111` 3; `%01010011` 5); lowest-free fits 15 of 24 picks, pair-fill 24 of 24. **not tested:** other sets.
*Controls:* + leg (cogs 0..6 busy: probe in cog 7); − leg (all busy: `$8000_000F`); every parker ran and stopped.
*Support:* repeated (3 runs × 3 loads); re-derived by two readers.
*Verdicts:* execution completed · observation PAIR-FILL · conformance not applicable
*Status:* accepted
*How proven:* `BV-03.md` §5; `BV-03-rerun3.md` §5.
*Result:* `VERDICT … PAIR-FILL` (L117).

### EF-297 · `COGINIT` new without `WC` leaves D unchanged; an explicit cog 4 with `WC` gives C 0 and D = 4; an explicit odd cog 3 starts the probe in cog 3, with C = 1 when cogs 2, 4 and 6 run and C = 0 when none run — `CONFIRMED`
*KB:* `language/pasm2/coginit.yaml`.
*Kind:* characterization
*Relation to the documents:* silent; the Silicon Doc reads C = 1 as "not started" for the new-cog forms (SD:383-392) and states nothing for the explicit form. Which condition sets C (no free pair, own partner busy, any other cog busy) is not separated.
*Applicability:* as EF-293; arm C; log `headless_261215-213755` L118-L159.
*Coverage:* modes 0..5 identical in 3 runs × 3 loads: mode 0 C 0 D 2; mode 1 (all busy) C 1 D `$F`; mode 2 no WC D = the preset; mode 3 (explicit cog 4) C 0 D 4; mode 4 (cog 3, cogs 2, 4, 6 busy) C 1 D 3, probe in cog 3; mode 5 C 0 D 3. **not tested:** the explicit even cog with parkers.
*Controls:* + leg (mode 0) and − leg (mode 1); modes 2, 3 and 5 start where asked.
*Support:* repeated (3 runs × 3 loads); re-derived by two readers.
*Verdicts:* execution completed · observation UNCHANGED; COG-ID; STARTED; PAIR-SEARCH-C · conformance not applicable
*Status:* accepted
*How proven:* `BV-03.md` §6; `BV-03-rerun3.md` §6 (verdicts L155-L158).
*Result:* four `VERDICT` lines L155-L158.

### EF-298 · `COGID n WC` for n = 8..15 gives C = 0 (no alias to n − 8); a `LOCKNEW` that fails with 15 of 16 locks taken sets C = 1 and writes D = `$0000_000F` — `CONFIRMED`
*KB:* `language/pasm2/cogid.yaml`; `language/pasm2/locknew.yaml`; `architecture/locks.yaml`.
*Kind:* characterization
*Relation to the documents:* silent. `$F` is also the number of the held lock 15 (the debugger's) and COGINIT's failure value; these are not separated.
*Applicability:* as EF-293; arm D; log `headless_261215-213755` L160-L180.
*Coverage:* locks free before the arm `%0111111111111111` (lock 15 held); COGID n WC mask for n = 15..0 `%0000000000000011`; the last `LOCKNEW` C 1 D `$F`, the first D 0; the failure-path preset `$5A5A_0B0B` was overwritten. **not tested:** a pool without the debugger's lock.
*Controls:* + COGID 0 and own id read C = 1; − stopped cogs 2..7 read C = 0; + a successful LOCKNEW writes 0..15 over the preset; − the failure-path register keeps its preset.
*Support:* repeated (3 runs × 3 loads); re-derived by two readers.
*Verdicts:* execution completed · observation ZERO; WRITTEN (`$F`) · conformance not applicable
*Status:* accepted
*How proven:* `BV-03.md` §7; `BV-03-rerun3.md` §7 (verdicts L179-L180).
*Result:* `VERDICT … ZERO`; `VERDICT … WRITTEN`.

### EF-299 · The holder's own `LOCKREL D WC` reads C = 0 and D = its own id; another cog's `LOCKREL` while the lock is held reads C = 1 and D = the holder's id — `CONFIRMED`
*KB:* `language/pasm2/lockrel.yaml`; `architecture/locks.yaml`.
*Kind:* characterization
*Relation to the documents:* silent. The class name STATE-AFTER claims a mechanism the rig does not isolate ("C = 1 only when held by another cog" reads the same). The `holder` and `query` rows print never-written zeros of the freshly loaded image; they are not readings.
*Applicability:* as EF-293; arm E; log `headless_261215-213755` L181-L204.
*Coverage:* own release (cog 1) C 0 D 1, again C 0 D 1; query by cog 2 while cog 1 holds: C 1 D 1; the holder released by cog 0: C 0 D 0. **not tested:** other cogs as holder.
*Controls:* + leg; − leg (a query after the own release reads C 0); the control "another cog's LOCKTRY takes the lock after the release" prints held only.
*Support:* repeated (3 runs × 3 loads); re-derived by two readers.
*Verdicts:* execution completed · observation STATE-AFTER · conformance not applicable
*Status:* accepted
*How proven:* `BV-03.md` §8; `BV-03-rerun3.md` §8 (verdict L204).
*Result:* `VERDICT … STATE-AFTER` (L204).

### EF-300 · Two cogs race `LOCKTRY` on one lock over pairs (1,2), (1,5), (3,7), (1,6) and (2,7), both role assignments, 1,440 trials: the cog whose `LOCKTRY` completed first took the lock in 1,440 of 1,440 trials; the earlier starter lost all 272 trials where the orders disagree; neither a lower-id nor a higher-id preference holds (20 of 26 against 6 of 26 on (1,6) and (2,7)) — `CONFIRMED`
*KB:* `language/pasm2/locktry.yaml`; `architecture/locks.yaml`.
*Kind:* characterization
*Relation to the documents:* silent. The single-assignment SLOT-ORDER of Group A and re-run 2's INCONCLUSIVE are superseded by this design.
*Applicability:* as the section note; `test-bv-03-cogs-locks-cordic` re-run 3 `.bin` 31,851 bytes SHA-256 `765a1227fd40e435db1a0eb7b15c3b6b55851a6cbfdb51f7078e476e09498ff9` (container file), log `headless_261215-213755` L205-L451, 2026-12-15 21:37.
*Coverage:* 144 trials per pair and assignment (offB 0..8, T mod 8 = 0..7, two passes); discriminating 272, equal start 160; BOTH TAKEN 0, NEITHER TAKEN 0. A slot model (a LOCKTRY completes at its own cog's hub slot, phase cog id + constant mod 8) equals all 90 offB lines; counts depend on the id distance only ((1,5) equals (3,7); (1,6) equals (2,7)). **Premise (e-order = hub order) not excluded by any leg.** Cog 0 and cog 4 were not raced; a rule using both ids at once is not excluded. **not tested:** other pairs.
*Controls:* − leg (lock returned): neither cog takes it (L446-L447); synchrony control s_B − s_A = offB − offA within 8 clocks (L448-L450); every second LOCKTRY took the lock; 60 + legs held; cogs as asked in all 90 lines.
*Support:* single-run (one load, 1,440 trials); re-derived by two readers (`BV-03-rerun3.md` §9, §14.1; `BV-03-rerun3-second-read.md`).
*Verdicts:* execution completed · observation SLOT-ORDER (4 of 4 separated pairs) · conformance not applicable
*Status:* accepted
*How proven:* arm A; log L205-L451 (verdict L451).
*Result:* `VERDICT … SLOT-ORDER` (L451).

### EF-301 · A `LOCKTRY`'s duration (end stamp less start stamp) depends on the cog id and the CT phase, not on whether it won: 30 of 30 winner and loser pairs are equal, and duration less id is constant mod 8 at one phase — `CONFIRMED`
*KB:* `language/pasm2/locktry.yaml`.
*Kind:* characterization (support for EF-300)
*Relation to the documents:* silent.
*Applicability:* as EF-300; the 60 + leg rows.
*Coverage:* cogs 1, 2, 3, 5, 6, 7 at three phases: leg index 0 durations 7, 8, 9, 11, 12, 13 clocks; index 1 6, 7, 8, 10, 11, 12; index 2 13, 6, 7, 9, 10, 11. **not tested:** cogs 0 and 4.
*Controls:* as EF-300 (+ legs).
*Support:* single-run; re-derived by two readers.
*Verdicts:* execution completed · observation duration independent of the result · conformance not applicable
*Status:* accepted
*How proven:* `BV-03-rerun3.md` §9, §14.2; leg rows of log `headless_261215-213755`.
*Result:* 30 of 30 equal winner and loser durations.

### EF-302 · With a pins-off streamer pulling the FIFO (blocking `RDFAST #0`, `SETXFRQ $4000_0000`, `XINIT $B001_FFFF`), one `RDLONG` issued k clocks after the `XINIT` took 16 clocks longer than with the FIFO idle at k mod 32 = 8..15, 8 clocks longer at 16..23 and no longer at 0..7 and 24..31, the same in each of four 32-k periods over k = 0..127 (64 of 128 k delayed, none shorter); a 64-long `SETQ` block started 32 + k clocks after the `XINIT` took 64 more at k = 0..3 and 80 more at k = 4..7 — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml` (`:65`, `:202`); `architecture/hub.yaml` (`:129`); `architecture/fifo.yaml`; `language/pasm2/xinit.yaml`; `language/pasm2/setxfrq.yaml`.
*Kind:* characterization · boundary-map
*Relation to the documents:* silent. The served pages say a block `RDLONG` yields to the FIFO when both want the same slice and do not say a single `RDLONG` is delayed by a streamer pulling the FIFO. Related to EF-143 (a pulling streamer made a 64-long block 48..72 clocks longer); this entry's block excess is 64 and 80, the 80 above EF-143's range, from a different configuration (a block started 32 + k clocks after the `XINIT`), so it is not called a disagreement. Group A's arm R had a failed + leg and no verdict (its raw rows are not filed); re-run 2's arm R, a different design, read DELAYED at 10 of 26 k, with the 16-clock window at k mod 32 = 16..23, against 8..15 here (the 8-k move between loads is not explained).
*Applicability:* as the section note; `test-bv-04a-hub-fifo` re-run 3 `.bin` 31,871 bytes SHA-256 `836272acb8e85692f4ba04ae06c3b008e85978ca38b9f995750c0cd5b5d8af19` (container file; source at `61058d90`), log `headless_261215-213800`, 2026-12-15 21:38. No pin driven: both streamer commands have D[23] = 0 and D[27:24] = 0.
*Coverage:* run 1 printed. Single `RDLONG` right after the `RDFAST`, k = 0..127 in four lines of 32, pulling streamer, every line `18 17 16 15 14 13 12 11 | 34 33 32 31 30 29 28 27 | 26 25 24 23 22 21 20 19 | 18 17 16 15 14 13 12 11`; the FIFO-idle reference at k mod 8 is `18 17 16 15 14 13 12 11`. Delay d(k) 0 for k mod 32 in 0..7, +16 in 8..15, +8 in 16..23, 0 in 24..31 (delayed k 8..23, 40..55, 72..87, 104..119; largest delay 16). 64-long block 32 + k after the `XINIT`, k = 0..7: pulling `143 142 141 140 163 162 161 160`, FIFO idle `79 78 77 76 83 82 81 80`. A delayed k (119) lies in the last 32 of the sweep, so the program's extent class is NOT-ENDED; the raw rows recur with period 32 four times, which the second reader reads as RECURRING; whether the delay goes on past k = 127 is not shown. **not tested:** k beyond 127; other streamer rates; other pulling commands; a controlled FIFO phase (the streamer starts at the phase `WAITX k` sets); runs 2 and 3 (gated by the program, not printed); the cause of the 32-k period, of the zero delay at k mod 32 = 0..7 and 24..31 while the FIFO is filling, or of the 80 at block phases 4..7.
*Controls:* + leg: the pulling block takes longer than the late block at 8 of 8 phases; − leg: the late singles over k = 0..7 take the clock set {11..18}, the same set as the no-`RDFAST` singles; the immediate-command streamer (EF-303) is 0 at all 128 k; `POLLXRO` control printed held (L102), the flag values not printed. Errata: the blocking `RDFAST` is not in E7's window (arm R never issues a no-wait `RDFAST`); `SETQ` directly before its `RDLONG` (E1 not engaged); `GETCT` without WC (E3 not engaged).
*Support:* single-run (run 1 printed, three gated by the program); re-derived by two readers (`BV-04a-rerun3.md` §2, §12.1; `BV-04a-rerun3-second-read.md` §3, §5), who agree on DELAYED and FIFO-PULL and differ in naming the extent (see Coverage).
*Verdicts:* execution completed · observation DELAYED (64 of 128 k); extent NOT-ENDED by the pre-registered order, rows recurring with period 32; source FIFO-PULL · conformance not applicable
*Status:* accepted
*How proven:* arm R (g1 hub_fifo); log `headless_261215-213800` L75-L106 (verdicts L104-L106); `BV-04a-rerun3.md` §2, §12.1.
*Result:* `VERDICT g1-hub_fifo: DELAYED` (L104); `… extent: NOT-ENDED` (L105); `… source: FIFO-PULL` (L106).

### EF-303 · With the streamer running on an immediate command (`XINIT $7001_FFFF`, same rate, no FIFO data), no single `RDLONG` at any k = 0..127 and no 64-long block at any of 8 phases was delayed against the FIFO-idle cells: the delays of EF-302 need the FIFO pulled — `CONFIRMED`
*KB:* as EF-302: `language/pasm2/concepts/setq_block_ops.yaml`; `architecture/hub.yaml`; `architecture/fifo.yaml`; `language/pasm2/xinit.yaml`.
*Kind:* characterization (support for EF-302, the control that names its source)
*Relation to the documents:* silent. One immediate command (D[31:28] = %0111), one streamer rate, no FIFO data; a different non-FIFO command could differ and the arm runs none.
*Applicability:* as EF-302.
*Coverage:* imm-streamer singles, every line of 32 k: `18 17 16 15 14 13 12 11` four times, so the difference to the FIFO-idle single is 0 at all 128 k; imm block 32 + k clocks after the `XINIT`, k = 0..7: `79 78 77 76 83 82 81 80`, equal to the FIFO-idle block at all 8 phases (difference 0). Run 1 printed. **not tested:** other immediate commands, other rates; runs 2 and 3.
*Controls:* the imm run uses the same `RDFAST`, `SETXFRQ` and an `XINIT`, so the streamer starting, the NCO running and the instructions added in the engine are not the cause; the + leg of EF-302 (pulling block longer at 8 of 8 phases) held in the same run.
*Support:* single-run (run 1 printed); re-derived by two readers.
*Verdicts:* execution completed · observation FIFO-PULL · conformance not applicable
*Status:* accepted
*How proven:* arm R; log `headless_261215-213800` L75-L106 (verdict L106); `BV-04a-rerun3.md` §2, §12.2.
*Result:* `VERDICT g1-hub_fifo source: FIFO-PULL` (L106).

### EF-304 · After an `RDFAST` block-count-1 wrap, `GETPTR` keeps B + 4k (68 at k = 17) while the data wraps to long 0: the pointer counts the bytes read, not the next long's address, in 5 of 5 runs in each of 3 loads — `CONFIRMED`
*KB:* `language/pasm2/getptr.yaml` (`:20`); `language/pasm2/rfvar.yaml` (`:37`); `language/pasm2/rfvars.yaml` (`:35`); `language/pasm2/rdfast.yaml`; `architecture/fifo.yaml`; register F-745.
*Kind:* characterization · conformance
*Relation to the documents:* contradicts the served `getptr.yaml:20` ("GETPTR returns the hub address of the next unread byte of the FIFO read stream"), `rfvar.yaml:37` and `rfvars.yaml:35` ("GETPTR returns the hub address of the next unread byte") for a block that has wrapped: the data had wrapped to long 0 at B while `GETPTR` read B + 68 (register F-745). The Silicon Doc is silent. Related to EF-160 (the FIFO read position in cog main) and XF-019 (RFVAR and RFVARS `GETPTR` advance, without a wrap); with the block count 0 leg here it carries XF-019's reading to `RFLONG`.
*Applicability:* as the section note; `test-bv-04a-hub-fifo`: Group A `.bin` 28,471 bytes SHA-256 `235cd464fa122559dc4f7b36f10935d412b21ae1f260012b1535fdff5924a6e0` (rebuilt at `9b8c24a1`), log `headless_261215-160306`; re-run 2 `.bin` 28,695 bytes SHA-256 `4c42350ba7fef79269aa3e541d5ceea874d5c514dd143f292b4a607538fb0f58` (rebuilt at `f47e9e69`), log `headless_261215-181046`; re-run 3 `.bin` 31,871 bytes SHA-256 `836272acb8e85692f4ba04ae06c3b008e85978ca38b9f995750c0cd5b5d8af19` (container file), log `headless_261215-213800`.
*Coverage:* B 64-byte aligned (`$0000_64C0`, `$0000_6580`, `$0000_7200` in the three loads), long i holds `$3C00_0000 + i`, block count 1; `GETPTR − B` after reads 14..21 is `56 60 64 68 72 76 80 84` (= 4k) in every run; a wrapping pointer would read `56 60 0 4 8 12 16 20`. Read 17 returned `$3C00_0000` (long 0), FBW 1, raw `GETPTR` after read 17 = B + 68. **not tested:** block counts above 1; a start other than B; `RFBYTE`/`RFWORD` for the wrap itself (EF-305 gives the byte-read count past a wrap); reads 1..13 and the + and − leg reads other than 17 are not printed (the program checks all 21 reads; the second reader re-derived k = 14, 15).
*Controls:* + leg (read k returns long (k − 1) mod 16, FBW set); − leg (block count 0: read 17 returned `$3C00_0010`, FBW 0, same `GETPTR` series); control `GETPTR` = B + 4k for k = 1..15; no leg separates "counts the bytes read" from "reads 4k past B for another reason".
*Support:* repeated (5 runs × 3 loads, identical but for the addresses); re-derived by two readers (`BV-04a.md` §2, §10.1; `BV-04a-second-read.md` §1; `BV-04a-rerun3.md` §3, §12.3).
*Verdicts:* execution completed · observation LINEAR · conformance contradicts `getptr.yaml:20`, `rfvar.yaml:37`, `rfvars.yaml:35` after a block wrap
*Status:* accepted
*How proven:* arm P; logs `headless_261215-160306` L35-L45, `headless_261215-181046` (verdict L45), `headless_261215-213800` L35-L48 (verdict L46).
*Result:* `VERDICT VO-J-094: LINEAR` (L45, L45, L46).

### EF-305 · `RDFAST` block count 1 at B + u (u = 1..3), then 80 `RFBYTE`: the block read runs to the end of the 64-byte block B..B+63 and wraps to B, so read i returns byte (u + i) mod 64 from B, and `GETPTR − B` = 80 + u afterwards — `CONFIRMED`
*KB:* `language/pasm2/rdfast.yaml` (`:58-60`); `architecture/fifo.yaml` (`:62-63`); `language/pasm2/rfbyte.yaml`; `language/pasm2/getptr.yaml`.
*Kind:* characterization
*Relation to the documents:* silent. The served pages say a wrapping start must be long-aligned (`rdfast.yaml:59`, `fifo.yaml:63`) and do not say where a byte-offset start wraps; this entry is for offsets 1..3 from a 64-byte-aligned B. `GETPTR − B` = u + 80 is the same byte counting past the wrap as EF-304 (register F-745).
*Applicability:* as EF-304 (the three loads, logs `headless_261215-160306`, `-181046`, `-213800`, with the hashes above).
*Coverage:* per u, reads 0..3, 60..67 and 76..79 (three runs each, identical in every load): u 1 `1 2 3 4`, `61 62 63 0 1 2 3 4`, `13 14 15 16`; u 2 `2 3 4 5`, `62 63 0 1 2 3 4 5`, `14 15 16 17`; u 3 `3 4 5 6`, `63 0 1 2 3 4 5 6`, `15 16 17 18`; FBW 1; `GETPTR − B` 81, 82, 83. The four candidate patterns (end of block to base, 64 bytes from the start to start or to base, no wrap) are pairwise different on the printed windows; only end-of-block-to-base fits. Only 16 of the 80 reads per run are printed (the program classifies all 80). **not tested:** block counts other than 1; a base not 64-byte aligned; the start phase in the hub rotation; `WRFAST`; `RFWORD`/`RFLONG`.
*Controls:* + leg (u = 0: bytes 0..63 then 0..15, `GETPTR − B` 80); − leg (block count 0 at B + u: bytes u..u+79 in order, FBW 0).
*Support:* repeated (3 runs per u × 3 loads, identical); re-derived by two readers.
*Verdicts:* execution completed · observation END-OF-BLOCK-TO-BASE ×3 · conformance not applicable
*Status:* accepted
*How proven:* arm U (g4-4); logs `headless_261215-160306` (verdict L64), `-181046` (L64), `-213800` L49-L65 (L65); `BV-04a.md` §3, §10.2; `BV-04a-rerun3.md` §4.
*Result:* `VERDICT g4-4: u 1 END-OF-BLOCK-TO-BASE; u 2 END-OF-BLOCK-TO-BASE; u 3 END-OF-BLOCK-TO-BASE`.

### EF-306 · A no-wait `RDFAST` followed at once by an `RFLONG` returns zero (24 of 24 runs) and takes no long: the next two `RFLONG`s, 42 clocks later, return longs 0 and 1 and `GETPTR − B` is 8 — `CONFIRMED`
*KB:* `language/pasm2/rdfast.yaml` (`:66`, `:95`); `language/pasm2/rflong.yaml`.
*Kind:* characterization
*Relation to the documents:* agrees with the served "the next RFLONG returns $0000_0000" after a no-wait `RDFAST` (`rdfast.yaml:66`, `:95`); the served pages do not say whether that read takes a long. Related to EF-073 (a read before 8-15 clocks returns zero). The arm reads inside EF-073's no-wait window by design, and `v0` = 0 does not separate EF-073's early-read zero from E7's "previous hub read's long" (the engine's done flag, also 0); the verdict rests on the two reads at 42 clocks, outside the window.
*Applicability:* as EF-304.
*Coverage:* arm v0 `$0000_0000` in 24 of 24 arm runs (3 runs × 8 hub phases; Group A and re-run 3 state the count, re-run 2 is line for line the same), v1 `$3C00_0000`, v2 `$3C00_0001`, `GETPTR − B` 8 (last run printed). **not tested:** `RFBYTE`/`RFWORD`; block counts other than 0; delays other than an `RFLONG` with no instruction between; one buffer.
*Controls:* + leg (blocking `RDFAST`, three reads: `$3C00_0000`, `$3C00_0001`, `$3C00_0002`, `GETPTR − B` 12); − leg (no-wait, `WAITX #40`, two reads: `$3C00_0000`, `$3C00_0001`, `GETPTR − B` 8, no early read).
*Support:* repeated (3 loads; the last run printed); re-derived by two readers.
*Verdicts:* execution completed · observation TAKES-NOTHING · conformance not applicable
*Status:* accepted
*How proven:* arm T (g3-24); logs `headless_261215-160306` (verdict L73), `-181046` (L73), `-213800` (L74); `BV-04a.md` §4, §10.3; `BV-04a-rerun3.md` §5; `BV-04a-rerun3-second-read.md` §2, §3.
*Result:* `VERDICT g3-24: TAKES-NOTHING`.

### EF-307 · A 12-long `SETQ` block `RDLONG` at K + u (u = 1..3, K 32-byte aligned) takes exactly 1 clock more than at K at all 8 hub phases and returns the longs as addressed (3 runs × 3 loads) — `CONFIRMED`
*KB:* `language/pasm2/rdlong.yaml` (`:13`); `language/pasm2/setq.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `architecture/hub.yaml`.
*Kind:* characterization
*Relation to the documents:* agrees with the served "+1 clock if the long crosses a hub long" (`rdlong.yaml:13`) for the first long, and shows the block takes it once, not once per long; related to EF-186 (+1 for a crossing single access) and EF-144 (one clock per long).
*Applicability:* as EF-304.
*Coverage:* run 1, clocks at k = 0..7. Group A: block at K `31 30 29 28 27 26 25 24`, at K + 1..3 `32 31 30 29 28 27 26 25`, at K + 4 `24 31 30 29 28 27 26 25`; single at K `18 17 16 15 14 13 12 11`, at K + 1 `19 18 17 16 15 14 13 12`. Re-run 3: K `29 28 27 26 25 24 31 30`, K + 1..3 `30 29 28 27 26 25 32 31`, K + 4 `30 29 28 27 26 25 24 31`; single at K `16 15 14 13 12 11 18 17`, at K + 1 `17 16 15 14 13 12 19 18`. K + u less K is 1 at all eight k for u = 1, 2, 3 in every load; the absolute clocks rotate with the load's hub phase, the +1 does not. Data AS-ADDRESSED printed 1 in every row. **not tested:** block sizes other than 12 longs; K not 32-byte aligned; the per-long cost; runs 2 and 3 of each cell (the program checks them).
*Controls:* + leg (a single `RDLONG` at K + 1 takes +1 at all eight k); − leg (the block at K + 4 takes the same clock set as at K).
*Support:* repeated (3 loads, identical but for the rotation); re-derived by two readers.
*Verdicts:* execution completed · observation LONGER-EVERY-PHASE (+1) ×3, data AS-ADDRESSED · conformance not applicable
*Status:* accepted
*How proven:* arm K (g2-2); logs `headless_261215-160306` L86-L96 (verdict L96), `-181046` (L98), `-213800` L108-L119 (L118); `BV-04a.md` §5, §10.4; `BV-04a-rerun3.md` §6.
*Result:* `VERDICT g2-2: u 1 LONGER-EVERY-PHASE (K + u less K at k = 0..7: 1 1 1 1 1 1 1 1), data AS-ADDRESSED` and the same for u 2 and u 3.

### EF-308 · A `SETQ2` block over LUT `$1FC..$1FF` raises SE1 at the first poll for a read of `$1FC` or `$1FF` and a write of `$1FC`, and at the second poll for a write of `$1FF`; a block at `$100` raises none: the event follows the address — `CONFIRMED`
*KB:* `language/pasm2/setse1.yaml` (`:19-27`, `:50`); `language/pasm2/setq2.yaml`; `language/pasm2/pollse1.yaml`; `architecture/lookup_ram.yaml` (`:93-98`); `architecture/event_system.yaml`.
*Kind:* characterization
*Relation to the documents:* silent for block transfers: `setse1.yaml` names the LUT read and write events at `%1111111AA` (`$1FC..$1FF`) for an access by the cog and does not say a `SETQ2` block raises them or when. Related to EF-289 (`POLLSE1` first sees a `WRLUT`'s flag one instruction later than a `RDLUT`'s): L4's late event is the same direction.
*Applicability:* as EF-304.
*Coverage:* (c0, c1, c2) of the last run, c0 = SE1 before the action: L0 (read `$1FC`, `SETQ2 #3` `WRLONG` LUT `$1FC..$1FF` to hub) `0 1 0` EVENT; L1 (read `$1FF`, same block) EVENT; L2 (read `$1FC`, `SETQ2 #5`, `$1FA..$1FF`) EVENT; L3 (write `$1FC`, `SETQ2 #3` `RDLONG`, hub to LUT `$1FC..$1FF`) EVENT; L4 (write `$1FF`, same block) `0 0 1` LATE-EVENT (not set at the first poll, set at the second); S1 and S2 (blocks at `$100..$103`, read and write side) `0 0 0` NO-EVENT. Read side: L0, L1, L2 EVENT against S1 NO-EVENT; write side: L3 EVENT against S2 NO-EVENT, so the write-side "follows the address" rests on L3 and S2 (L4 counts in neither). L4 is a write of `$1FF`, the last long of its block; no single access at `$1FF` was run, so the late event may belong to the address, to the last long of a block write, or to a write at `$1FF` in general. **not tested:** SE2..SE4; block counts other than 3 and 5; a companion cog; only the last run is printed.
*Controls:* + legs (a single `RDLUT` and a single `WRLUT` of `$1FC` give `1 0`); − legs (singles at `$100` give `0 0`); c0 = 0 in every row; every block moved its longs (printed held).
*Support:* repeated (the last run printed in each of 3 loads, identical rows); re-derived by two readers.
*Verdicts:* execution completed · observation EVENT ×4, LATE-EVENT ×1, NO-EVENT ×2 · conformance not applicable
*Status:* accepted
*How proven:* arm L (g4-25); logs `headless_261215-160306` (verdicts L113-L119), `-181046` (L115-L121), `-213800` (L135-L141); `BV-04a.md` §7, §10.5; `BV-04a-rerun3.md` §7.
*Result:* `VERDICT g4-25: L0 … EVENT`, `L1 … EVENT`, `L2 … EVENT`, `L3 … EVENT`, `L4 … LATE-EVENT (not set at the first poll after the action, set at the second)`, `S1 … NO-EVENT`, `S2 … NO-EVENT`.

### EF-309 · (M1) After `WRFAST`, an `RFLONG` returns 0 (Z 1), takes nothing, and the next `WFLONG`s land at W[0], W[1]; (M2) after `RDFAST`, a `WFLONG` writes nothing found in R (96 longs) or W (16), and the next `RFLONG`s return R[0], R[1] — `CONFIRMED`
*KB:* `language/pasm2/wrfast.yaml`; `language/pasm2/rdfast.yaml`; `language/pasm2/rflong.yaml`; `language/pasm2/wflong.yaml`; `architecture/fifo.yaml`.
*Kind:* characterization
*Relation to the documents:* silent. M1's zero is not separated from EF-073's early-read zero (the `RFLONG` comes straight after a write FIFO is started, so "no read data in write mode" and the early-read zero read alike). M2's absence is of a write in R and W only.
*Applicability:* as EF-304.
*Coverage:* M1, three runs per load: W[0..3] = A1 `$1357_2461`, A2 `$1357_2462`, `$7E00_0002`, `$7E00_0003`; the `RFLONG` returned `$0000_0000`, Z 1, `GETPTR − W` 0. M2, three runs per load: R[0..2] unchanged (`$3C00_0000..2`), A3 found in neither R's 96 longs nor W's 16; v1 `$3C00_0000`, v2 `$3C00_0001`, `GETPTR − R` 8. The leg lines print engine registers that never ran (`Z 0`, `GETPTR − W −26240`, `v1 $0000_0000`, `GETPTR − R −25792`): unwritten zeros, not readings. **not tested:** a write outside R and W; a write still pending in the FIFO when the cog stops (the M2 + leg ends with an `RDFAST` that waits for the `WRFAST` to finish; the arm has only `WAITX #40`); a plain write with only the 40-clock settle.
*Controls:* M1 + leg (`WRFAST`, `WFLONG` X, A1, A2: W[0..2] = X, A1, A2), − leg (`WRFAST`, `NOP`, A1, A2: W[0..1] = A1, A2); M2 + leg (`WRFAST` R, `WFLONG` A3: A3 at R[0], found by the same scan), − leg (`RDFAST`, `NOP`, two `RFLONG`s: R[0], R[1], A3 nowhere); every arm run reported.
*Support:* repeated (3 runs × 3 loads, line for line the same); re-derived by two readers.
*Verdicts:* execution completed · observation M1 TAKES-NOTHING; M2 write NO-WRITE-SEEN (not excluded: a write outside R and W, or one not yet landed), reads TAKES-NOTHING · conformance not applicable
*Status:* accepted
*How proven:* arm M (g5-18); logs `headless_261215-160306` (verdicts L139, L141), `-181046` (L141, L143), `-213800` (L161, L163); `BV-04a.md` §8, §10.6; `BV-04a-rerun3.md` §7; `BV-04a-rerun3-second-read.md` §3.
*Result:* `VERDICT g5-18 M1: … TAKES-NOTHING`; `VERDICT g5-18 M2: the write: NO-WRITE-SEEN (not excluded: a write outside R and W); the reads after it: TAKES-NOTHING`.

### EF-310 · `GETPTR` executed from hub RAM returns its own address + 4 (32 of 32 cells); after returning to cog code, the cog's `GETPTR` reads the leaving `RET`'s address + 8 — `CONFIRMED`
*KB:* `language/pasm2/getptr.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml`.
*Kind:* characterization
*Relation to the documents:* silent: the served pages say nothing of `GETPTR` in hub execution. The second clause (the cog `GETPTR` after leaving hub code) is not a pre-registered class; it is read from the printed values.
*Applicability:* as the section note; `test-bv-04b-hub-exec` `.bin` 20,631 bytes SHA-256 `fd4d1ab48a850d9df4238a9ea6937bc5e76f9e5aad2bf6d8cbfe28b805c03aee` (container file; the source is unchanged since `19258cef`), log `headless_261215-160307`, 2026-12-15 16:03.
*Coverage:* hub code buffer `$0000_45C0`, a 6-long template at eight placements 28 bytes apart, entered with 0, 1, 2 and 3 `NOP`s before the `GETPTR`: `GETPTR − A` = 4 in all 32 cells; the cog `GETPTR` after the return, less A, = 16 in all 32 cells (A + 8 is the `RET`). Run 1 printed; the program requires runs 2 and 3 to agree, else INCONCLUSIVE. A value that tracks the FIFO fill state is excluded by the constant over the four entries and eight placements. **not tested:** other hub addresses or alignments.
*Controls:* the buffer is at `$400` or above (held, L33); + leg (cog `RDFAST` B, three `RFLONG`s: `GETPTR − B` 12, raw `$0000_4578`); every run reached the `MOV` after its `GETPTR`.
*Support:* single-run (one load; run 1 printed, three gated by the program); re-derived by two readers (`BV-04b.md` §2, §6.1; `BV-04b-second-read.md` §1).
*Verdicts:* execution completed · observation FIXED-OFFSET (d = 4) · conformance not applicable
*Status:* accepted
*How proven:* arm G, G1 (g4-15); log L32-L54 (G1 rows L37-L40, verdict L53).
*Result:* `VERDICT g4-15 G1: FIXED-OFFSET` (L53).

### EF-311 · Two `RFLONG`s in a cog routine called from hub code (the `CALL` at C) return the hub longs at C + 8 and C + 12, the instruction stream; `GETPTR` in the routine reads C + 8 before them and C + 16 after — `CONFIRMED`
*KB:* `language/pasm2/getptr.yaml`; `language/pasm2/rflong.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml` (`:167-170`, `:305`).
*Kind:* characterization
*Relation to the documents:* silent. The served pages list the FIFO instructions as not usable in hub execution (`cog_hub_execution.yaml:305`, `rflong.yaml:13`); this `RFLONG` ran in cog RAM, called from hub code, and the entry records that it read the hub instruction stream (C + 8, C + 12), not the buffer B that a cog `RDFAST` had set. Whether that counts as "during hub execution" is what the arm asks; the barred list (SD:353-358) does not settle it.
*Applicability:* as EF-310.
*Coverage:* at each of the 8 placements: v0 `$F544_6601`, v1 `$F544_6602` (the template's two `OR` longs at C + 8 and C + 12), i = 2, `GETPTR − C` 8 before and 16 after; run 1 printed (the program requires runs 2 and 3 to agree). **not tested:** one `RFLONG` pair; one tag pattern; the cog's start phase (the placements vary the slice).
*Controls:* − leg (cog `RDFAST` B, two `RFLONG`s: `$3C00_0000`, `$3C00_0001`, found at no placement of the template by construction); every run ran the cog routine and returned through the `RET` at C + 4.
*Support:* single-run (one load; run 1 printed, three gated); re-derived by two readers.
*Verdicts:* execution completed · observation HUB-LONGS-AT-C (i = 2) · conformance not applicable
*Status:* accepted
*How proven:* arm G, G2; log `headless_261215-160307` L41-L54 (verdict L54); `BV-04b.md` §2, §6.2.
*Result:* `VERDICT g4-15 G2: HUB-LONGS-AT-C` (L54).

### EF-312 · `GETPTR` after a blocking `RDFAST`, before any read, equals the start address, and is unchanged 8 `NOP`s later (cog execution) — `CONFIRMED`
*KB:* `language/pasm2/getptr.yaml`; `language/pasm2/rdfast.yaml`.
*Kind:* characterization (a sub-reading the program prints and does not gate)
*Relation to the documents:* silent; consistent with arm P of BV-04a, which printed "before any read 0" in Group A (EF-304).
*Applicability:* as EF-310.
*Coverage:* `GETPTR − B` 0 after `RDFAST B` before any FIFO read and 0 eight `NOP`s later (raw `$0000_456C`, `$0000_456C`), "EQUAL in every run" (last run printed). No pre-registered class: the program prints it as "sub-reading, not a gate". **not tested:** other start addresses; a longer wait.
*Controls:* as EF-310 (the + leg's `GETPTR − B` 12 after three reads).
*Support:* single-run (one load); re-derived by two readers.
*Verdicts:* execution completed · observation EQUAL (printed sub-reading, no pre-registered class) · conformance not applicable
*Status:* accepted
*How proven:* arm G sub-reading; log `headless_261215-160307` L36; `BV-04b.md` §2, §6.3.
*Result:* `sub-reading, not a gate: cog GETPTR - B after RDFAST B, before any FIFO read 0, eight NOPs later 0 (raw $0000_456C, $0000_456C), last run: EQUAL in every run` (L36).

### EF-313 · A `_RET_ RDLONG` or `_RET_ WRLONG` in a cog routine called from hub code adds 14 or 12 clocks for the return into hub, one value at all 8 hub phases, inside the 11..18 range of a `_RET_ WAITX` return; no addition below 11 was seen, and an overlap hidden in the hub-slice wait is not resolved — `CONFIRMED`
*KB:* `language/pasm2/ret.yaml`; `language/pasm2/concepts/conditional_execution.yaml` (`:196-216`); `language/pasm2/concepts/cog_hub_execution.yaml`.
*Kind:* characterization
*Relation to the documents:* silent. The program quotes the instruction table's "+11...18" (CSV:434) as what a return adds after a `WAITX`; the pre-registered rule reads any addition from 11 to 18 as NO-OVERLAP, so an overlap hidden in the wait for the first fetch's hub slice (up to 7 clocks) is not resolved. The second reader notes the return inside the access (`_RET_`) completes exactly 8 clocks (X_sep − add = 8 for both accesses) sooner than a separate `GETCT` + `RET`; whether that is overlap or only the two-clock shift of the start phase is not decided.
*Applicability:* as EF-310.
*Coverage:* the routine copied to `$0000_4840` (mod 32 = 0). + leg `_RET_ WAITX w`, w = 0..7: P(w) `18 17 16 15 14 13 12 11`. `RDLONG`, run 1, k = 0..7: R' `16 15 14 13 12 11 18 17` (8 values), X_sep 22 at every k, add 14 at every k. `WRLONG`: R' `10 9 8 7 6 5 12 11`, X_sep 20, add 12 at every k. P's range is measured at k = 0 only. **not tested:** more than one scratch address and one hub-code address; a start phase of the separate return other than the one run; runs 2 and 3 (the program requires each cell's add(k) to agree).
*Controls:* + leg (P(w) takes eight values, range 11..18 over every run); − leg (X_sep − 2 in 13..20 at every k, every run): 20 for `RDLONG`, on the upper edge of the band (21 would have been NO VERDICT), 18 for `WRLONG`; D2: R' took 8 values over k in both, so the return began at different points of the access.
*Support:* single-run (one load; run 1 printed, three gated); re-derived by two readers.
*Verdicts:* execution completed · observation NO-OVERLAP (RDLONG add 14, WRLONG add 12) · conformance not applicable
*Status:* accepted
*How proven:* arm Q (g2-1); log `headless_261215-160307` L56-L70 (verdicts L65, L70); `BV-04b.md` §3, §6.4; `BV-04b-second-read.md` §2.
*Result:* `VERDICT g2-1: RDLONG: NO-OVERLAP - the return added 14 clocks at every k …` (L65); `WRLONG: NO-OVERLAP - the return added 12 clocks at every k …` (L70).

### EF-314 · Hub code patching a long N ahead by `WRLONG` ran the old instruction for N ≤ 20 and the new one from N = 21, at every hub phase — `CONFIRMED`
*KB:* `language/pasm2/concepts/cog_hub_execution.yaml` (`:282-286`); `language/pasm2/idioms/self-modifying-code.yaml`; `language/pasm2/wrlong.yaml`.
*Kind:* characterization · boundary-map
*Relation to the documents:* silent. Not a FIFO-depth claim: the Silicon Doc gives the FIFO's depth as cogs + 11 = 19 stages (SD:3015; `cog_hub_execution.yaml:282-286`), and the boundary here is a distance in longs between a patching `WRLONG` and the patched instruction, with the old instruction still run at N = 20; the document gives the FIFO's depth, not the cog's pipeline, so it is not called a contradiction.
*Applicability:* as EF-310.
*Coverage:* buffer `$0000_4700` (mod 32 = 0), row N = 1..40 `OOOOOOOOOOOOOOOOOOOONNNNNNNNNNNNNNNNNNNN` (20 old, 20 new, no mixed row, no per-N detail line), hub phases k = 0..7; the program requires all three runs to agree. **not tested:** another buffer address or alignment; a filler other than `NOP`; a write other than `WRLONG`; a hub-execution fault elsewhere is neither observed nor excluded.
*Controls:* + leg (N = 64: NEW at every k, last trial's marker 2); − leg (a cog `MOV` patching the next instruction: OLD, marker 1); every trial reported and the hub long N held NEW (the patch landed).
*Support:* single-run (one load; run 1 printed, three gated); re-derived by two readers.
*Verdicts:* execution completed · observation STEP (S1 = 21) · conformance not applicable
*Status:* accepted
*How proven:* arm S (g4-23); log `headless_261215-160307` L71-L80 (row L76, verdict L80); `BV-04b.md` §4, §6.5.
*Result:* `VERDICT g4-23: STEP - the old instruction runs for N <= 20 and the new one from N = 21, at every hub phase, in every run` (L80).

### EF-315 · `RFBYTE`, `RFWORD`, `RFLONG` and `RFVAR` executed from hub RAM returned the buffer's bytes starting 8 bytes past the op's own address, at the op's width, in 3 of 3 fresh-cog runs — `CONFIRMED`
*KB:* `language/pasm2/rfbyte.yaml`; `language/pasm2/rfword.yaml`; `language/pasm2/rflong.yaml` (`:13`); `language/pasm2/rfvar.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml` (`:305`, `:353-354`); `architecture/fifo.yaml` (`:259`).
*Kind:* characterization
*Relation to the documents:* the served pages list these ops as not usable in hub execution; they ran, and this entry records what they returned. It neither tests nor contradicts "not usable".
*Applicability:* as the section note; `test-bv-04c-hub-fifo-ops` `.bin` 21,599 bytes SHA-256 `0275a5669fbe7d85901a6770bdb92d5023c569a96c1cf5d606a78d7532ad0320` (container file; the source is unchanged since `19258cef`), log `headless_261215-160309`, 2026-12-15 16:03.
*Coverage:* buffer E = `$0000_55E0` (2,612 bytes), op at E + 4, entered by `JMP` 400 clocks before a CT interrupt; the value equals the buffer's bytes at the op's address + j, j = 8 (E + 12), one match only (searched over all 2,609 start offsets): `RFBYTE` `$0000_00C1`, `RFWORD` `$0000_22C1`, `RFLONG` `$F546_22C1`, `RFVAR` `$0000_1141` (bytes `$C1 $22`, `$41 + ($22 << 7)`), identical in 3 of 3 runs; the destination's `$5A5A_5A5A` sentinel was overwritten. One entry address, one hub phase, one fresh-cog start. **not tested:** `RFVARS`; the WC/WZ forms; other entry addresses, phases or FIFO fill states.
*Controls:* value + leg (a cog `RDFAST #0` at E + 40, then the op): `$80`, `$8180`, `$8382_8180`, `$1060_8080`, each one match at E + 40; − leg (`RDFAST` at B): `$30`, `$3130`, `$3332_3130`, `$30`, none in the buffer; no byte of V, `$5A` or B in the buffer or templates; every run reached its hub mark and reported past the trace window.
*Support:* repeated (3 runs, one condition: stability, no added coverage); re-derived by two readers (`BV-04c.md` §3, §7.1; `BV-04c-second-read.md` §3).
*Verdicts:* execution completed · observation AT-j, j = 8 ×4 · conformance not applicable
*Status:* accepted
*How proven:* arm R (g2-10); log `headless_261215-160309` L57-L59, L65-L67, L73-L75, L81-L83 (verdicts L64, L72, L80, L88).
*Result:* `VERDICT g2-10 RFBYTE value: AT-j - the value equals the buffer's bytes at the op's own address + j, j = 8, in every run`, and the same for `RFWORD`, `RFLONG`, `RFVAR`.

### EF-316 · In the runs of EF-315 the instructions after the op did not all run: zone A trace 0 only (`RFBYTE`, `RFWORD`, `RFVAR`), or all traces but trace 1 (`RFLONG`) — `CONFIRMED`
*KB:* as EF-315: `language/pasm2/rfbyte.yaml`; `language/pasm2/rfword.yaml`; `language/pasm2/rflong.yaml`; `language/pasm2/rfvar.yaml`; `language/pasm2/concepts/cog_hub_execution.yaml`.
*Kind:* characterization (support for EF-315)
*Relation to the documents:* as EF-315. The mechanism is not measured: the masks fit "the op took bytes from the instruction stream" (`RFLONG`'s missing trace is exactly trace 1, whose bytes it returned), and the program does not rank that against another cause that also removes the traces. "Long-aligned" in the verdict text is the program counter (IRET1 mod 4), not the stream's alignment.
*Applicability:* as EF-315.
*Coverage:* zone A mask A, zone L mask L, IRET1 − E, in 3 of 3 runs: `RFBYTE` A `%00000001`, L 0, 740; `RFWORD` A `%00000001`, 740; `RFLONG` A `%11111101`, 740; `RFVAR` A `%00000001`, 740; all caught long-aligned in zone A's pad (mod 4 = 0), C = Z = 0; the NOP leg's own catch is E + 740. **not tested:** as EF-315.
*Controls:* + leg (`JMP D` to zone A trace 3: GAP, A `%11111000`, E + 728); unaligned + leg (trace 3 + 1 byte: NOT-LONG-ALIGNED, no trace ran); − leg (`NOP`: IN-ORDER, A `%11111111`, E + 740, no byte changed, canary intact, RF destination `$5A5A_5A5A`).
*Support:* repeated (3 runs, one condition); re-derived by two readers.
*Verdicts:* execution completed · observation GAP ×4 · conformance not applicable
*Status:* accepted
*How proven:* arm R; log `headless_261215-160309` (verdicts L63, L71, L79, L87); `BV-04c.md` §3, §7.2.
*Result:* `VERDICT g2-10 RFBYTE stream: GAP - caught long-aligned in zone A's pad; the zone A traces marked 0 did not run (A %00000001, L %00000000, IRET1 - E mod 4 = 0), in every run`; `RFLONG stream: GAP … (A %11111101 …)`.

### EF-317 · A blocking `RDFAST #0,S` executed from hub RAM, with S a second code zone in the buffer: the eight longs at S ran after the op while the program counter kept its linear course (the interrupt's PC read inside zone A's pad, E + 712) — `CONFIRMED`
*KB:* `language/pasm2/rdfast.yaml` (`:65`); `language/pasm2/concepts/cog_hub_execution.yaml` (`:305`, `:353-354`); `architecture/fifo.yaml` (`:259`).
*Kind:* characterization
*Relation to the documents:* the served pages list `RDFAST` as not usable in hub execution (`rdfast.yaml:65`: "hub execution cannot use RDFAST"); it ran, and this entry records what followed. It neither tests nor contradicts "not usable". FETCHED-FROM-S names two readings only; it does not say the FIFO was re-aimed, only that the executed longs came from S while the PC kept counting through zone A.
*Applicability:* as EF-315.
*Coverage:* S = E + 1284 (`$0000_5AE4`), in 3 of 3 runs: IRET1 `$0000_58A8` (E + 712, mod 4 = 0), A `%00000001` (zone A trace 0 only ran after the op), L `%11111111` (every zone L trace ran), traces clean. The catch is at E + 712 against E + 740 for the `NOP` leg: 28 bytes (7 longs) earlier for the same 400 clocks, consistent with the blocking `RDFAST` taking about 14 clocks more than a `NOP` (noted, not gated). **not tested:** a no-wait `RDFAST` (D[31] = 1); block counts other than 0; an S outside the buffer.
*Controls:* + leg (`JMP D` to S: MOVED-TO-S, A 0, L `%11111111`, E + 1984); − leg (`NOP`: IN-ORDER, E + 740); the unaligned-target leg held, so the stream reading is not gated off; every run reached its hub mark and reported.
*Support:* repeated (3 runs, one condition); re-derived by two readers.
*Verdicts:* execution completed · observation FETCHED-FROM-S · conformance not applicable
*Status:* accepted
*How proven:* arm D (g4-15); log `headless_261215-160309` L103-L109 (verdict L109); `BV-04c.md` §4, §7.3.
*Result:* `VERDICT g4-15 RDFAST stream: FETCHED-FROM-S - every zone L trace at S ran, and the cog was caught long-aligned in zone A's pad (each half read by a leg) (A %00000001, L %11111111, IRET1 - E mod 4 = 0), in every run` (L109).

### EF-318 · `WFBYTE`, `WFWORD` and `WFLONG` executed from hub RAM with no `WRFAST` in force changed no byte of the buffer or the canary by the time of the report, and the instructions after them ran in order — `CONFIRMED`
*KB:* `language/pasm2/wfbyte.yaml`; `language/pasm2/wfword.yaml`; `language/pasm2/wflong.yaml` (`:13`); `language/pasm2/concepts/cog_hub_execution.yaml` (`:305`).
*Kind:* characterization
*Relation to the documents:* the served pages list these ops as not usable in hub execution; they ran, and the entry records the absence of a write. Not separated from "a `WFxxxx` writes nothing unless a `WRFAST` is active": no hub run executed a `WRFAST`, and the rig has no leg that runs them from cog code after a read-mode `RDFAST`. Not excluded: a write outside the buffer and canary, or one that lands later than the report.
*Applicability:* as EF-315.
*Coverage:* V = `$2725_2321` (no byte of V in the 2,612-byte buffer, so a write of V anywhere in it would show); in 3 of 3 runs per op: A `%11111111`, L 0, IRET1 − E 740, bytes changed 0, canary (64 bytes) intact; the end path ran a blocking `RDFAST` and 40 clocks of settle before the comparison. **not tested:** `WFxxxx` from cog code with a read-mode FIFO; a write after the report.
*Controls:* + leg: from cog code after a `WRFAST #0` at E + 44, the three ops wrote V's low 1, 2 and 4 bytes at E + 44 (first at op + 40), found by the same comparison and end path (for `WFBYTE` and `WFWORD` the leg rests on the `RDFAST` committing a part-filled long, which no document states); every run reported past the traces.
*Support:* repeated (3 runs, one condition); re-derived by two readers.
*Verdicts:* execution completed · observation IN-ORDER; NO-CHANGE ×3 · conformance not applicable
*Status:* accepted
*How proven:* arm W (g2-18); log `headless_261215-160309` L110-L150 (verdicts L133, L134, L141, L142, L149, L150); `BV-04c.md` §5, §7.4.
*Result:* `VERDICT g2-18 WFBYTE write: NO-CHANGE - no byte of the buffer changed, in every run (not excluded: a write outside the buffer and canary, a write that lands later than the report)`, and the same for `WFWORD` and `WFLONG`.

### EF-319 · Crossing writes (`WRLONG` at X + 1, + 2, + 3; `WRWORD` at X + 3) by an unloaded writer were never read MIXED by a crossing `RDLONG`, a crossing `RDWORD` or a `SETQ #1` `RDLONG` of both longs, on 7 cog pairs, 2 runs, offsets −24..+24 and all CT phases, in 3 loads, while the same reads of two `WRLONG`s 9 clocks apart read MIXED in every pair: a split whose parts land 9 or more clocks apart is excluded — `CONFIRMED`
*KB:* `language/pasm2/wrlong.yaml`; `language/pasm2/wrword.yaml`; `language/pasm2/rdlong.yaml`; `language/pasm2/rdword.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `architecture/hub.yaml` (`:102`).
*Kind:* characterization · boundary-map
*Relation to the documents:* silent on a crossing write seen by another cog; `hub.yaml:102` says the hub's one-cog-at-a-time grant makes a single operation on one resource atomic, and this entry does not establish atomicity: a split whose parts land 1 to 8 clocks apart is not excluded (the reads take the two longs on consecutive clocks), as the verdict text says of adjacent-clock parts. Related to EF-186 (a crossing access costs one more clock). The loaded half of VO-J-063 (a FIFO pulled during the access) has no claim: the loaded variants were INCONCLUSIVE, inside the E7 window, or void, and are not filed.
*Applicability:* as the section note; `test-bv-05-multi-cog-hub`: Group A `.bin` 29,539 bytes SHA-256 `321c186f4874d4ac6fab5b558d6079a61707eaf8da407e98b384ead46fe8bab0` (rebuilt at `9b8c24a1`), log `headless_261215-160312`; re-run 2 `.bin` 30,439 bytes SHA-256 `5f0ad85fab507d7ad62a5359e46644de7b01197720cb29142c99810c6a43b9cd` (rebuilt at `f47e9e69`), log `headless_261215-181048`; re-run 3 `.bin` 34,491 bytes SHA-256 `8c5b93710e00558dd2b463a1f8cb0a290393e67c340c40778b3b0196c280a367` (container file), log `headless_261215-213802`.
*Coverage:* forms XL (crossing `RDLONG`), XW (crossing `RDWORD`), RB (`SETQ #1` `RDLONG` of L0 and L1); cases `WRLONG` at X + 1, + 2, + 3 and `WRWORD` at X + 3; X mod 32 = 0; offsets −24..+24 (the write at one place, the read swept), CT phases 0..7; MIXED reads per pair `0 0 0 0 0 0 0` in every form and case, OLD at −24 and NEW at +24 in every pair, phase and run. Reference (two `WRLONG`s, L0 then L1): L1 lands 9 clocks after L0 (printed `9..9`), MIXED 64 per pair (8 CT phases × 8 offsets) in every pair. Re-run 3 rows are identical to re-run 2's and to Group A's. **not tested:** splits with parts 1..8 clocks apart; X at another alignment; a loaded writer; more than one write instruction at a time.
*Controls:* + leg (bytes one by one, 16 clocks apart): MIXED in every pair (XL 172..220, XW 171..192, RB 188..236); − leg (aligned long and word): 0 MIXED, straddled; time lock: lateness 6..6, 0 trials outside 0..16 (the program's own).
*Support:* repeated (2 runs in each of 3 loads, identical rows); re-derived by two readers (`BV-05-rerun3.md` §2, §11.1; `BV-05-rerun3-second-read.md` §3, §5).
*Verdicts:* execution completed · observation NOT-SEEN-GAP-9+ (each of the 4 cases, all 3 forms) · conformance not applicable
*Status:* accepted
*How proven:* arm A; logs `headless_261215-160312` (verdicts L88-L91), `-181048` (L88-L91), `-213802` L50-L102 (L99-L102).
*Result:* `VERDICT VO-J-063 WRLONG at X + 1, all forms: NOT-SEEN-GAP-9+ - … adjacent-clock parts are unobservable here`, and the same for X + 2, X + 3 and `WRWORD` at X + 3.

### EF-320 · A `SETQ #63` `WRLONG` block is seen by another cog's single `RDLONG`s 8 clocks apart for longs 8 apart (D = 8m, m = 0..7) in 3 loads — `CONFIRMED`
*KB:* `language/pasm2/wrlong.yaml`; `language/pasm2/rdlong.yaml`; `language/pasm2/concepts/setq_block_ops.yaml` (`:202`); `architecture/hub.yaml` (`:129`).
*Kind:* characterization
*Relation to the documents:* agrees with "one long per clock" for a block write (`hub.yaml:129`, `setq_block_ops.yaml:202`) as seen from another cog, and with EF-144. "One clock per long" is the inference from D = 8 per 8 longs; the longs between were not measured.
*Applicability:* as EF-319.
*Coverage:* one cog pair (1,2); the measured longs are k = 3 + 8m, one slice; edges at CT phase 0 for m = 0..7: `10 18 26 34 42 50 58 66`, D = edge(m) − edge(0) = `0 8 16 24 32 40 48 56` (= 8m); no edge missing; "the same at every phase" is the program's gate, only phase 0 is printed. The m = 0 edge is 10 against 2 for a single write of the same long, not explained. **not tested:** block sizes other than 64; longs other than k = 3 + 8m; other cog pairs.
*Controls:* + leg (`WAITX 8m` after the stamp): edges `2 10 … 58`, D = 8m; − leg: edges `2` ×8, D = 0; time lock held.
*Support:* repeated (3 loads, line for line the same); re-derived by two readers.
*Verdicts:* execution completed · observation STAGGERED (D = 8m) · conformance not applicable
*Status:* accepted
*How proven:* arm W (g4-17); logs `headless_261215-160312` (verdict L173), `-181048` (L261), `-213802` L566-L575 (L575); `BV-05-rerun3.md` §5, §11.5.
*Result:* `VERDICT g4-17 block-write-visibility: STAGGERED - long k + 8 of the block became visible to the other cog 8 clocks after long k, at every m and phase (one clock per long)`.

### EF-321 · A `SETQ #63` `RDLONG` block takes another cog's single-long write 8 clocks apart for longs 8 apart (D = −8m, m = 0..7) in 3 loads — `CONFIRMED`
*KB:* `language/pasm2/rdlong.yaml`; `language/pasm2/wrlong.yaml`; `language/pasm2/concepts/setq_block_ops.yaml` (`:202`); `architecture/hub.yaml` (`:129`).
*Kind:* characterization
*Relation to the documents:* as EF-320 (consistent with one long per clock for a block read, with EF-144).
*Applicability:* as EF-319.
*Coverage:* edges at CT phase 0, m = 0..7: `−1 −9 −17 −25 −33 −41 −49 −57`, D = `0 −8 … −56` (= −8m); no edge missing; only phase 0 printed. The m = 0 edge is −1 against 2 for a single read, not explained. **not tested:** as EF-320.
*Controls:* + leg: edges `2 −6 … −54`, D = −8m; − leg: edges `2` ×8, D = 0.
*Support:* repeated (3 loads, line for line the same); re-derived by two readers.
*Verdicts:* execution completed · observation STAGGERED (D = −8m) · conformance not applicable
*Status:* accepted
*How proven:* arm R (g4-19); logs `headless_261215-160312` (verdict L183), `-181048` (L271), `-213802` L576-L585 (L585); `BV-05-rerun3.md` §6, §11.6.
*Result:* `VERDICT g4-19 block-read-mid-write: STAGGERED - long k + 8 of the block took the other cog's write 8 clocks after long k would, at every m and phase (one clock per long)`.

### EF-322 · Two cogs writing one long, on 7 cog pairs, 2 runs: the value of the write that ended later stays in 224 of 224 discriminating and 112 of 112 equal-start trials, and the later start wins none (3 loads) — `CONFIRMED`
*KB:* `language/pasm2/wrlong.yaml`; `architecture/hub.yaml` (`:102`).
*Kind:* characterization
*Relation to the documents:* silent. The premise that the order of the end stamps (a `GETCT` after the `WRLONG`) is the hub order is not excluded by any leg: EF-301's finding that a `LOCKTRY`'s end stamp follows the cog's hub slot supports it for `LOCKTRY`, and it is not shown for `WRLONG` here.
*Applicability:* as EF-319.
*Coverage:* per pair, both runs (136 trials × 2): discriminating `42 32 26 24 26 32 42` = 224, the later e stayed in all 224 and the later s in none; equal s 16 per pair = 112, the earlier e stayed 0; equal e 0; later in both did not stay 0; neither value whole 0; A + B stayed 272 in every pair. Cog 1 stays `184 168 152 136 120 104` of 272 against partners 2..7 and 88 of 272 as cog 2's partner in pair (2,1): not a fixed lower-id or higher-id priority. **not tested:** the premise above; writes other than one `WRLONG` per cog; cogs outside the 7 pairs.
*Controls:* + leg (writes 200 clocks apart); − leg (B writes Y + 32); time lock held.
*Support:* repeated (2 runs × 3 loads, identical); re-derived by two readers.
*Verdicts:* execution completed · observation SLOT-ORDER (later e stays) · conformance not applicable
*Status:* accepted
*How proven:* arm T (g4-18); logs `headless_261215-160312` (verdict L198), `-181048` (L286), `-213802` L586-L600 (L600); `BV-05-rerun3.md` §7, §11.7.
*Result:* `VERDICT g4-18 two-cogs-one-long: SLOT-ORDER - the value of the cog whose WRLONG ended later (e) stays, even when it started earlier; e's order as the hub order is a premise` (L600).

## 2026-12 from-Chip bench — streamer, smart-pin, counter, ADC, pad and capture programs (silicon, 2026-12-15 to 2026-12-16, VO-J-091 .. VO-J-168)

The common clause of the previous section (no pin instruction in the programs) does not apply from here: each entry in this section carries its own applicability line, naming its binary, log, pins and wire state. Source references: `L<n>` is the line n of the log the entry names (`campaigns/2026-12-from-chip-bench/bench/logs/headless_<stamp>.log`); the analysis files are under `campaigns/2026-12-from-chip-bench/analysis/` (`BV-NN.md` and `RERUN-4.md` the first reader, `-second-read.md` the second). Rev C P2 Edge (N = 1), 200 MHz, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless, RAM load, are common to all; the pins and wiring are not.

### EF-323 · An idle streamer (a one-rollover `XINIT` run out) started by `XZERO` at `$8000_0000`, `$4000_0000`, `$2000_0000` and `$1000_0000`, or by `XCONT` at `$8000_0000`, ran a command of the same count in the same number of clocks as an `XINIT` did (26 / 26 / 26, 26 / 26 / 26, 42 / 42 / 42 and 74 / 74 / 74 clocks, `XINIT` / `XZERO` / `XCONT`): the start is on the same clock to one clock, in 3 of 3 runs — `CONFIRMED`
*KB:* `language/pasm2/xinit.yaml`; `language/pasm2/xzero.yaml`; `language/pasm2/xcont.yaml`; `architecture/streamer/nco-timing.yaml`.
*Kind:* characterization
*Relation to the documents:* the served pages say `XZERO` and `XCONT` buffer a command to start on the final rollover of the current command, and `xcont.yaml` notes that a command whose predecessor has already run down to 0 proceeds at once. This result agrees for an idle streamer: neither form waited, at the four rates. No other document statement is tested. No served-line class search has been made for this entry.
*Applicability:* `test-bv-06-streamer-events` Group A `.bin` 36,959 bytes SHA-256 `f36f650d3c3dfc55c1ec947c85ae2487fbb74e091c4d87bef7ca1ae91072e35d` (the container file `campaigns/2026-12-from-chip-bench/bench/build/test-bv-06-streamer-events.bin`; its size equals `bench/run-summary.md` for the 16:02 build and it is byte-identical to a rebuild of source commit `19258cef2` with `pnut-ts` v1.55.13 `-d`), log `headless_261215-160333`, 2026-12-15 16:03. No pin driven (no streamer command here drives a pin or the DAC), no wire. Rev C P2 Edge, one board (N = 1), 200 MHz, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load. Rev C and N = 1 are operator facts; the log prints only `Prop_Ver G`.
*Coverage:* arm S, rows L41-L45: `dt` is the clocks from a `GETCT` before the command to the `GETCT` after its `WAITXFI`. `XZERO` less `XINIT` is 0 at all four rates (counts 16, 8, 8, 8); `XCONT` less `XINIT` is 0 at `$8000_0000`, and 0, 0, 0 at the three slower rates, which the program prints as a sub-reading (start and phase not told apart; the next entry separates them). Count 16 less count 8 at `$8000_0000` reads 8 (sub-reading, a value). **not tested:** `XCONT` at the slower rates as a verdict, an idle streamer reached by `XSTOP`, other modes and counts, the absolute start clock (only differences from `XINIT`'s are read), starts that differ by 2 or more clocks and cancel, a delay common to all three forms.
*Controls:* each form read with a twin (`WAITX #1` for `WAITX #0` before the command) and a release twin (`WAITX #1` before the `WAITXFI`): steps 1 / 0 on all twelve cells (L42-L45, L51); + leg (the `XINIT` twin ends later: a start one clock later is seen) held; − leg (`XINIT` 16 with data `$FFFF_FFFF` ends on `XINIT`'s clock: 26 = 26) held; control (every one-rollover `XINIT` ran out on XFI) held; D2: `XINIT` of count 1 took 16 clocks and every row's `XINIT` took more. Log whole: `--- end of report: 144 lines above ---` (L165), 144 counted, no `[CUT]`, no `*` in any row, `=== END ===` L166.
*Support:* single load, 3 fresh-cog runs per row, which share one condition (stability under one condition, §1.5.5); re-derived by a first and an independent second reader, verdicts agree.
*Verdicts:* execution completed · observation SAME-START for `XZERO` at four rates and for `XCONT` at `$8000_0000` · conformance not applicable
*Status:* accepted
*How proven:* arm S of the test program (answers VO-J-129); `BV-06.md` §2, §9.1; `BV-06-second-read.md` §1; log `headless_261215-160333`, L38-L57 (verdicts L52-L56).
*Result:* `VERDICT g1-idle-start XZERO less XINIT: rate $8000_0000 SAME-START` (L52) and the same at `$4000_0000`, `$2000_0000`, `$1000_0000` (L53-L55); `VERDICT g1-idle-start XCONT less XINIT at $8000_0000: SAME-START` (L56); `rate $1000_0000, count 8: dt XINIT, XZERO, XCONT 74 74 74` (L45).

### EF-324 · After a 61-rollover `XINIT` at `$6000_0000`, an idle `XCONT` ended 8 clocks sooner than an idle `XZERO` when a `SETXFRQ $0800_0000` was given while idle (4 rollovers, idle gaps 0, 1, 2, 3 and 100) and 1 clock sooner with no `SETXFRQ` (16 rollovers, gap 0); after a prior at `$4000_0000` the two ended together — `CONFIRMED`
*KB:* `language/pasm2/xcont.yaml`; `language/pasm2/xzero.yaml`; `language/pasm2/setxfrq.yaml`; `architecture/streamer/nco-timing.yaml`.
*Kind:* characterization
*Relation to the documents:* consistent with `xcont.yaml` ("continues the NCO phase accumulator"). The served pages do not say whether the leftover phase survives an idle gap or a `SETXFRQ` given while idle; this result shows it survived a gap of up to 100 `WAITX` clocks and a `SETXFRQ`. No served-line class search has been made for this entry.
*Applicability:* as EF-323, arm P (log `headless_261215-160333`, L58-L83).
*Coverage:* prior A is `XINIT` 61 at `$6000_0000`, prior B is `XINIT` 61 at `$4000_0000`. After A, with `SETXFRQ $0800_0000` while idle: `XZERO` 74, `XCONT` 66 at each of the five gaps (−8); with no `SETXFRQ`, gap 0, count 16: 32 and 31 (−1); with a `SETXFRQ` of the prior's own rate, gap 0: 32 and 31. After B: 74 and 74 at every gap (0, a sub-reading). `XZERO` after A equals `XZERO` after B (74 = 74) at all five gaps. The start-clock controls (`SETXFRQ $8000_0000` after A, and a prior at `$8000_0000` with no `SETXFRQ`) read 26 and 26 at every gap. The readings carry the sign and the clock difference, **not the leftover's value**: −8 and −1 equal the values the program's own header model gives for a kept `$4000_0000`, which is the program's derivation and not a source, and no weight is put on it. **not tested:** other priors and rates, a `SETQ` rate given to an idle `XCONT`, an idle streamer reached by `XSTOP`, a leftover too small to move a 4-rollover command, the start-clock controls at rates other than `$8000_0000`.
*Controls:* + leg (buffered behind A with `SETQ $0800_0000`: `XCONT` and `XZERO` end on different clocks, 154 and 146) held; − leg (`XZERO` after A and after B end on the same clock at every gap) held; control (every prior ran out on XFI) held; start-clock controls dT and dTN 0 at every gap, every step 1 / 0 (L78-L79); log whole (as EF-323).
*Support:* single load, 3 fresh-cog runs per row, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation KEEPS-PHASE · conformance not applicable
*Status:* accepted
*How proven:* arm P (answers VO-J-129); `BV-06.md` §3, §9.2; `BV-06-second-read.md` §2; log L58-L83 (verdict L81).
*Result:* `VERDICT g1-idle-phase: KEEPS-PHASE - an idle XCONT after A came sooner than XZERO, after a SETXFRQ while idle at every gap (0, 1, 2, 3, 100) and with none at gap 0, every run; its start clock is XZERO's at $8000_0000` (L81); `XCONT less XZERO after A, SETXFRQ while idle, per gap: -8 -8 -8 -8 -8; with no SETXFRQ while idle, at gap 0: -1` (L80).

### EF-325 · `SETXFRQ $8000_0000` given 16 to 48 clocks into an 8-rollover command at `$0400_0000` ended the command sooner than the same command left alone at every one of 33 offsets (dt 38 to 70 clocks against 266, a difference of −228 to −196); a `SETXFRQ` of the unchanged rate `$0400_0000` at the same offsets gave a difference of 0 at all 33 — `CONFIRMED`
*KB:* `language/pasm2/setxfrq.yaml`; `language/pasm2/xinit.yaml`; `architecture/streamer/nco-timing.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement about a `SETXFRQ` given while a command runs is tested; `setxfrq.yaml` says the instruction sets the NCO frequency. No served-line class search has been made for this entry.
*Applicability:* as EF-323, arm F (log `headless_261215-160333`, L84-L108).
*Coverage:* `XINIT` 8 at `$0400_0000` (1/32), then at w = 16..48 either `SETXFRQ $8000_0000` (arm) or `WAITX #0` (reference). Reference dt 266 at every w; arm dt 38, 39, … 70, one more per w; the latest `SETXFRQ` stamp was 58 clocks after the `GETCT`, before the reference's XFI at 266. **When the XFI came is bounded, not measured:** arm dt less its stamp is 12 at all 33 w (the program marks 11 or less as the `WAITXFI` floor), and the arm's release step is 1 at all 33 w (an XFI already set when the `WAITXFI` was entered), so the XFI was set no later than about ten clocks after the stamp. **Narrower (second read):** the values do not separate "the remaining rollovers ran at the new rate" from "the command was ended by the `SETXFRQ`"; the early end is attributable to the new rate, the mechanism is not. The command's end did not step by a rollover of the old rate over w = 16..48, which is printed and not explained. **not tested:** a change to an intermediate rate, other counts, rates and offsets.
*Controls:* + leg (`SETXFRQ $8000_0000` before the `XINIT`: dt 38 against 266) held; − leg (`SETXFRQ $0400_0000`, the rate in force, before the `XINIT`: 266, difference 0) held; control (the reference ends on 266 at every w; twin step 1 and release step 0 at all 33 w) held; the unchanged-rate row reads 0 at all 33 w (a qualification, printed and not a gate); log whole (as EF-323).
*Support:* single load, 3 fresh-cog runs per row, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation MID-COMMAND (class; mechanism not separated) · conformance not applicable
*Status:* accepted
*How proven:* arm F (answers VO-J-130); `BV-06.md` §4, §8.1, §9.3; `BV-06-second-read.md` §3; log L84-L108 (verdict L106, qualification L107-L108).
*Result:* `reference dt, w = 16..48: 266 …` (L86); `arm dt, w = 16..48: 38 39 40 … 70` (L87); `VERDICT g1-setxfrq-mid: MID-COMMAND - a SETXFRQ $8000_0000 at every w = 16..48 ended the running 1/32 command sooner than the reference, every run: the rate changed in the command` (L106); `w = 16..48: 0 0 0 … 0` (L108).

### EF-326 · `POLLXMT`, `JXMT` and `POLLXRO` swept one clock at a time across the event they poll (32 offsets: k = 14..45 for the two XMT polls, k = 106..137 for `POLLXRO`): at every offset exactly one of the two polls read the event, with a single change from "kept for the second poll" to "consumed by the first" (14 and 18 offsets, 14 and 18, 17 and 15), in 3 of 3 runs — `CONFIRMED`
*KB:* `language/pasm2/pollxmt.yaml`; `language/pasm2/jxmt.yaml`; `language/pasm2/pollxro.yaml`.
*Kind:* characterization
*Relation to the documents:* the program's legs rest on EF-195 and EF-196 (XMT) and EF-149 (XRO) and on the Silicon Doc's poll-and-clear text (`silicon-doc-text.txt:2176`, `:2186-2190`); the sweep itself is not a document statement. No served-line class search has been made for this entry.
*Applicability:* as EF-323, arm X (log `headless_261215-160333`, L109-L131).
*Coverage:* XMT: `XINIT` 32 at `$8000_0000` with `XCONT` 1024 buffered, second poll 28 clocks after the first (30 after a taken `JXMT`); XRO: `XINIT` 4 at `$0100_0000`, second poll 64 clocks after. Sweep strings: `POLLXMT` and `JXMT` K × 14 then C × 18 (k = 14..45; the change is between k = 27 and 28); `POLLXRO` K × 17 then C × 15 (k = 106..137; between 122 and 123); no L, no T, no `*`. The first poll's start ran 37 or 38 clocks (XMT) and 132 or 133 clocks (XRO) after the first `GETCT` at the change. **not tested:** the event's own clock, whether the poll's sampling clock is its clearing clock, other counts, rates and spacings of the two polls, `WAITXMT`, `JNXMT`, the keep-full `XCONT` loop.
*Controls:* + leg (the first poll well before the event reads (0, 1), the flag stays set for the second) and − leg ((1, 0)) held in all three variants; control (the stamp before the first poll steps exactly 1 per k, 22..53 and 114..145, and every row's commands ran out on XFI) held; D2 (both a KEPT and a CONSUMED offset, one change, KEPT to CONSUMED) held; log whole (as EF-323).
*Support:* single load, 3 fresh-cog runs per row, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation NONE-LOST for `POLLXMT`, `JXMT`, `POLLXRO` · conformance not applicable
*Status:* accepted
*How proven:* arm X (answers VO-J-131); `BV-06.md` §5, §9.4; `BV-06-second-read.md` §4; log L109-L131 (verdicts L117, L124, L131).
*Result:* `VERDICT g1-pollxmt-next-clock: POLLXMT: NONE-LOST - at every offset, one clock apart across the event, exactly one of the two polls read it, in every run` (L117); the same for `JXMT` (L124) and `POLLXRO` (L131).

### EF-327 · `XSTOP` of a running 1000-rollover command left XFI set at a read 26 clocks later (the command's own XFI was due at clock 1008) and no further XRO at the read after it (x2 = 0, where the same command without `XSTOP` read x2 = 1); `XSTOP` of an idle streamer read XFI clear — `CONFIRMED`
*KB:* `language/pasm2/xstop.yaml`; `language/pasm2/pollxfi.yaml`; `language/pasm2/xinit.yaml`.
*Kind:* characterization
*Relation to the documents:* `xstop.yaml` gives `XSTOP` as an alias for `XINIT #0,#0`; this result shows the stop sets XFI for a running command and not for an idle streamer. No other document statement is tested. No served-line class search has been made for this entry.
*Applicability:* as EF-323, arm Z part Z1 (log `headless_261215-160333`, L132-L144).
*Coverage:* rows `a0 x0 a1 x1 x2`: arm (`XINIT` 1000 then `XSTOP`) `0 1 1 1 0`; + leg (`XINIT` 64, no `XSTOP`) `0 1 1 1 0`; − leg (`XINIT` 1000, no `XSTOP`) `0 1 0 1 1`; `XSTOP` on the idle streamer `0 0 0 0 0` (a printed value; no D2 shows an XFI would have been visible there). **not tested:** an XFI raised later than the a1 read (26 clocks after the `XSTOP`), `XSTOP` over a buffered pair, other counts.
*Controls:* + leg (a1 = 1) and − leg (a1 = 0) held; control: `XINIT` 64 alone reached its XFI at 72, before the + leg's a1 stamp at 88, and the − leg's XFI at 1008, after its stamp at 88; D2: a0 = 0 and x0 = 1 in every run (the command was running and had rolled over just before the `XSTOP`); log whole (as EF-323).
*Support:* single load, 3 fresh-cog runs, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation RAISES-XFI (and NO-XRO-AFTER as a sub-reading) · conformance not applicable
*Status:* accepted
*How proven:* arm Z part Z1 (answers VO-J-132); `BV-06.md` §6, §9.5; `BV-06-second-read.md` §5; log L134-L144 (verdict L143, sub-reading L144).
*Result:* `Z1 arm, XINIT 1000 then XSTOP: a0 x0 a1 x1 x2 0 1 1 1 0` (L134); `Z1 - leg, XINIT 1000, no XSTOP: a0 x0 a1 x1 x2 0 1 0 1 1` (L136); `VERDICT g3-21 Z1 XSTOP of a running command: RAISES-XFI - XFI read set after the XSTOP, which clears it as an XINIT, every run` (L143).

### EF-328 · An `XINIT` 64 given while an `XCONT` 64 was buffered behind a running 1000-rollover `XINIT` left XMT set at a read 44 clocks later (m0 = 0 before it); a lone `XINIT` 64 from idle left it clear — `CONFIRMED`
*KB:* `language/pasm2/xinit.yaml`; `language/pasm2/xcont.yaml`; `language/pasm2/pollxmt.yaml`.
*Kind:* characterization
*Relation to the documents:* related to EF-196 (XMT set when a queued `XCONT` takes over) and EF-195 (queueing alone sets nothing); this entry adds the `XINIT` given over a buffered command. No document statement is tested. No served-line class search has been made for this entry.
*Applicability:* as EF-323, arm Z part Z2 (log `headless_261215-160333`, L145-L154).
*Coverage:* rows `m0 m1 dt`: arm (`XINIT` 1000, `XCONT` 64 buffered, then `XINIT` 64) `0 1 72`; + leg (`XINIT` 40, `XCONT` 64 buffered, no second `XINIT`) `0 1 80`; − leg (`XINIT` 1000, `XCONT` buffered, no second `XINIT`) `0 0 1040`; reference (a lone `XINIT` 64 from idle) `0 0 72`. **The buffered `XCONT`'s fate was not read:** the arm's dt less the lone `XINIT` 64's is 0 (a printed value; no D2 shows a run of the buffered command would be seen there), so it is not read as an absence. **not tested:** an XMT raised later than the read (about 44 clocks after the second `XINIT`), other counts and times.
*Controls:* + leg (m1 = 1) and − leg (m0 = m1 = 0, dt 1040 above the 80 control) held; control (every Z2 row ran out on XFI within the limit, 1000 + 64 rollovers outlast 40 + 64) held; D2: the arm's m0 = 0 in every run; log whole (as EF-323).
*Support:* single load, 3 fresh-cog runs, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation RAISES-XMT · conformance not applicable
*Status:* accepted
*How proven:* arm Z part Z2 (answers VO-J-132); `BV-06.md` §6, §9.6; `BV-06-second-read.md` §5; log L145-L154 (verdict L153).
*Result:* `Z2 arm, XINIT 1000, XCONT 64 buffered, then XINIT 64: m0 m1 dt 0 1 72` (L145); `Z2 reference, a lone XINIT 64 from idle (m0 not read): m0 m1 dt 0 0 72` (L148); `VERDICT g3-21 Z2 XINIT while a command is buffered: RAISES-XMT - XMT read set after an XINIT given while a command was buffered, every run` (L153).

### EF-329 · The 16 rollovers between a 16-rollover and a 32-rollover command took 16 clocks at `SETXFRQ $8000_0001` (as at `$8000_0000`), 21 clocks at `$A000_0000` and 32 clocks at `$C000_0000`; at `$FFFF_FFFF` no XFI came within the 20,000-clock limit — `CONFIRMED`
*KB:* `language/pasm2/setxfrq.yaml`; `architecture/streamer/nco-timing.yaml`.
*Kind:* characterization · boundary-map
*Relation to the documents:* silent for these values. The Silicon Doc's multiplier text (`silicon-doc-text.txt:1294-1303`) lists values up to `$8000_0000` only, and the served `setxfrq.yaml` gives a multiplier of D / `$8000_0000`; no document names the behaviour above `$8000_0000`, and the program names no expected class for these four values. No served-line class search has been made for this entry.
*Applicability:* as EF-323, arm Z part Z3 (log `headless_261215-160333`, L155-L164).
*Coverage:* D = dt(32 rollovers) − dt(16): `$8000_0000` 26 and 42, D 16; `$4000_0000` 42 and 74, D 32 (the + leg); `$8000_0001` 26 and 42, D 16; `$A000_0000` 31 and 52, D 21; `$C000_0000` 41 and 73, D 32; `$FFFF_FFFF` `19967!` and `19967!` (a wait at its limit in every run; D printed `0!`, not a reading). Steps 1 / 0 on every row that did not time out. `$C000_0000` giving the same D as `$4000_0000` is printed and not explained. **not tested:** other values above `$8000_0000`, more than 32 rollovers.
*Controls:* + leg (D at `$4000_0000` 32 > 16) held; − leg (`$8000_0000` with data `$FFFF_FFFF`, D 16) held; control (the `$8000_0000` and `$4000_0000` rows ran out on XFI within the limit, 32 rollovers outlast 16) held; log whole (as EF-323).
*Support:* single load, 3 fresh-cog runs, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation SAME-RATE (`$8000_0001`), SLOWER (`$A000_0000`, `$C000_0000`), NO-XFI-IN-WINDOW (`$FFFF_FFFF`) · conformance not applicable
*Status:* accepted
*How proven:* arm Z part Z3 (answers VO-J-132); `BV-06.md` §6, §9.7; `BV-06-second-read.md` §5; log L155-L164 (verdicts L161-L164).
*Result:* `Z3 dt for 16 and 32 rollovers, and D = their difference: $8000_0000 26 42 D 16; $4000_0000 42 74 D 32; $8000_0001 26 42 D 16; $A000_0000 31 52 D 21; $C000_0000 41 73 D 32; $FFFF_FFFF 19967! 19967! D 0!;` (L155); `VERDICT g3-21 Z3: SETXFRQ $A000_0000: SLOWER (16 rollovers in 21 clocks against 16)` (L162); `VERDICT g3-21 Z3: SETXFRQ $FFFF_FFFF: NO-XFI-IN-WINDOW (a wait reached its limit, LIM clocks, in every run)` (L164).

### EF-330 · In pulse/cycle output (`%00100`) with X = `$0002_0003` (base period 3, compare 2) and Y = 8 on P4, each three-clock base period is high on its first clock and low on the other two (1-0-0), eight periods, in 10 of 10 fresh-cog runs — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml` (`:27`, `:84`, `:90`).
*Kind:* conformance · characterization
*Relation to the documents:* **contradicts** the served page at `smart-pin-00100-pulse-cycle-output.yaml:27`, `:84` and `:90`, which give the pattern "0-0-1" for X = `$0002_0003` (F-737). It agrees with the Silicon Doc's counting rule (`silicon-doc-text.txt:3972`, `:3974`) and contradicts its worked example "0-0-1 (repeat)" (`silicon-doc-text.txt:3980`). It answers E-097 and G-051 for this X only.
*Applicability:* `test-bv-07-pulse-order` Group A `.bin` 16,819 bytes SHA-256 `2099fd515e9111ab0924949edd8c7441334476487e963646cf8aaef61e2fec9d` (the container file `bench/build/test-bv-07-pulse-order.bin`; its size equals `run-summary.md` for the 16:02 build and it is byte-identical to a rebuild of source commit `19258cef2` with `pnut-ts` v1.55.13 `-d`), log `headless_261215-160335`, 2026-12-15 16:03. Pins P4 (the pulse pin) and P5 (reads P4 through its relative −1 A input), nothing attached, no wire on any pin used. Rev C P2 Edge, one board (N = 1), 200 MHz, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load.
*Coverage:* 10 fresh-cog runs, each a 256-sample streamer capture (lane 0 = P4's IN, lane 1 = P5 = P4's pad); the ARM pad ones are at samples 105, 108, 111, 114, 117, 120, 123 and 126 in every run, the frame is samples 105..128, the eight periods read `100` each, no pad 1 from sample 129 on or before 105. D (flag rise less last pad 1, less the flag-to-pad lag) is 3, which RULE needs and EXAMPLE (1) would not give. Two routes reach the same reading: through the flag lane and the run's own reference train, and pad lane against pad lane (the ARM train's first 1 is at sample 105, the same sample as the always-high reference train's first 1). **One combination is not excluded by any control and has no evidence:** an EXAMPLE chip whose ARM train started 2 clocks earlier than the reference's, together with a flag marking the last pad fall instead of the counter's end; the re-run that would exclude it (X = `$0001_0003`) was not made. **Scope:** one X, one Y (not VO-J-091's Y = 1,000, which the design replaced), one WYPIN phase against the base counter; nothing about other compare values or base periods. **not tested:** X with compare 1 or more, other base periods, a WYPIN at other phases.
*Controls:* K0 to K9 held (`failed controls: 0`, L166): every capture ran out; plain-pin edges 1 / 1 and equal samples; a DRVH k clocks later moves both lanes' edge by exactly k (103..110); a 1:1 NCO alternates one sample; the reference train holds 24 ones; the reference's flag-to-pad lag is −5 in every run and the ARM end equals the reference's fall (129); the words equal their hand-decoded constants (L42). Log whole: `--- end of report: 160 lines above ---` (L181), 160 counted, no `[CUT]`, `=== END ===` L182.
*Support:* 10 runs of one condition, all identical (stability, not coverage, §1.5.5); the report of the pilot run of 2026-12-02 (same source) equals this run's first 161 lines byte for byte, which adds no independence; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation READING-RULE, RULE in 10 of 10 runs (EXAMPLE 0, NEITHER 0) · conformance agrees with the rule (`:3972`, `:3974`), disagrees with the example (`:3980`)
*Status:* accepted
*How proven:* arm A of the test program (answers VO-J-091; the design ran Y = 8 and 10 fresh-cog runs with a flag anchor); `BV-07.md` §1 to §3, §7.1; `BV-07-second-read.md` §2, §3; log `headless_261215-160335`, report L21-L180 (per-run lines L169-L178, count L179, verdict L180).
*Result:* `VERDICT VO-J-091: READING-RULE - with X = $0002_0003 each base period reads 1-0-0, high on its first clock (the rule, silicon-doc-text.txt:3972, :3974)` (L180); `RULE 10 ; EXAMPLE 0 ; NEITHER 0` (L179).

### EF-331 · In pulse/cycle output with X = `$0000_0003` (compare 0) on P4, Y = 8 held the pad high for 24 clocks and Y = 9 for 27, from the same start sample (105): whole base periods from a period boundary, at this WYPIN phase — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml`.
*Kind:* characterization (a by-product of the controls of EF-330)
*Relation to the documents:* no document statement is tested. No served-line class search has been made for this entry.
*Applicability:* as EF-330 (controls K4 and K7, REF and REF9 trains).
*Coverage:* REF (Y = 8): pad rise 105, fall 129, 24 ones, 2 pad edges; REF9 (Y = 9): pad rise 105, fall 132, 27 ones; in all 10 runs, windows printed over samples 72..167. The train starts at a period boundary at this one WYPIN phase. Low weight: the arm was built as a control for EF-330 and not as a question of its own. **not tested:** other WYPIN phases, other Y, other compare values.
*Controls:* as EF-330 (K4 allows 24 to 27 ones and 24 was read; K7 reads 27); log whole.
*Support:* 10 runs of one condition, identical; re-derived by two readers.
*Verdicts:* execution completed · observation 24 and 27 high clocks · conformance not applicable
*Status:* accepted
*How proven:* `BV-07.md` §2 (K4, K7), §7.2; `BV-07-second-read.md` §1; log `headless_261215-160335`, REF and REF9 lines of the report.
*Result:* K4: one pad run 105..128, 24 ones; K7: 27 ones, fall 132 = 129 + 3 (printed in the K4 and K7 control lines of the report; `failed controls: 0`, L166).

### EF-332 · In pulse/cycle output the IN flag of P4 rose 5 samples before the pad fell at the end of the train (the flag at sample 124 and the pad's fall at 129 for 8 periods; 127 and 132 for 9 periods), in 10 of 10 runs; a plain pin's own IN and its pad edged on the same sample — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested. No served-line class search has been made for this entry.
*Applicability:* as EF-330 (controls K1, K2, K5, K7, K8).
*Coverage:* the lag L = flag rise − pad fall is −5 in the reference train (8 periods) and in the 9-period train, and the ARM train's flag rise (124) equals the reference's (K8: the flag does not move with X[31..16]). **Low weight, and narrower (second read):** this is the flag lane's and the pad lane's path delay on this rig, measured against the reference train's end; it is not an absolute statement about the flag and not a property of the mode until the pad path's own share is separated. Whether the 5-sample lead belongs to the reference train alone was not checked. **not tested:** other modes (EF-335 reads other modes), other X.
*Controls:* K1 and K2 (plain pin: pad and flag edge at the same sample, 103..110) held; K5 (L = −5 identical in all 10 runs) held; K7 (9 periods give L = −5 again, flag moving +3 with Y + 1) held; K8 held; log whole.
*Support:* 10 runs of one condition, identical; re-derived by two readers.
*Verdicts:* execution completed · observation L = −5 · conformance not applicable
*Status:* accepted
*How proven:* `BV-07.md` §2 (K5, K7), §3, §7.3; `BV-07-second-read.md` §1, §4.3; log `headless_261215-160335`, report L21-L180.
*Result:* L = flag rise − pad fall = 124 − 129 = −5 (8 periods) and 127 − 132 = −5 (9 periods) in every run (K5 and K7 control lines; `failed controls: 0`, L166).

### EF-333 · A pulse/cycle (`%00100`) or transition (`%00101`) pin (X = 3, 4, 5, 7, 12; Y = 1) started by `DIRH` at rel 64 begins its train on the grid rel = 65 + nX, in both modes alike; a `WYPIN` at rel 128 + o (o = 0 .. 2X − 1) starts it at the first grid point after the `WYPIN`, 1 to X clocks later: SYNCED in 10 of 10 rows, 3 of 3 runs each — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml`; `architecture/smart-pins/smart-pin-00101-transition-output.yaml`.
*Kind:* characterization
*Relation to the documents:* transition: agrees with the Silicon Doc's free-running base-period grid (`silicon-doc-text.txt:3991`, `:3993`, as the program's verdict text states). Pulse/cycle: `:3972` is silent on a counter that runs from the end of reset; this result shows the same grid. No served-line class search has been made for this entry.
*Applicability:* `test-bv-08-output-mode-timing` re-run 3 `.bin` 38,379 bytes SHA-256 `47b9762fb3a5c2227296d08a758c7ea13ab8c2b93af86417f375730c125dddeb` (the container file `bench/build/test-bv-08-output-mode-timing.bin`; its size equals `run-summary.md` for the 21:37 build and it is byte-identical to a rebuild of source commit `61058d90` with `pnut-ts` v1.55.13 `-d`), log `headless_261215-213844`, 2026-12-15 21:38. Pins P4 to P7 only (the printed PINS line, L23), nothing attached, the P0 to P2 wire reaches no pin used. Rev C P2 Edge, one board (N = 1), 200 MHz, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load.
*Coverage:* arm W, rows L67-L103. `DIRH` (a `DRVL`) at rel 64, `WYPIN` Y = 1 at rel 128 + o; R(o) is the rel of the pad's first rise. Pulse and transition give the same R lists: X 3 `131 131 131 134 134 134`; X 4 `129 133 133 133 133 137 137 137`; X 5 `130 130 135 135 135 135 135 140 140 140`; X 7 `135` × 7 then `142` × 7; X 12 `137` × 9, `149` × 12, `161` × 3. R(o + X) = R(o) + X, R never falls, every R is on one residue mod X, and (R(0) − 64) mod X is 1 at every X. The Y = 0 rows (X = 12, o = 0) have no pad or IN edge; the D2 rows (Y = 1) rose at 137. The lead (1 to X) carries the `WYPIN`'s frame against `DRVH`'s, which is not measured. **not tested:** the base period 100 of VO-J-096's own text, a `WYPIN` during a running train, pulse with X[31..16] > 0, Y above 1.
*Controls:* arm K held (a `DRVH` at marker + 64 + d reads rel 64 + d on lanes 0 and 1 for d = 0..3, marker at sample 39, the release row one sample later, direct reads after the capture `111`); twin and release-twin steps 1 / 0 on every row; + leg and − leg held (L90, L91). The hub overwrite that stopped the re-run 2 run (`headless_261215-181109`) did not recur: the pointer, capBuf and hub dumps (L25-L28, L45-L53, L215-L218) are clean; this run does not say which co-change of the engine edit cured it, and no claim is made about it. Log whole: `--- end of report: 199 lines above ---` (L220), 199 counted, no `[CUT]`, `ENGINE HANG` or `RIG FAIL`, `=== END ===` L221; coverage 798 of 798 rows, 2,394 engine runs.
*Support:* single load, 3 fresh-cog runs per row, all agreeing, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation SYNCED for pulse and transition at every X · conformance agrees with `:3991` for transition
*Status:* accepted
*How proven:* arm W (answers VO-J-096, with the base period 100 not run); `BV-08-rerun3.md` §4, §16.1; `BV-08-rerun3-second-read.md` §3 (W), §5; log `headless_261215-213844`, L67-L103 (verdicts L94-L103).
*Result:* `VERDICT VO-J-096 / g1 W pulse X=3: SYNCED - the train starts on a grid of the base period that the WYPIN does not move` (L94) through `X=12` (L98); `VERDICT VO-J-096 / g1 W transition X=3: SYNCED - the train starts on the free-running base-period grid (agrees with SD:3991, :3993)` (L99) through `X=12` (L103).

### EF-334 · In NCO frequency (`%00110`) at base periods 1, 2, 4 and 16, the pad's first rise is at rel 65, one clock after `DIRH`, whether the pin was set up with phase `$7FFF` (one add sets Z[31]) or with phase `$8000` written in reset (Z[31] already set) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested. No served-line class search has been made for this entry.
*Applicability:* as EF-333, arm N (log `headless_261215-213844`, L105-L118).
*Coverage:* for X = 1, 2, 4, 16: N7 (phase `$7FFF`, Y `$0001_0000`) R = 65; N8 (phase `$8000`, Y 1) R = 65, its pad low at sample 0; N0 (phase 0) no pad edge; no IN in any row. a(X) = R(N7) − 64 = 1 at every X. **Narrower (second read):** the program's class WAITS-FOR-ADD is filed, but the first add is also the earliest clock any pad edge appears in the whole program (arm W's smallest lead is also 1), so the arm could not have printed BEFORE-ADD at these X. It excludes "the pad shows Z[31] at `DIRH`'s own clock" and does not separate "the pad waits for the first add" from "the pad is a register one clock behind `DIRH`". **not tested:** a first add later than the end of reset.
*Controls:* + leg (N7 rises at every X) and − leg (N0 has no edge; D2: N7 rose) held; steps 1 / 0 on both triples; arm K held; log whole (as EF-333).
*Support:* single load, 3 fresh-cog runs per row, all agreeing, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation WAITS-FOR-ADD (class), narrowed as above · conformance not applicable
*Status:* accepted
*How proven:* arm N (answers VO-J-133); `BV-08-rerun3.md` §5, §16.2; `BV-08-rerun3-second-read.md` §3 (N), §5; log L105-L118 (verdicts L115-L118).
*Result:* `VERDICT g2 20 N X=1: WAITS-FOR-ADD - the pad shows Z[31] only from the first add` (L115) and the same for X = 2, 4, 16 (L116-L118).

### EF-335 · The IN flag of a pulse/cycle, transition or sawtooth pin first rises 5 clocks before the pad edge that P5 reads (pulse/cycle 132 and 137, transition 128 and 133, sawtooth 140 and 145 for `WYPIN` at 132 and at 140), and that of an NCO frequency pin 1 clock before (136 and 137); a filtered reader adds 3 clocks in every set — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml`; `architecture/smart-pins/smart-pin-00101-transition-output.yaml`; `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`; `architecture/smart-pins/smart-pin-01001-pwm-sawtooth.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested. Related to EF-267 (a filt0 lane delayed N + 1 clocks, here 3; EF-095's value). No served-line class search has been made for this entry.
*Applicability:* as EF-333, arm I (log `headless_261215-213844`, L120-L136).
*Coverage:* F is the rel of IN's first rise (the capture's lane 0), P the paired pad edge on P5; lag = P − F: pulse/cycle 5, transition 5, NCO frequency 1, sawtooth 5 and 5. The filtered row's lag less the row's is 3 in all five sets (lags 8, 8, 4, 8, 8). P7's P equals P5's in the row, the twin and the release twin (0 / 0 / 0). Cross-check from arm P: a transition train at X 4 started by a `WYPIN` at rel 128 has IN's first rise at 132 (Y = 3) and 136 (Y = 4), 5 before the last pad edge; the pad edges at 137 and 141 are derived from the 4-clock spacing and not printed (second read). **The flag path is not calibrated against the read path:** F is a smart pin's flag as the capture samples it, P a read state through relative-A routing; the lags differ by mode (5, 5, 1, 5) and a single constant offset does not explain that, but an offset of up to the smallest lag (1 clock) is not excluded for any mode, and for the NCO row the whole reading could be that offset. **not tested:** other X, Y and modes; the flag path against the read path.
*Controls:* + leg and − leg held (L128, L129); arm K's filtered row (lane 1 three samples after lane 0, lane 3 on lane 0's sample) held; steps 1 / 0 on every F and P; log whole (as EF-333).
*Support:* single load, 3 fresh-cog runs per row, all agreeing, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation AHEAD in every mode, lags 5, 5, 1, 5 · conformance not applicable
*Status:* accepted
*How proven:* arm I (answers VO-J-134); `BV-08-rerun3.md` §6, §16.3; `BV-08-rerun3-second-read.md` §3 (I), §4.4; log L120-L136 (verdicts L132-L135).
*Result:* `VERDICT g2 21 I pulse/cycle: AHEAD - IN rises before the pad edge P5 reads` (L132), `I transition` (L133), `I NCO frequency` (L134), `I sawtooth (both sets)` (L135).

### EF-336 · A `WXPIN` to a running transition or pulse/cycle pin (X 8 → 2) let the base period under way finish on the old grid (nine consecutive `WXPIN` clocks gave one step of 6 and eight of 0); a running NCO frequency pin (X 16 → 8) showed the same pad-edge clock, 321, over 32 consecutive `WXPIN` clocks, with the new period in force at that edge (E2 − E = 8) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml`; `architecture/smart-pins/smart-pin-00101-transition-output.yaml`; `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`; `language/pasm2/wxpin.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested. No served-line class search has been made for this entry.
*Applicability:* as EF-333, arm G (log `headless_261215-213844`, L138-L163).
*Coverage:* transition (X 8 → 2, Y = 24) E(w), w = 0..8: `223 229 229 229 229 229 229 229 229`, steps `6 0 0 0 0 0 0 0` (6 = 8 − 2); pulse/cycle (X 8 → 2, Y = 12): `201 207 207 …`, the same steps; 27 rows each (9 w × 3 runs). NCO frequency (X 16 → 8, phase 0, Y `$8000_0000`), w = 0..31: E = 321 at every w, E2 − E = 8 at every w, phase (E(0) − 64) mod 8 = 1 (the grid origin of EF-333); 96 rows. **Narrower (second read), reduced strength for the NCO:** the old period was not shown in force before the `WXPIN` in any NCO row (0 of 96, against 27 of 27 for transition and for pulse/cycle), so for the NCO this entry says the edge clock did not move with the `WXPIN`'s clock and the new period was in force at the first edge read; it does not say the NCO finished its period on the old grid. The raw NCO pad edges before the `WXPIN` are not printed. **not tested:** other X pairs, a `WXPIN` frame offset against `DRVH`'s.
*Controls:* + legs (the no-`WXPIN` transition row has exactly 24 pad edges, 8 apart; the no-`WXPIN` pulse row has 2 pad edges, high for 96; the NCO with Y = 0 and a `WXPIN` of phase `$8000` rises) and − legs (Y = 0 with a `WXPIN`: no pad edge in transition or pulse; NCO phase 0: none) held; steps 1 / 0 on every row of T and P and on E and E2 of the NCO; log whole (as EF-333).
*Support:* single load, 3 fresh-cog runs per row, all agreeing, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation FINISHES-PERIOD (transition, pulse/cycle, NCO frequency; for the NCO the second half, "the new grid is set by the old one", is not shown) · conformance not applicable
*Status:* accepted
*How proven:* arm G (answers VO-J-135 and VO-J-136); `BV-08-rerun3.md` §7, §13.1, §16.4; `BV-08-rerun3-second-read.md` §3 (G), §4.1, §5; log L138-L163 (verdicts L160-L162).
*Result:* `VERDICT g5 11 G transition: FINISHES-PERIOD - the base period under way runs out on the old period` (L160); `g5 11 G pulse/cycle` (L161); `VERDICT g5 6 G NCO frequency: FINISHES-PERIOD - the new grid is set by the old one` (L162; narrowed as above).

### EF-337 · `DIRL` on a running NCO frequency or NCO duty pin (X 16, Y `$8000_0000`, phase 0) keeps Z[31:16]: the first IN rise after `DIRH` read E = 316 for `DIRL` clocks 0..15 and E = 300 for 16..31 in both modes (a fresh pin reads 316, a preset phase `$8000` reads 300) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00111-nco-duty.yaml` (`:26`); `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`; `architecture/smart_pins.yaml` (`:475`, `:476`).
*Kind:* conformance · characterization
*Relation to the documents:* for NCO duty **contradicts** `smart-pin-00111-nco-duty.yaml:26` ("During reset (DIR=0), Z is set to zero") and `smart_pins.yaml:476` ("Z set to zero"), as the Silicon Doc's `:4031` does (F-743; also a SOURCE-ERRATA candidate for `:4031`). For NCO frequency `silicon-doc-text.txt:4014` ("Z[15:0] set to zero") is silent on Z[31:16]; `smart_pins.yaml:475` also states that Parallax's documents give Z, all of it, as set to zero during reset, and this result reads against that clause for Z[31:16]. Related to EF-232 (a phase written in reset is in force after `DIRH`; a different sequence).
*Applicability:* as EF-333, arm Z (log `headless_261215-213844`, L165-L178).
*Coverage:* E(dl) for dl = 0..31, the IN's first rise at or after rel 288: `316` for dl = 0..15, `300` for dl = 16..31, identical for frequency and duty; FRESH E = 316, PRESET E = 300, NEG (Y = 0) no IN edge; E changes exactly twice around the sweep, E(dl + 16) differs from E(dl) for every dl < 16, and the 16-clock difference is one add of X = 16. KEPT would give the two-block shape; ZEROED would read 316 for all 32 rows. The first three pad edges are spaced 16 in 96 of 96 rows. ZEROED would not separate a Z cleared by `DIRL` from a Z[31:16] reloaded from X[31..16] (0 in every row); that does not arise here. **not tested:** other X, Y and phases, a reset shorter or longer than 65..96 clocks, a base-period counter kept over `DIRL` (other E values, none seen).
*Controls:* + leg (E(PRESET) 300 < E(FRESH) 316) held; − leg (NEG has no IN) held; steps twin / release 1 / 0 on all 32 rows and the references; PRESET's pad low at sample 0; D2 (three or more first-run pad edges in every row) arose; log whole (as EF-333).
*Support:* single load, 3 fresh-cog runs per row, all agreeing, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation KEPT in both modes · conformance contradicts `silicon-doc-text.txt:4031` and the served duty line; NCO frequency: `:4014` silent on Z[31:16]
*Status:* accepted
*How proven:* arm Z (answers VO-J-137); `BV-08-rerun3.md` §8, §16.5; `BV-08-rerun3-second-read.md` §3 (Z); log L165-L178 (verdicts L176, L177).
*Result:* `VERDICT g3 19 Z NCO frequency: KEPT - Z[31:16] survives the DIRL (SD:4014 is silent on Z[31:16])` (L176); `VERDICT g3 19 Z NCO duty: KEPT - Z[31:16] survives the DIRL (against SD:4031: Z set to zero in reset)` (L177).

### EF-338 · `RQPIN` and `RDPIN` of a transition pin (X = 4) returned `$0000_0001` with C = 0 after a Y = 3 train (pad ending high), after a Y = 4 train (pad ending low) and with no train at all; `RQPIN` left IN set and `RDPIN` cleared it — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00101-transition-output.yaml`; `language/pasm2/rdpin.yaml`; `language/pasm2/rqpin.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested. No served-line class search has been made for this entry.
*Applicability:* as EF-333, arm P (log `headless_261215-213844`, L180-L190).
*Coverage:* transition X 4, `DIRH` at 64, `WYPIN` at 128. Y = 3: Z1 = Z2 = Z3 = `$0000_0001`, C 000, IN1 1, pad 1, IN2 0, 3 pad edges from 129, IN rose once at 132. Y = 4: the same Z values and C, pad 0, 4 pad edges from 129, IN at 136. No `WYPIN`: Z1 = Z2 = Z3 = `$0000_0001`, IN1 0, no edges. The gap row (Y = 3, `RDPIN` first at the same 4-clock gap): the same Z values, IN1 0. The value is not tied to a train at all. **not tested:** Z during a train, other counts, pulse/cycle's Z, what C means (C = 0 in all three reads).
*Controls:* + leg (`RDPIN` acknowledges: IN2 = 0 in Y = 3 and Y = 4) and − leg (`RQPIN` does not: IN1 = 1 in both) held; D2: the gap row's IN1 = 0; controls (3 and 4 pad edges, pad high and low, one IN rise) held; log whole (as EF-333).
*Support:* single load, 3 fresh-cog runs per row, all agreeing, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation FIXED-VALUE (`$0000_0001`) · conformance not applicable
*Status:* accepted
*How proven:* arm P (answers VO-J-138); `BV-08-rerun3.md` §9, §16.6; `BV-08-rerun3-second-read.md` §3 (P); log L180-L190 (verdict L189).
*Result:* `VERDICT g5 20 P transition RQPIN after a train: FIXED-VALUE - Z1 is the same after a train ending high and one ending low (printed above)` (L189).

### EF-339 · A sawtooth pin (`%01001`) with frame count 0, Y = 0 and base period 1 produced 3 highs, counted by a neighbouring totalizer on P7 from rel 64 to a read at rel 204,800 (the train started at rel 128, 3 frame ends of 65,536 clocks); with frame 8 and Y = 0 it produced none — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-01001-pwm-sawtooth.yaml` (`:77`).
*Kind:* conformance · characterization
*Relation to the documents:* **contradicts** the served page at `smart-pin-01001-pwm-sawtooth.yaml:77` ("Y=0 produces constant low output") and the Silicon Doc's `:4065` ("a zero will always output a low"), at frame count 0 (F-744); at frame 8 the line held (0 highs). The triangle line `:78` was not tested.
*Extends:* EF-100 (a zero frame count X[31:16] acts as 65,536 in PWM sawtooth: EF-100 measured the frame time between IN rises). This entry adds the output at Y = 0 with that frame count. EF-100 is not edited.
*Applicability:* as EF-333, arm S (log `headless_261215-213844`, L192-L203).
*Coverage:* P7 counts P4's pad highs from rel 64 to its read at rel 204,800; P4 started at rel 128. S81 (frame 8, Y 1): 25,584 highs and 12,790 frame ends (204,672 / 8 = 25,584); S80 (frame 8, Y 0): 0 highs; S00 (frame 0, Y 0): 3 highs, 3 frame ends; S01 (frame 0, Y 1): 7 highs, 3 frame ends (printed only, not explained). **The count holds no time:** where in the frame a high falls is not measured, so 3 highs in 3 frames cannot be told from a start-up burst of 3; the highs are the pad's only if P7's count reads the pad as the pin drives it. **not tested:** Y above 1, PWM triangle, a `WXPIN` with a new frame mid-frame, the time of the highs.
*Controls:* + leg (S81 in 25,576..25,600) held; − leg (S80 = 0) held; control (S00 and S01 saw 3 frame ends, as EF-100's 65,536 gives 204,672 / 65,536 = 3.1; D2: S00 saw at least 2 frame ends) held; log whole (as EF-333).
*Support:* single load, 3 fresh-cog runs per row, all agreeing, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation GOES-HIGH (3 highs) · conformance contradicts `silicon-doc-text.txt:4065` at frame 0
*Status:* accepted
*How proven:* arm S (answers VO-J-093); `BV-08-rerun3.md` §10, §13.2, §16.7; `BV-08-rerun3-second-read.md` §3 (S), §4.2; log L192-L203 (verdict L201).
*Result:* `VERDICT VO-J-093 / g5 5 S frame 0, Y = 0: GOES-HIGH - highs counted (the count and frame ends above)` (L201).

### EF-340 · On P8 in NCO frequency (`WRPIN` `$004C`) set in reset (X 1, Y `$4000_0000`), a second `WRPIN` of `$004F` or `$0041` (D[0] = 1) left NCO frequency in force (64 ones and 63 edges in 128 samples), where `$004E` (D[0] = 0) switched to NCO duty (32 ones) and an `AKPIN` left it; the same `$004F` to a running pin left it too, in 3 of 3 runs — `CONFIRMED`
*KB:* `language/pasm2/wrpin.yaml`; `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`; `architecture/smart-pins/smart-pin-00111-nco-duty.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested. Compared with EF-011, EF-012, EF-097 and EF-232: none tests a second `WRPIN` with D[0] = 1 (EF-012 is `WRPIN #0` on a running pin); no overlap, no conflict. No served-line class search has been made for this entry.
*Applicability:* `test-bv-09-smart-pin-writes` re-run 2 `.bin` 35,303 bytes SHA-256 `16967d079d4b02c283fc69cadff895d83063be677f2506e156de982e89198a22` (the container file `bench/build/test-bv-09-smart-pin-writes.bin`; its size equals `run-summary.md` for the 18:09 build and it is byte-identical to a rebuild of source commit `f47e9e69` with `pnut-ts` v1.55.13 `-d`), log `headless_261215-181210`, 2026-12-15 18:12. Pins P8 to P11, nothing attached, no wire on any pin used. Rev C P2 Edge, one board (N = 1), 200 MHz, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load.
*Coverage:* arm A, rows L54-L66, P8's class from ones and edges over 128 samples against P9's pad in the same capture: control (second write `$004C`) PERIOD-4 (64, 63); + leg (`$004E`) QUARTER-DUTY (32, 63); − leg (`AKPIN`) PERIOD-4; both arm words (`$004F`, `$0041`) PERIOD-4; the live `$004F` to a running pin PERIOD-4 (sub-reading). The class says only that the mode did not change to duty, not that nothing was latched. D2: P8's pad is 0 before the enable in every row (it would also read 0 for a floating-low pad; the + leg is what shows a second write on this path takes effect). **not tested:** other D[0] = 1 words (other mode, A, B, F or M bits), a held-back write that takes effect after a later `WRPIN` (none follows in these rows).
*Controls:* arm K held (all four lanes of every k rise once at p0 + k = 431..434, c0 = 7 in −8..16; the single `DRVH` of P9 puts lanes 1 and 3 at 431 and lanes 0 and 2 never); + leg and − leg held; D2 shown (L64); log whole: `--- end of report: 146 lines above ---` (L167), 146 counted, no `[CUT]` or `RIG FAIL`, `=== END ===` L168; the words equal their hand-decoded values (L41-L42).
*Support:* single load, 3 fresh-cog runs per row, one condition (the first run of 2026-12-15 16:03 read the same A rows identically: repeatability of one board, not an independent replication); re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation MODE-NOT-WRITTEN · conformance not applicable
*Status:* accepted
*How proven:* arm A (answers VO-J-141); `BV-09-rerun2.md` §3 (A), §7.1; `BV-09-rerun2-second-read.md` §2; log L54-L66 (verdict L65).
*Result:* `VERDICT g5-25 A: MODE-NOT-WRITTEN - both D[0] = 1 words left A in force` (L65).

### EF-341 · On P8 after `WRPIN` of NCO frequency with X and Y written in reset, then `WRPIN #0`, a `WYPIN` `$4000_0000` (Y variant) or a `WXPIN` 1 (X variant) given with DIR low was not in force after the next `WRPIN` of NCO frequency and the other parameter's rewrite (the pad read the prelude's period, PERIOD-16 or PERIOD-8, not PERIOD-4); the same sequence without the `WRPIN #0` kept the write (PERIOD-4) — `CONFIRMED`
*KB:* `language/pasm2/wrpin.yaml`; `language/pasm2/wypin.yaml`; `language/pasm2/wxpin.yaml`; `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested. Compared with EF-011, EF-012, EF-097 and EF-232: where the pin is in its mode at the write (the trailing-write row, no `WRPIN #0`) the write is kept, which agrees with EF-232 (a phase written with `WXPIN` while DIR is low is in force after `DIRH`) and EF-097 (a Y written while DIR is low in the counter modes is in force); the write that is lost needs the pin in mode 0 at the write, which neither entry covers, and EF-012 (`WRPIN #0` resets a running pin) is consistent with it. No conflict. No served-line class search has been made for this entry.
*Applicability:* as EF-340, arm B (log `headless_261215-181210`, L68-L96).
*Coverage:* prelude values: Y variant X 1, Y `$1000_0000` (PERIOD-16); X variant X 2, Y `$4000_0000` (PERIOD-8); the written value gives PERIOD-4 in both (X 1, Y `$4000_0000`). P8's class per row (Y variant, X variant): arm (prelude, `WRPIN #0`, write, `WRPIN` A, other write) PERIOD-16 (64, 15) and PERIOD-8 (64, 32); + leg (prelude, write) PERIOD-4 in both; − leg (arm sequence, then the prelude's value written last) PERIOD-16 and PERIOD-8; condition `WRPIN` A (prelude, write, `WRPIN` A) PERIOD-4 in both; condition off step (no write) PERIOD-16 and PERIOD-8; **trailing write (prelude, write, `WRPIN` A, other write, no `WRPIN #0`) PERIOD-4 in both**. The arm row and the trailing row differ only by the `WRPIN #0`. **Not separated:** a write dropped when given to a mode-0 pin, against a write accepted and then overwritten when `WRPIN` A re-establishes the saved X and Y (no row reads the pad between them). The trailing write carries the prelude's own value, so a re-latch of a *different* value from a shadow is not tested. **Scope:** NCO frequency only (VO-J-142 is answered for NCO frequency only), one X and Y pair per variant, `WRPIN #0` as the off step. **not tested:** other modes, other TT and DIR combinations.
*Controls:* control (P9 equals the prelude's period and P8's pad is 0 before the enable in all six rows of each variant) held; + leg PERIOD-4 held; − leg equals the prelude's period held; D2 (off pin, OUT high, `DIRH`: FLAT-1, P8's IN 128 of 128) shown (L75, L82); arm K as EF-340; log whole.
*Support:* single load, 3 fresh-cog runs per row, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation WRITE-NOT-IN-FORCE, Y variant and X variant (all four conditions) · conformance not applicable
*Status:* accepted
*How proven:* arm B (answers VO-J-142, NCO frequency only); `BV-09-rerun2.md` §3 (B), §7.2; `BV-09-rerun2-second-read.md` §3; log L68-L96 (verdicts L92, L96).
*Result:* `VERDICT g3-18 B-Y: WRITE-NOT-IN-FORCE - the write did not survive WRPIN #0, the write and WRPIN A: P8 read PERIOD-16 …` (L92); `VERDICT g3-18 B-X: WRITE-NOT-IN-FORCE - … P8 read PERIOD-8 …` (L96).

### EF-342 · After an `AKPIN`, `RDPIN`, `WYPIN` or `WXPIN` to a smart pin whose IN is high (long repository, pulse/cycle and NCO frequency), a `TESTP` started 2 clocks after the acknowledge read IN high, and one started 4, 5 or 6 clocks after read it low, in all 7 sets, 3 runs each — `CONFIRMED`
*KB:* `language/pasm2/akpin.yaml`; `language/pasm2/rdpin.yaml`; `language/pasm2/wypin.yaml`; `language/pasm2/wxpin.yaml`; `language/pasm2/testp.yaml`; `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml`; `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml`; `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`.
*Kind:* characterization
*Relation to the documents:* the program's label LOW-AT-DOCUMENTED-POLL rests on the Silicon Doc's acknowledge text (`silicon-doc-text.txt:3845`, `:3847-3851` for the + leg); no document statement is separately tested. Compared with EF-097 and EF-015 (a `RDPIN` acknowledge restarts a `%10010` measurement): different mode and observable; no overlap. No served-line class search has been made for this entry.
*Applicability:* as EF-340, arm C (log `headless_261215-181210`, L98-L115).
*Coverage:* the seven sets are repository `AKPIN` and `RDPIN`, pulse `AKPIN`, `WYPIN` 0 and `WXPIN` 4, NCO `AKPIN` and `RDPIN`; probes at gaps 2, 4, 5, 6 read 1, 0, 0, 0 in every set (the gap is the clocks from the acknowledge to the `TESTP`'s start). Set 7 (`WRPIN $0000_0003` to the repository pin) behaves as an `AKPIN` (sub-reading ACKS-AS-AKPIN). The poll is the cog's own `TESTP`, with no capture frame. **not tested:** a `WRPIN` with D[0] = 0 in the poll (arm D of this program shows it acknowledging a running NCO pin), other gaps, other modes.
*Controls:* + leg (repository `AKPIN`, probe at gap 24 reads 0, IN falls after the marker) and − leg (`RQPIN`, probe at gap 4 reads 1, IN never falls) held; control (K single held; the marker once at p0s, P9's IN and pad one edge each, the pre-`TESTP` 1, IN risen before the marker) held; arm K as EF-340; log whole.
*Support:* single load, 3 fresh-cog runs per row, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation LOW-AT-DOCUMENTED-POLL in sets 0..6; HIGH-RIGHT-AFTER at gap 2 in all seven · conformance not applicable
*Status:* accepted
*How proven:* arm C (answers VO-J-143); `BV-09-rerun2.md` §3 (C), §7.3; `BV-09-rerun2-second-read.md` §4; log L98-L115 (verdict L113, sub-readings L114, L115). The program's header comment at `:289-291` ("every row writes X and Y before its mode reads them") is stale for this arm's NCO sets (the Y is written after `DIRH`); read the rows, not the comment.
*Result:* `set 0 repository AKPIN: D = f - m in G2 G4 G5 G6 TW 19 19 19 19 20; steps 1/0; probes at gaps 2 4 5 6 1 0 0 0; …` (L99), the same probe string in sets 1..6 (L100-L105); `VERDICT g3-25 C poll: LOW-AT-DOCUMENTED-POLL - in sets 0..6 a TESTP after the acknowledge and one 2-clock instruction reads 0, and so do later ones` (L113).

### EF-343 · The streamer's first low sample of P8's IN follows the acknowledge's target by a constant (D = f − m = 19 clocks in sets 0..6; the fall at sample 450 for a target of 448) for `AKPIN`, `RDPIN`, `WYPIN` and `WXPIN` in long repository, pulse/cycle and NCO frequency modes, with twin step 1 and release step 0 in every set — `CONFIRMED`
*KB:* `language/pasm2/akpin.yaml`; `language/pasm2/rdpin.yaml`; `language/pasm2/wypin.yaml`; `language/pasm2/wxpin.yaml`; `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml`; `architecture/smart-pins/smart-pin-00100-pulse-cycle-output.yaml`; `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested. Compared with EF-097 and EF-015: no overlap. No served-line class search has been made for this entry.
*Applicability:* as EF-340, arm C (log `headless_261215-181210`, L98-L115).
*Coverage:* D = f − m is 19 in each of the G2, G4, G5 and G6 rows and 20 in the twin row, in all 8 sets (f 450, m 431 in each G4 row; the IN rise r is 99, 103 or 355 by mode); steps 1 / 0 in all 8; set 7 (`WRPIN $0000_0003`) reads D 19 as set 0. **The absolute offset is printed in the capture frame and not claimed:** f is a flag lane's fall and m a pad lane's rise from a `DRVH` of P9, so D mixes two lane types (the printed −5 against K single's frame); only the uniformity across sets is claimed. The m values of the G2, G5, G6 and twin rows are not printed (only D). **not tested:** a `WRPIN` with D[0] = 0, other modes and acknowledges.
*Controls:* as EF-342 (+ leg: f 450 above m 431 and below 1024; − leg: f 1024, never falls); every G4 row good, no `*`; log whole.
*Support:* single load, 3 fresh-cog runs per row, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation UNIFORM-LAG (D 19, sets 0..6) · conformance not applicable
*Status:* accepted
*How proven:* arm C (answers VO-J-143); `BV-09-rerun2.md` §3 (C), §7.4; `BV-09-rerun2-second-read.md` §4; log L98-L115 (verdict L112).
*Result:* `VERDICT g3-25 C lag: UNIFORM-LAG - D = 19 in sets 0..6 (the fall against a DRVH of P9 alone issued at the acknowledge's target, K's p0s frame: -5 samples)` (L112).

### EF-344 · A `WRPIN` of the pin's own word (the same mode, with A relative +1, or with filt0) to a running NCO frequency pin (X 1, Y `$0400_0000`) left P8's pad identical to an untouched P9's (0 of about 450 samples differ), acknowledged the pin (IN fell) and did not stop it (14 pad edges); a phase write in the same slot (`WXPIN $C000_0001`) moved the pad by 16 to 17 clocks (247 and 233 samples differed) — `CONFIRMED`
*KB:* `language/pasm2/wrpin.yaml`; `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested; related to EF-012 (`WRPIN #0` resets a running pin; here the written word keeps the mode) and EF-232 (a phase write is in force). No served-line class search has been made for this entry.
*Applicability:* as EF-340, arm D (log `headless_261215-181210`, L117-L141).
*Coverage:* the three words `$004C` (own), `$1000_004C` (A relative +1) and `$0080_004C` (filt0): each row, twin and release twin fall −5 / −4 / −5 (steps 1 / 0), pads differ after 0, 14 edges, probe 0. + leg (`WXPIN $C000_0001`): pads differ after 247, shift −17, IN falls at −5; its twin 233, shift −16 (pad-compare resolution 1). The decision is differential, P8's pad against P9's untouched pad in one capture. **Scope:** X 1 and Y `$0400_0000` (a base period of one clock), so a restart of the base counter has nothing to show and the reading is about Z, the accumulator's phase; a restart that leaves Z and the base counter as they were is invisible. Three words, one mode. **not tested:** other X, Y and modes.
*Controls:* every row's IN high 32 of 32 and lanes and pads equal before the command; control (NOP) and − leg (`RQPIN`): pads equal after, no fall (537 is the printed sentinel for no fall); + leg held; resolution shown (twin shift less + leg's shift = 1); arm K as EF-340; log whole.
*Support:* single load, 3 fresh-cog runs per row, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation SAME-MODE-WRPIN-NO-RESTART (NO-PHASE-CHANGE in 3 of 3 words) · conformance not applicable
*Status:* accepted
*How proven:* arm D (answers VO-J-140); `BV-09-rerun2.md` §3 (D), §7.5; `BV-09-rerun2-second-read.md` §5; log L117-L141 (verdict L141).
*Result:* `VERDICT g5-3 D: SAME-MODE-WRPIN-NO-RESTART - all three same-mode words left P8 in step with P9` (L141).

### EF-345 · On NCO frequency with X 1 and Y `$0100_1234`, `RQPIN` returned `$0012_3400` (256 · Y mod 2^32) twice, 16 clocks apart and 31..37 and 47..53 clocks after the IN rise, then `$0024_6800` (512 · Y) after the next rise, and the same value again after `DIRL`: not the running accumulator — `CONFIRMED`
*KB:* `language/pasm2/rqpin.yaml`; `language/pasm2/rdpin.yaml`; `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested; the program's sub-reading notes that `silicon-doc-text.txt:4008` with X 1 adds Y each clock, so a live accumulator would have moved by 16 · Y = 268,510,016 between the two reads. No served-line class search has been made for this entry.
*Applicability:* as EF-340, arm E (log `headless_261215-181210`, L143-L166).
*Coverage:* r1..r5 = `$0012_3400 $0012_3400 $0024_6800 $0024_6800 $0024_6800` (L145): r1 and r2 are about 31..37 and 47..53 clocks after the IN rise, where a live accumulator would have moved by about 34 · Y = `$2202_6AE8` (mod 2^32); r2 − r1 = 0; r3 after the next rise; r4 after `DIRL` equals r3 (KEPT-THROUGH-RESET) and r5 (`RDPIN` in reset) equals r4. 256 · Y mod 2^32 = `$0012_3400` and 512 · Y mod 2^32 = `$0024_6800` exactly; the C flags equal bit 31 of each value. The mechanism ("a result register loaded at the overflow") is an interpretation; the class says only r1 = r2 and r3 differs after a rise. **Not filed here:** the survival of the result register across rows (printed only, outside every class) goes to a new verification-opportunity row, VO-J-177. **not tested:** other X and Y; PWM sawtooth and pulse, which the program prints without a verdict.
*Controls:* the preset `$C0DE_0001` was written with DIR high and read back (taken, every run), and r1 differs from it (the row overwrote it); + leg (the same read sequence on a long repository: r1 = r2 = `$1234_5678`, r3 = `$9ABC_DEF0` after a `WXPIN`) held; − leg (Y 0: r1 = r2 = the row's preset) held; control (the poll saw the IN rise, i3 = 1, at least 2 pad edges to r3) held; D2 (i2 = 0 in every run: IN lowered by the acknowledge, still low after r2) shown; arm K as EF-340; log whole.
*Support:* single load, 3 fresh-cog runs per row, one condition (the first run of 16:03 read a stale register in the NCO − leg and pulse rows, which the re-run's preset removed; this entry rests on the re-run only); re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation HELD-BETWEEN-RISES · conformance not applicable
*Status:* accepted
*How proven:* arm E NCO row (answers VO-J-139); `BV-09-rerun2.md` §3 (E), §7.6; `BV-09-rerun2-second-read.md` §6; log L143-L161 (verdict L155, sub-readings L156-L161). The header comment at `:289-291` is stale for this arm (the Y is written after `DIRH`).
*Result:* `NCO freq X 1 Y $0100_1234 (polled): r1..r5 $0012_3400 $0012_3400 $0024_6800 $0024_6800 $0024_6800; …` (L145); `VERDICT g2-22 E NCO: HELD-BETWEEN-RISES - r1 = r2 with no rise between, r3 differs after a rise, every run` (L155); `SUB-READING g2-22 E NCO reset (not a gate): r4 against r3 KEPT-THROUGH-RESET; r5 (RDPIN) against r4 SAME` (L156).

### EF-346 · In `%01111` (count highs) with X 0 and Y 0 and P12's A input high from before `DIRH`, `RDPIN` f clocks after `DIRH`'s start read 1 (the value read in reset) at f = 2, 4 and 5, then f − 4 from f = 5 on (2 at f 6, 15 at f 19, 404 at f 408, 900 at f 904); with A low it read 0 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-01111-count-highs-optional-dec.yaml`; `language/pasm2/rdpin.yaml`; `language/pasm2/dirh.yaml`.
*Kind:* characterization
*Relation to the documents:* no document statement is tested. Compared with EF-097, EF-017, EF-138 and EF-015: EF-097 reads the effect of a Y written while DIR is low in the counter modes (`%01111` included) and not the count's start; EF-017, EF-138 and EF-015 are other cells and mechanisms; no overlap, no conflict. No served-line class search has been made for this entry.
*Applicability:* `test-bv-10-counters` re-run 2 `.bin` 28,443 bytes SHA-256 `fe486faeafcc855dd97c733818a0675edbedd7655cac763efcf712ef27afb8cd` (the container file `bench/build/test-bv-10-counters.bin`; its size equals `run-summary.md` for the 18:09 build and it is byte-identical to a rebuild of source commit `f47e9e69` with `pnut-ts` v1.55.13 `-d`), log `headless_261215-181217`, 2026-12-15 18:12. P12 under test, P13 and P15 as stimuli (P8 and P9 repositories in arm R), nothing attached, no wire on any pin used. Rev C P2 Edge, one board (N = 1), 200 MHz, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load.
*Coverage:* arm L, rows L46-L55: D(f) at f = 2, 4, 5, 6, 7 … 19 = 1 1 1 2 3 4 … 15; f 408 reads 404 (twin 404), f 409 reads 405; f 904 reads 900 (+ leg: no count lost or added over 899 clocks); A low reads 0 at f 2, 4, 904. The first f above the hold is 6 and the row before it is flat, so the first extra count is exact at f 6; at f 5 the hold and the law coincide (D(5) = 1 = 5 − 4), so the data do not tell a hold ending at f 4 from one ending at f 5. Z in reset with A high reads 1, equal to the hold (sub-reading RESET-Z-AS-SD). **not tested:** X > 0, Y[0] = 1, the other level modes, a read instant other than RDPIN's.
*Controls:* CAP held (P13's pad reads 0 at f 2..8 and 1 at f 9..19, one change; a counted rise reads 1; stamps 4 at every good row; L40-L45); − leg (A low reads 0) and + leg (f 904) held; control (CAP, stamps paths 2, P13 as set before and after every row, P12's IN low in reset) held; twin equal on every row; log whole: `--- end of report: 102 lines above ---` (L123), 102 counted, no `[CUT]`, no `*` or `~` in the report range, `=== END ===` L124; the composed WRPIN words equal the hand-decoded ones (L39).
*Support:* single load, 3 fresh-cog runs per row, one condition (the first run of 16:03 read the CAP, L and C3 lines identically: repeatability of one board, not an independent replication); re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation COUNTS-AFTER-HOLD, exact, first counted f 6 · conformance not applicable
*Status:* accepted
*How proven:* arm L (answers VO-J-144); `BV-10-rerun2.md` §3 (L), §7.1; `BV-10-rerun2-second-read.md` §2; log L46-L55 (verdicts L54, L55).
*Result:* `VERDICT g2-4 L: COUNTS-AFTER-HOLD, exact: first counted f 6; D(19) less 19: -4` (L54).

### EF-347 · In `%01110` (count A edges; A = P13, driven by `DRVC`), a P13 rise started r clocks after `DIRH`'s start was not counted for r = −30 .. −7 (24 rows) and counted once for r = −6, −5, −4, −2, 2, 4 .. 15 and at r = 200; the first counted r is −6, exact (the row before it, −7, is one clock away) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-01110-count-a-edges-optional-b-dec.yaml`; `language/pasm2/drvc.yaml`; `language/pasm2/dirh.yaml`.
*Kind:* characterization · boundary-map
*Relation to the documents:* no document statement is tested. No served-line class search has been made for this entry.
*Applicability:* as EF-346, arm C part C1 (log `headless_261215-181217`, L56-L80).
*Coverage:* r is the clocks from `DIRH`'s instruction start to `DRVC`'s instruction start (negative r puts the rise before `DIRH`). The sweep is r = −30 .. −4 every clock, then −2, 2, 4 .. 15: 41 rows; r = −3, −1, 0, 1 and 3 are not buildable. Counts: 0 for r = −30 .. −7 (24 consecutive rows), 1 for r = −6 .. 15 as built and at r = 200; release twins equal the rows. **Frame:** the pad reaches P12 about 7 to 10 clocks after `DRVC` starts (CAP's first `TESTP` that reads P13 high starts 9 clocks after), so the knee r = −6 is a rise arriving about 1 to 4 clocks after `DIRH`'s start; that is an inference from instruction-start frames that are not separately calibrated, and no class rests on it. **Not separated:** "the rise was not seen" from "the rise was counted and then cleared when `DIRH` took effect"; both read 0. **not tested:** other counter modes, X > 0, A and B routes other than P13, a falling-edge mode.
*Controls:* + leg (a rise at r = 200 reads 1) and − leg (no rise reads 0) held (L63); control (stamps paths 8, CAP, pads) held (L65); the two-flat-rows requirement holds (24 uncounted rows before the knee); log whole (as EF-346).
*Support:* single load, 3 fresh-cog runs per row, one condition; re-derived by two readers, verdicts agree.
*Verdicts:* execution completed · observation KNEE, first counted r −6 (exact) · conformance not applicable
*Status:* accepted
*How proven:* arm C part C1 (answers VO-J-146); `BV-10-rerun2.md` §3 (C), §7.2; `BV-10-rerun2-second-read.md` §3 (C1); log L56-L80 (rows L57-L58, verdict L68).
*Result:* `VERDICT g2-24 C1: KNEE: first counted r -6, the r before it not counted -7, uncounted rows before it 24 (exact)` (L68).

### EF-348 · In `%01111` (level count, X 0, Y 0, A = P13) a P13 rise started r clocks after DIRH's instruction start left the count read at frame 408 at 404 for every r from −30 to −6 (25 rows) and at 398 − r for every r from −5 to 15 and at r 200 (one count fewer per clock of r, no second step); the plateau equals the count of an A input already high at DIRH — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-01111-count-highs-optional-dec.yaml` (`:10-18` operation and timing, `:91-92` the Y order and the reset adder value); `architecture/smart-pins/smart-pin-01110-count-a-edges-optional-b-dec.yaml` (the edge mode this arm is read against; its arm C1 is EF-347 of the same run).
*Kind:* characterization · boundary-map
*Relation to the documents:* silent. SD:3854 says only that once DIR is raised "the smart pin will begin operating"; SD:4142 gives the level count and SD:4151 the adder value Z holds in reset; no document gives the clock the count starts on, or what a level that rose shortly before or after DIRH counts (the program header's own search of the cited lines). Related to EF-097 (a Y written in reset is in force after DIRH; not this question). Group A's C2 knee was void (the arm then read the sweep's first row as the plateau) and was never filed; this entry rests on re-run 2 alone.
*Applicability:* `test-bv-10-counters` re-run 2 `.bin` 28,443 bytes SHA-256 `fe486faeafcc855dd97c733818a0675edbedd7655cac763efcf712ef27afb8cd` (container file `bench/build/test-bv-10-counters.bin`, mtime 18:09:58 = the run's build; the size equals `run-summary.md` line 333; source `tests/test-bv-10-counters.spin2` at `f47e9e69`, `tests/` clean), log `headless_261215-181217`, 2026-12-15 18:12; Rev C P2 Edge (N = 1), 200 MHz, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load; P12 the pin under test (`%01111`, TT %00, output disabled), A = P13 (relative +1) driven by `DRVC` from the engine cog, P15 and P8/P9 unused in this arm; nothing attached, no wire (the manifest lists none); log whole (102 report lines claimed and counted, no `[CUT]`).
*Coverage:*
- r is the clocks from DIRH's instruction start to `DRVC`'s instruction start. Rows r = −30 .. −4 (every clock), −2, 2, 4 .. 15 (41 rows; r = −3, −1, 0, 1, 3 are not buildable, S:1343). Count 404 on r = −30 .. −6; 403 at −5, 402 at −4, 400 at −2, 396 at 2, 394 at 4, then 393 .. 383 at 5 .. 15; count + r = 398 on all 16 rows from −5 and at r 200 (198 + 200). The last row on the plateau (−6) and the first row off it (−5) are one clock apart, so the knee is exact; every release twin is the row + 1 (405 on the plateau).
- The plateau equals arm L's D(408) = 404 measured in the same run at the same frame (arm L is EF-346). That is, a rise that arrives before the counting start gives the same count as an A that is already high.
- The printed sub-reading "C2 LEVEL-KNEE less C1 KNEE: LATER-THAN-EDGE (1)" compares this arm's first costed r (−5) with the edge mode's first counted r (−6); this arm's last uncosted r is −6, the same r. Both readers read it as a bookkeeping offset, not a finding about the chip, and it is not claimed here.
- The numbers are instruction-start offsets. The pad does not rise at `DRVC`'s start (the capture control shows the first TESTP that reads P13 high starts 9 clocks after it), so "the knee is a rise arriving a few clocks after DIRH" is an inference from frames not separately calibrated (both readers) and is not claimed.
- **not tested:** other counter modes; X > 0; Y[0] = 1; A routes other than P13; a rise on a falling edge; the read instruction's own sample instant.
*Controls:* CAP held: P13 reads 0 at f 2 .. 8 and 1 at f 9 .. 19 (knee 9, f 8 reads 0), a counted rise reads 1, stamps `4`, paths 3 (L41-L45); + leg a rise at r 200 reads 198, fewer than the r −30 row's 404 (L63, L69); − leg no rise reads 0 (L63, L70); control: CAP, words, stamps, P13 low before and as driven after every row, P12's IN low in reset (L65); every row's twin and release twin printed and equal, no `*` or `~` mark.
*Support:* repeated (3 runs in one load; stability under one condition, no added coverage); re-derived by two readers who agree on every number.
*Verdicts:* execution completed · observation LEVEL-KNEE r −5, exact; plateau 404 = arm L's D(408) · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* `campaigns/2026-12-from-chip-bench/analysis/BV-10-rerun2.md` §3 (C), §7.3; `BV-10-rerun2-second-read.md` §3; arm C of the test program; log `headless_261215-181217`, L56-L73 (rows L59-L60, legs L63, control L65, legs L69-L70, verdict L71, sub-readings L72-L73).
*Result:* `VERDICT g2-24 C2: LEVEL-KNEE: first r that costs a counted clock -5 (exact)` (L71); raw `C2 r:count -30:404 … -6:404 -5:403 -4:402 -2:400 2:396 4:394 … 15:383` (L59); `legs: … C2 r 200 198, no rise 0` (L63); `sub-reading C2 plateau against arm L's D(408), same frame: PLATEAU-AS-L (C2 plateau 404, L D(408) 404)` (L73).

### EF-349 · After a P13 rise started by `DRVC` at frame 0, a `TESTP` of P12 in `%10000` first read IN high at f = 10 and an `RQPIN` of P12 in `%01110` first read a count of 1 at f = 11, against f = 9 for a `TESTP` of P13's pad (all exact; 1 and 2 clocks after the pad read, in this instruction frame only) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-10000-time-a-states.yaml` (`:16`, `:31`, IN raised on every state transition); `architecture/smart-pins/smart-pin-01110-count-a-edges-optional-b-dec.yaml`.
*Kind:* characterization
*Relation to the documents:* silent on a report latency (program header: SD:4158 says IN is raised on each state change, SD:3854 is the only start text; no document gives how soon). Related to EF-348 (same run, same route). The two differences are for these instructions at this frame: `TESTP` and `RQPIN` sample at different instants inside their own clocks (SD:2005, `architecture/io_pin_timing.yaml:98-106`), so they are not flag latencies on their own.
*Applicability:* as EF-348: `test-bv-10-counters` re-run 2 `.bin` 28,443 bytes SHA-256 `fe486faeafcc855dd97c733818a0675edbedd7655cac763efcf712ef27afb8cd` (container file), log `headless_261215-181217`; P12 under test (FLAG: `%10000` with A = P13, `P_STATE_TICKS`; Z: `%01110`), P13 stimulus; nothing attached, no wire.
*Coverage:* P12 started untimed (DIRH, wait, AKPIN), then P13 rises at frame 0 and is read at f = 2, 4 .. 19 (each with a twin). FLAG: IN 0 at f 2 .. 9, 1 at f 10 .. 19 (row before the knee is f 9, exact). Z: count 0 at f 2 .. 10, 1 at f 11 .. 19 (exact). The capture control's pad knee is f 9 (exact). FLAG less pad = 1; Z less pad = 2. + legs f 204 after a rise reads IN high and one count; − legs no rise reads 0. **not tested:** other modes, other routes, a read instruction other than these two.
*Controls:* CAP held (L41-L45); C3 FLAG legs and control (L74-L76: P12's IN low after the setup start and AKPIN, every row); C3 Z legs (L78-L79); words, stamps (paths 8), P13 0 before and as driven after every row (L64-L65).
*Support:* repeated (3 runs in one load); re-derived by two readers; the first run's lines for this arm read identically (first reader §1), which is repeatability on one board, not added support.
*Verdicts:* execution completed · observation FLAG-AFTER-PAD (1), Z-AFTER-PAD (2) · conformance not applicable
*Status:* accepted
*How proven:* `BV-10-rerun2.md` §3 (C3), §7.4; `BV-10-rerun2-second-read.md` §3 (C3); log `headless_261215-181217`, L61-L62 (raw), L74-L80.
*Result:* `VERDICT g2-24 C3 FLAG: FLAG-AFTER-PAD (knee f 10 less pad knee f 9 = 1)` (L77); `VERDICT g2-24 C3 Z: Z-AFTER-PAD (knee f 11 less pad knee f 9 = 2)` (L80).

### EF-350 · In `%10010` with Y[2] = 1 (timeout), X 0 and A low on P12, IN was high at frame 1350 after DIRH and read high at every poll 4 to 11 clocks after an `AKPIN` and after an `RDPIN`, where the same acknowledges at X 900 left IN low at all eight polls and at X 5 left it low at 4, 5 and 6 and high from 7 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-10010-time-x-a-events.yaml` (`:34`, the timeout restarts when it elapses; `:10-16`); `language/pasm2/akpin.yaml`; `language/pasm2/rdpin.yaml` (`:10-20`, the two-clock IN-drop note).
*Kind:* characterization
*Relation to the documents:* silent on X = 0: SD:4193 says IN is raised when no A high occurs "within X clocks" and SD:4197 that X sets how many clocks before a timeout; no line speaks of X = 0 (program header). The served page's `:34` says a new timeout period begins when one elapses; this entry shows IN re-raised within the first buildable poll after an acknowledge at X 0. Related to EF-015 and EF-265 (an `RDPIN` acknowledge restarts an event-timing measurement, Y[2] = 0), which this is not.
*Applicability:* as EF-348: `test-bv-10-counters` re-run 2 `.bin` 28,443 bytes SHA-256 `fe486faeafcc855dd97c733818a0675edbedd7655cac763efcf712ef27afb8cd` (container file), log `headless_261215-181217`; P12 `%10010`, Y %100, A low (P13 low), nothing attached, no wire.
*Coverage:*
- i1 is IN read at frame 1350 after DIRH; i2 is IN read g clocks after the acknowledge, g = 2, 4 .. 11. X 0: i1 = 1 and i2 = 1 at every g (AKPIN and RDPIN; i1 release twin at frame 1351 also 1). X 900: i1 = 1, i2 = 1 at g 2, 0 at g 4 .. 11. X 5: i1 = 1, i2 = 1 at g 2, 0 at g 4, 5, 6, 1 at g 7 .. 11. X 0 with A high: i1 = 1, i2 (g 4) = 1, so the timeout at X 0 does not depend on A. i2 at g 2 reads 1 on every row (printed only; below the first buildable poll).
- **Not separated:** "IN was never lowered" from "IN was lowered and re-raised within 4 clocks". The X 5 rows show the instrument sees a three-clock low, so the X 0 reading is not a blind poll.
- Sub-reading X 32 (printed only; gates nothing): IN first high at f 38 (f 37 low); after an `AKPIN` at frame 52 first high at f 71 (f 70 low): 33 after the first knee and 19 after the acknowledge, not a restart at the acknowledge (which would put the rise near frame 84). Cause not separated.
- **not tested:** other X below 32; Y[1:0] other than %00 with the timeout; a timeout due on the clock an input event arrives; acknowledge by WRPIN or WXPIN.
*Controls:* + leg X 900 AKPIN: i1 high, i2 low at g 4 .. 11 (L91); − leg X 900 with A high: i1 low (L92); control: words, stamps (paths 6), P13 as set before and after, P12's IN low in reset (L93-L94); the same acknowledge's X 900 row is the D2 comparison for every X 0 row (L95-L96).
*Support:* repeated (3 runs in one load; twin and release twin agree); re-derived by two readers; the first run's lines for this arm read identically (first reader §1), repeatability only.
*Verdicts:* execution completed · observation TIMES-OUT; HIGH-AT-EVERY-POLL for `AKPIN` and for `RDPIN` · conformance not applicable (documents silent on X = 0)
*Status:* accepted
*How proven:* `BV-10-rerun2.md` §3 (T), §7.5; `BV-10-rerun2-second-read.md` §4; log `headless_261215-181217`, L81-L97 (raw L82-L90, legs and control L91-L94, verdicts L95-L96, sub-reading L97).
*Result:* `VERDICT g2-14 T-AK (X 0, AKPIN): TIMES-OUT; after the acknowledge: HIGH-AT-EVERY-POLL (D2: X 900 with the same acknowledge reads low at g 4 .. 11)` (L95) and the same for `T-RD` (L96); raw `X 0 AKPIN i1 1 g:i2 2:1 4:1 … 11:1`, `X 900 AKPIN i1 1 g:i2 2:1 4:0 … 11:0`, `X 5 AKPIN i1 1 g:i2 2:1 4:0 5:0 6:0 7:1 … 11:1` (L82, L84, L86).

### EF-351 · In `%01110` with Y[0] = 1 written once in reset (A = P13, B = P15; 3 A rises and 5 B rises) the second train counted −2, the Y 1 count, after DIRL then DIRH and after `WRPIN #0` with the mode and `WXPIN #0` written again, and counted 3, the Y 0 count, after a long-repository mode ran in between; the count restarts from zero at each DIRH — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-01110-count-a-edges-optional-b-dec.yaml` (`:88-102`, the Y order; `:126`, the reset adder value); `language/pasm2/wrpin.yaml`.
*Kind:* characterization
*Relation to the documents:* silent: SD:3856 says DIRL keeps the WRPIN configuration "although some mode-related state bits will be reset" and SD:3862 that `WRPIN #0` returns the pin to normal mode; none says what becomes of Y (program header). Related to EF-097, which showed a Y written in reset is in force after DIRH; this entry runs the remainder (after DIRL, after `WRPIN #0`, and after another mode ran). The served page's `:100-102` rests on EF-097 alone.
*Applicability:* as EF-348: `test-bv-10-counters` re-run 2 `.bin` 28,443 bytes SHA-256 `fe486faeafcc855dd97c733818a0675edbedd7655cac763efcf712ef27afb8cd` (container file), log `headless_261215-181217`; P12 `%01110`, A = P13, B = P15 (relative +3), nothing attached, no wire.
*Coverage:* rows (z1 = first train, z2 = second train alone, each row, its twin and its release twin identical, faults 0): POS (Y 1) z1 −2; NEG (Y 0) z1 3; DIRL then DIRH z1 −2, z2 −2; `WRPIN #0`, mode, `WXPIN #0` z1 −2, z2 −2; long repository then mode, `WXPIN #0` z1 −2, z2 3. "Kept" is not a carried-over count: a count that survived DIRL would have read −4, and z2 = −2 equals a fresh Y 1 count while the other row's +3 shows z2 can show a cleared Y. **Not separated:** which of the three steps of the long-repository row (the repository `WRPIN`, a DIRH and run in it, the DIRL) clears Y. **not tested:** modes other than `%01110`; Y bits other than Y[0]; other intermediate modes.
*Controls:* + leg POS reads 3 A rises less 5 B rises = −2 (L104); − leg NEG reads 3 (L105); control: words, stamps (paths 4), no pad fault, P13 and P15 low before and after, IN low in reset, every construction's z1 = the Y 1 count (L106-L107).
*Support:* repeated (3 runs in one load; row, twin and release twin identical); re-derived by two readers; the first run's lines for this arm read identically (first reader §1), repeatability only.
*Verdicts:* execution completed · observation KEPT (DIRL), KEPT (`WRPIN #0`), CLEARED (other mode in between) · conformance not applicable
*Status:* accepted
*How proven:* `BV-10-rerun2.md` §3 (K), §7.6; `BV-10-rerun2-second-read.md` §5; log `headless_261215-181217`, L98-L110 (raw L99-L103, legs L104-L105, control L107, verdicts L108-L110).
*Result:* `VERDICT g5-4 K DIRL: KEPT (z2 the Y 1 count)`, `K WRPIN-0: KEPT`, `K OTHER-MODE: CLEARED (z2 the Y 0 count; D2: z1 was the Y 1 count and every pad read back)` (L108-L110); raw `long repository, then mode, WXPIN #0 | z1 -2 z2 3 faults 0` (L103).

### EF-352 · An `RDPIN` with a pin count of one added (P8 with ADDPINS 1, over two long repositories with IN high) lowered both INs and returned P8's long, with C = 0 (P8's bit 31); an `RDPIN` on P8 alone lowered P8's IN only; an `RQPIN` over the span lowered neither and read P8's long — `CONFIRMED`
*KB:* `language/pasm2/rdpin.yaml`; `language/pasm2/rqpin.yaml`; `language/pasm2/akpin.yaml` (`:5`, the span is documented for `AKPIN` only); `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml` (`:22-26`, the repository's Z, IN and reset lines).
*Kind:* characterization
*Relation to the documents:* silent. SD:62 lists WRPIN, WXPIN, WYPIN and AKPIN as working on a span and not RDPIN; CSV:174 says `RDPIN` reads "smart pin S[5:0]" and gives no span; CSV:240-243 give the span form for the four only (program header). The served `rdpin.yaml` and `rqpin.yaml` say nothing of a span. Related to EF-138 and EF-269 (a SETQ separated from the instruction is not applied; not exercised here).
*Applicability:* as EF-348: `test-bv-10-counters` re-run 2 `.bin` 28,443 bytes SHA-256 `fe486faeafcc855dd97c733818a0675edbedd7655cac763efcf712ef27afb8cd` (container file), log `headless_261215-181217`; P8 and P9 as long repositories (WXPIN with DIR high; `$1234_0032` in P8, `$8765_0033` in P9), IN high on both before every row; nothing attached, no wire. The Group A run of this arm used P32 and P33, which this board does not break out, and is void; this is the arm's only valid result.
*Coverage:* rows, each run, its twin and its release twin identical: `RDPIN span` D `$1234_0032` C 0, INs 3 → 0; `RDPIN #8` (P8 alone) D `$1234_0032` C 0, INs 3 → 2 (P8 lowered, P9 high); `AKPIN span` INs 3 → 0; `RQPIN span` D `$1234_0032` C 0, INs 3 → 3; none INs 3 → 3. D is neither P9's long, nor V32 OR V33 (`$9775_0033`), nor V32 AND V33 (`$0224_0032`). C = 0 agrees with P8's bit 31 (SD:3727: C is a flag or the MSB of Z). The C = 1 on the AKPIN and none rows is a stale carry from an earlier `testp` in the engine, not a pin flag, and is not claimed. **Not separated:** "first pin", "lowest-numbered pin" and "the pin D names" (P8 is all three in a two-pin span). **not tested:** spans of more than two pins; SETQ spans; modes other than the long repository.
*Controls:* + leg AKPIN span lowers both INs (L117); − leg RDPIN #8 lowers P8's IN, leaves P9's high, reads P8's long (L118); control: words, stamps (paths 5), both INs high before, both longs read back after, no instruction leaves both INs high (L119-L120).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation SPAN-ACKED; D FIRST-PIN; C 0 · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* `BV-10-rerun2.md` §3 (R), §7.7; `BV-10-rerun2-second-read.md` §6; log `headless_261215-181217`, L111-L122 (raw L112-L116, legs L117-L118, control L120, verdict L121, sub-reading L122).
*Result:* `VERDICT g4-14 R: SPAN-ACKED; D FIRST-PIN; C 0` (L121); raw `RDPIN span | D $1234_0032 C 0 IN before 3 after 0` (L112), `RDPIN #8 | … IN before 3 after 2` (L113).

### EF-353 · In asynchronous transmit (`%11110`, 8 clocks per bit, an 8-bit word) an `RDPIN` with `WC` first read busy clear 85 clocks after the `WYPIN`'s issue for `$55` and `$AA` (93 for a 9-bit word); in the cog's issue frame that is 4 clocks after the issue offset of a `DRVH` whose edge would end the stop bit: an issue-frame statement, not a pad time — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml` (`:19-20`, `:44`, the busy flag; `:40` IN).
*Kind:* characterization
*Relation to the documents:* consistent in sign with SD:4694-4705 and with the served `:44` ("C = 0 means the transmission has completed"): busy clears at or after the stop bit's end in the issue frame; not contradicted. The From-Chip hint behind VO-J-095 (busy clears before the last bit ends) is neither supported nor refuted: the RDPIN-issue-to-sample delay and the smart pin's output delay against a plain `OUT` are unmeasured, and the pad-to-Z delay could be 4 or 12 clocks on the same 8-clock grid (second read R4-U1: with 12, busy would clear one bit period before the stop bit ends in the pin's own frame; with 4, with it). The served "can be polled starting three clocks after the WYPIN" is not tested (k starts at 20). VO-J-095 stays open.
*Applicability:* `test-bv-11-async-serial` re-run 4 `.bin` 30,819 bytes SHA-256 `03751068a5048ebedb9720ab70986a28d1edf21596c767ca6945eeabcc51b48c` (container file `bench/build/test-bv-11-async-serial.bin`, mtime 23:58:29 = the run's build; the size equals `run-summary.md` line 511; source `tests/test-bv-11-async-serial.spin2` at `1bc2715d`, `tests/` clean), log `headless_261216-000123`, 2026-12-16 00:01; Rev C P2 Edge (N = 1), 200 MHz, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless, RAM load; P4 transmitter (plain output in STEP rows), P5 the plain monitor (A = relative −1); no other pin touched; nothing attached, no wire. The block read of this load works on silicon (pointer register, hub dump and clock lines equal in every dump; 128 of 128 capture bytes written); log whole (104 report lines claimed and counted, no `[CUT]`).
*Coverage:*
- k is the `RDPIN`'s issue offset in clocks from the base `WYPIN`'s issue clock; f the start bit's first capture sample (one sample per clock, XINIT at T0); edge0 the capture sample of a plain `DRVH`'s pad edge issued on the `WYPIN`'s clock (113).
- BASE (`$55`, 8 bits): kClr 85, f 114, stop end sample f + 80 = 194, cEnd = 194 − 113 = 81, E = cEnd − kClr = −4 (issue clocks). TWIN 86 / 115 (steps 1 / 1), REL 85 / 114 (0 / 0), edge0 twin +1, release 0. + leg POS (9 bits) kClr 93 = BASE + 8; − leg NEG (`$AA`) kClr 85, f 114 = BASE's. The pad lane steps 113 .. 120 for k = 0 .. 7 and the P4 lane equals it.
- **not tested:** other word lengths than 8 and 9 bits; other bit periods; the pad time of the busy clear (Lr, the output stage).
*Controls:* K0 (words equal their decoded values; every capture ran out), K1, K2, K-STAMP and K-FRAME held (L74-L78, L90); idle H before and after in every row; the sweeps straddle (C changes 1), one frame offset, whole pad alike at every k and run (L79-L83); + and − legs held (L91-L92).
*Support:* single load; 3 fresh-cog runs agree on every long, twins 1 / 0; re-derived by two readers; no earlier valid measurement (Group A, re-run 2 and re-run 3: no data, the block-read defect).
*Verdicts:* execution completed · observation BUSY-CLEAR-AFTER-STOP-END-ISSUE, E = −4 issue clocks · conformance not applicable
*Status:* accepted
*How proven:* `analysis/RERUN-4.md` §3 (arm B), §3.2; `RERUN-4-second-read.md` (test-bv-11-async-serial, finding R4-U1); log `headless_261216-000123`, L85-L93 (sweeps L79-L83, verdict L93).
*Result:* `VERDICT VO-J-095 B: BUSY-CLEAR-AFTER-STOP-END-ISSUE (E = -4: in the cog's issue frame, the first RDPIN reading busy clear issues after a DRVH whose edge would end the stop bit; not a pad time)` (L93); `BASE: start f 114 ; the stop end, f + FRAME8, sample 194 ; edge0 113 ; cEnd 81 ; kClr 85 ; E = cEnd - kClr = -4 (issue clocks)` (L86).

### EF-354 · A `WYPIN` into an asynchronous-transmit buffer that already holds a waiting word replaces the waiting word: with `$55`, `$33` and `$0F` written in turn (the third while the second waited), the frames `$55` then `$0F` were sent, one bit period apart, and `$33` never — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml` (`:19`, `:22-26`, the single-stage buffer; `:40`).
*Kind:* characterization
*Relation to the documents:* the served page names a single-stage buffer and says IN rises as each word advances from it; it is silent on a `WYPIN` into a full buffer. Newly measured; the Silicon Doc lines the program cites (SD:4696, :4700-4705) describe gapless sending only.
*Applicability:* as EF-353: `test-bv-11-async-serial` re-run 4 `.bin` 30,819 bytes SHA-256 `03751068a5048ebedb9720ab70986a28d1edf21596c767ca6945eeabcc51b48c` (container file), log `headless_261216-000123`; P4 transmitter, P5 the plain monitor; nothing attached, no wire.
*Coverage:* U_ARM (w1 `$55`, w2 `$33`, w3 `$0F`): offsets matched w1 2, w1-w2 0, w1-w3 1, w1-w2-w3 0, located start 114, idle before H and after the last stop H, every long alike in every run. w1 alone matches at two offsets in U_ARM and U_POS because `$55`'s frame is a fully alternating pattern (the second read), not a defect. D2 shown: P4 IN at X+22 = 1 (w1 advanced, so w2 entered an empty buffer), busy at X+48 = 1, IN at X+52 = 0 (no word advanced since w2's `WYPIN` acknowledged IN); w1's frame ends at least 22 clocks after w3's `WYPIN`. **not tested:** other word sets; other bit periods; a `WYPIN` into the buffer after the shifter has emptied.
*Controls:* + leg U_POS (w1, w2) sends both gapless at one offset (L109); − leg U_NEG (w1 alone) one offset, no second frame, the pad after its stop at one level (L110); control K0, K1, K2 and K-STAMP held (L111).
*Support:* single load, one bit period; re-derived by two readers; D2 shown.
*Verdicts:* execution completed · observation REPLACED · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §3 (arm U), §3.2; `RERUN-4-second-read.md` (test-bv-11-async-serial, arm U); log `headless_261216-000123`, L104-L112.
*Result:* `VERDICT g3 16 U: REPLACED (frames w1, w3 at one offset, the pad after w3's stop at one level: the WYPIN into the full buffer replaced the waiting word)` (L112).

### EF-355 · In ADC raw-bitstream mode (X `%11_0101`, P4 on GIO) a `WYPIN` after the `WXPIN` sets the sample period to Y mod 512, with Y = 512 giving 512 and Y = 0 also 512 (printed only): Y = 32, 100, 511, 512 gave 32, 100, 511, 512 and Y = 600, 2000, 16383 gave 88, 464, 511; SINC3 at Y 320 gave 320, and SINC2 sampling with one WYPIN value (100) gave 32 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (`:21-22`, `:62`, "replaces it with the value in Y[13:0]"); `architecture/smart_pins.yaml` (`:561`, `:645`); `language/pasm2/wypin.yaml` (`:44-45`).
*Kind:* characterization · conformance
*Relation to the documents:* **contradicts** SD:4387 and the served pages in raw bitstream mode above 512 (register F-742): all say that for X[5:4] > %00 a WYPIN after the WXPIN replaces the period with the arbitrary value in Y[13:0]. It holds at Y = 32, 100, 511, 512 and in SINC3 at 320 (the documents' own example). Not measured, so inference only: SINC2 filtering and SINC3 above 512, and the external-clock mode `%11001` (`smart-pin-11001-adc-external-clock.yaml`). The From-Chip hint behind VO-J-092 ("sinc_raw_mode_counter_9_bits") is supported for the raw mode.
*Applicability:* `test-bv-12-adc-internal` re-run 4 `.bin` 37,415 bytes SHA-256 `217a68013c521a4028205f307d0cb909803b97f6d9c5696baf68c79623610e50` (container file `bench/build/test-bv-12-adc-internal.bin`, mtime 23:58:29 = the run's build; the size equals `run-summary.md` line 512; source `tests/test-bv-12-adc-internal.spin2` at `1bc2715d`, `tests/` clean), log `headless_261216-000127`, 2026-12-16 00:01; Rev C P2 Edge (N = 1), 200 MHz, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless, RAM load; arm Y on P4 (ADC GIO input, configured in reset), pins P4 to P15 only in the program, none above P31; nothing attached, no wire. The block reads work on silicon (pointer register equals the buffer address, hub dump alike in every dump, 128 of 128 capture bytes written); log whole (186 report lines claimed and counted, no `[CUT]`).
*Coverage:* periods between IN rises 2 to 7 (five periods per row, all equal, 0 timeouts, twin and release twin equal), measured with `WAITSE1` and `GETCT` stamps: control raw X only 32; Y 0 → 512; 32 → 32; 100 → 100; 511 → 511; 512 → 512; 600 → 88; 2000 → 464; 16383 → 511; first rise from the base target = period + 32 on every row. Every raw value equals ((Y − 1) mod 512) + 1, 8 of 8 values. + leg SINC3 (X `%10_0101`, WYPIN 320): 320. **not tested:** SINC2 filtering or SINC3 above 512 (R4-U3: whether the same wrap holds); the external-clock mode; WYPIN with DIR high; SINC2 sampling with other WYPIN values.
*Controls:* CONTROL Y (raw X only, periods 32, twins equal, no timeout), − leg the same rows, + leg SINC3 320, stamps `4` at every good row, paths 1, IN 0 in reset (L66-L67, L76-L79).
*Support:* single load of the program; 5 periods per value; re-derived by two readers; no earlier valid measurement (Group A, re-run 2 and re-run 3: no data).
*Verdicts:* execution completed · observation NOT-AS-SD-AT Y 600, 2000, 16383 (AS-SD at Y 32, 100, 511, 512) · conformance contradicts SD:4387 and the served pages in raw mode above 512
*Status:* accepted
*How proven:* `RERUN-4.md` §4 (arm Y), §4.2, §5.1; `RERUN-4-second-read.md` (test-bv-12-adc-internal, arm Y, "Disagreements with served claims"); log `headless_261216-000127`, L65-L89 (rows L66-L75, controls and legs L76-L79, sub-readings L80-L81, verdicts L82-L89).
*Result:* `VERDICT VO-J-092 Y 600: OTHER (period 88)`, `Y 2000: OTHER (period 464)`, `Y 16383: OTHER (period 511)`, `summary: NOT-AS-SD-AT Y 600 2000 16383` (L86-L89); `sub-reading Y 0 (no source gives its period): period 512` (L81).

### EF-356 · With X `%11_0101` (32-clock raw bitstream) on P4, IN first read high at f = 37 clocks after DIRH (f 36 low, exact), and an `AKPIN` issued 3 clocks before that f (at 34) already left the first window's IN low when read at F + 14, while one issued 4 clocks before (at 33) and earlier left it high — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (`:19-20`, `:69`, IN raised on a completed sample period); `language/pasm2/akpin.yaml`; `language/pasm2/testp.yaml`.
*Kind:* characterization · boundary-map
*Relation to the documents:* silent on when the first window ends after DIRH and on how close to it an acknowledge still clears IN (SD:4264, SD:3845-3854, SD:4389 are the lines the program cites). The offsets are in the cog's issue frame and the TESTP's start frame; the issue-to-effect offset is not measured, so no clock count is claimed beyond "issue frames" (R4-U7). Related to EF-357 (the first window ends 69 samples after DIRH at 64 clocks, a different frame; both are period + 5, not tested at another period, R4-U6).
*Applicability:* as EF-355: `test-bv-12-adc-internal` re-run 4 `.bin` 37,415 bytes SHA-256 `217a68013c521a4028205f307d0cb909803b97f6d9c5696baf68c79623610e50` (container file), log `headless_261216-000127`; arm F and arm L on P4 (ADC GIO, raw X 32), CAP-T on P10; nothing attached, no wire.
*Coverage:* arm F: IN of P4 at f = 2, 4 .. 75 (73 reads): 0 up to f 36 (34 reads), 1 from f 37, monotone, the previous f one clock earlier; the CAP-T pad knee on P10 is f 9. Arm L: F = 37, `AKPIN` at A = F − 16 .. F + 8, IN read at F + 14: `1111111111111000000000000` (A 21 .. 33 read 1; A 34 .. 45 read 0), first low at A = F − 3 = 34; sub-readings: AKPIN at F − 20 reads 1; the WRPIN-with-DIR-high form gives the same string. **not tested:** other X periods; other modes; SINC filtering windows in this frame.
*Controls:* arm F: + leg f 2000 reads 1, − leg (SINC2 8192, AKPIN at 200, TESTP at 206) reads 0, IN in reset 0 in every run (L96-L102); arm L: + leg (AKPIN at F + 12, read at F + 20) 0; − leg (read at F + 14, then AKPIN at F + 16) 1, twin 1, release twin 1 (L106, L109-L110); CAP-T held (L91-L94); stamps `4` at every good row.
*Support:* single load; twins and release twins agree; re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation KNEE-AT-F 37 exact; CLEARS-BEFORE-KNEE (F − A* = 3) · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §4 (arms F, L), §4.2; `RERUN-4-second-read.md` (test-bv-12-adc-internal, arms F and L, finding R4-U7); log `headless_261216-000127`, L95-L113.
*Result:* `VERDICT g5-9 F first IN rise after DIRH: KNEE-AT-F 37 (exact: f 36 reads low, one clock earlier)` (L103); `VERDICT g5-9 L acknowledge near the knee: CLEARS-BEFORE-KNEE (the first AKPIN that leaves IN low is issued at frame F - 3, before the first TESTP that reads IN high at F; cog issue frames)` (L113).

### EF-357 · The ADC period counter starts at DIRH, not at the pin's `WRPIN` or `WXPIN`: two SINC2-filtering pins (64 clocks, P4 and P5) set up 13 clocks apart and started by one DIRH ended their first windows on the same capture sample (157), 69 samples after the sample DIRH falls in (frame 0 = capture sample 64); a P5 whose four instructions came 13 clocks later ended its window 13 samples later — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (`:19-20`, `:220`).
*Kind:* characterization
*Relation to the documents:* silent on what starts the first period (SD:3854 says only that once DIR is raised the smart pin begins operating). The second read states the same offset as knee less DIRH's frame number, 157 − 24 = 133 (133 = 64 + 69, the 64 being frame 0's capture sample); one fact in two frames. Equal offset to arm F's 37 = 32 + 5 (EF-356): both are period + 5 in different frames, not tested at another period (R4-U6).
*Applicability:* as EF-355: `test-bv-12-adc-internal` re-run 4 `.bin` 37,415 bytes SHA-256 `217a68013c521a4028205f307d0cb909803b97f6d9c5696baf68c79623610e50` (container file), log `headless_261216-000127`; arm D on P4 and P5 (ADC GIO, SINC2 filtering X `%01_0110`), IN of both read by one streamer capture of {P5, P4}; nothing attached, no wire.
*Coverage:* CAP-S: C1 (P4 first, P5 13 clocks later) knees P4 73, P5 86 (twin 74, 87); C2 (P5 first) P4 86, P5 73; 13 samples each way, XFI 1, lane skew 0. APART (P4 `WRPIN` and `WXPIN` at frames 0 and 2, P5 at 13 and 15, one DIRH at 24, one `AKPIN` at 26): knees P4 157, P5 157, twins 158 / 158, release twins 157 / 157. − leg TOGETHER (span instructions): 157 / 157, B = 0. + leg SHIFT (P5's four instructions 13 later): 137 / 150 = B + 13. Sub-readings (printed only): IN 0 on both pins in reset in all 3 runs; a `WRPIN` of the reference to P5 with DIR high, with P4 acknowledged at 122, left the next knees at (221, 221, 0) in 3 of 3 runs, i.e. the WRPIN did not move P5's window phase. **not tested:** other periods; SINC3 or raw windows; the filter-accuracy start.
*Controls:* CAP-S held: each lane rises once, a DRVH 13 clocks later moves its pin's edge exactly 13 samples, twins +1, the capture ran out (L127); stamps paths 6; + leg SHIFT and − leg TOGETHER (L132-L133); words.
*Support:* single load; twins +1 and release twins 0; re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation STARTS-AT-DIRH (KD = B; + leg KD = B + 13) · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §4 (arm D), §4.2; `RERUN-4-second-read.md` (test-bv-12-adc-internal, arm D); log `headless_261216-000127`, L114-L136 (knees L122-L126, controls L127-L133, sub-readings L134-L135, verdict L136).
*Result:* `VERDICT g1 counter_starts_at_dir (SINC2 filtering, 64 clocks): STARTS-AT-DIRH (set up 13 clocks apart, started by one DIRH: the first windows end on the same clock, knees B apart; D2: the + leg held)` (L136); `APART: knees P4 157, P5 157; twin 158, 158; release twin 157, 157; XFI 1` (L124); `+ leg SHIFT: knees P4 137, P5 150` (L126).

### EF-358 · With a constant input (A = OUT high, P8, X 32) the first report after `DIRL` then `DIRH`, and after a fresh cog's start, differed from the previous start's in SINC3 and in SINC2 filtering in 3 of 3 runs; the computed samples from the first accurate report on were constant (`$0000_8000` and `$0000_0400`) and the first rise came 42 clocks after DIRH in every start — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (`:220`, a filter is accurate from its third (SINC2) or fifth (SINC3) sample; `:66`, the value before the first result is not documented).
*Kind:* characterization
*Relation to the documents:* consistent with the served note that a filter is accurate only from its third (SINC2) or fifth (SINC3) sample (SD:4394, :4396), and adds that the first report differs from one start to the next, and that start 1's first report itself differs between three fresh-cog runs. **Cause not separated** (R4-U3, R4-U4): integrator state surviving `DIRL`, `WRPIN #0` and a new cog, against a different window phase. The one small first report (`$0E46`, SINC3 run 1 start 1) is also the first use of P8's ADC since the operator's power-cycle (the operator's statement; the logs cannot show it).
*Applicability:* as EF-355: `test-bv-12-adc-internal` re-run 4 `.bin` 37,415 bytes SHA-256 `217a68013c521a4028205f307d0cb909803b97f6d9c5696baf68c79623610e50` (container file), log `headless_261216-000127`; arm S on P8 (A = its OUT bit high, a constant input), nothing attached, no wire.
*Coverage:* OUT high, DIRH, 9 reports; `DIRL` 200 clocks; start 2; `DIRL` 1,000 clocks; start 3. First reports (start 1, start 2, start 3), SINC3: run 1 `$0000_0E46 $0162_1447 $064F_6FC7`, run 2 `$0506_06F7 $0556_5247 $024E_2B87`, run 3 `$0799_A80F $04E5_BC47 $012C_FCC7`; SINC2: run 1 `$0688_E873 $0013_E195 $0057_1D55`, run 2 `$0017_969D $0017_9B95 $0066_7C95`, run 3 `$001B_84C9 $001B_5595 $0075_DBD5`. Start 2's first report differs from start 1's in 3 of 3 runs in both modes; start 3's first report also differs from start 1's (no, no, no). Report stamps 32 apart in every start. + leg: start 2 with A low differs from start 1 in every run. **not tested:** other X; other pins; PINCLEAR, a power cycle, a long pause (VO-J-179 asks).
*Controls:* CONTROL S: report stamps exactly 32 apart in every start, row and run, no timeout, words, T0 stamps; − leg: the computed samples equal within and between starts 1 and 2 in every run (L146-L151, L156-L161).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation FIRST-REPORT-DIFFERS (SINC3), FIRST-REPORT-DIFFERS (SINC2 filtering) · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §4 (arm S), §4.2, §6 U-3; `RERUN-4-second-read.md` (test-bv-12-adc-internal, arm S, finding R4-U4); log `headless_261216-000127`, L142-L162.
*Result:* `VERDICT g1 sinc3_integrators S3 (SINC3): FIRST-REPORT-DIFFERS (start 2's first report differs from start 1's in every run; values above)` (L152) and the same for `S2 (SINC2 filtering)` (L162).

### EF-359 · Measured against each pin's own constant-input rails (Z0 = 0 and Z1 = 8,192 on all 12 pins), the on-chip GIO and VIO references of P4 to P15 differed from pin to pin: pin-mean GIO spanned 325 counts and VIO 255.5 counts, 6.0 % and 4.7 % of the 5,394-count mean VIO − GIO span, more inside a four-pin group than between groups — `CONFIRMED`
*KB:* `application-notes/p2an001-single-pin-instrumentation-adc.yaml` (`:100`, "The pin-to-pin spread is unknown"); `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml`.
*Kind:* characterization
*Relation to the documents:* the served `:100` is about an external-voltage spread; this entry measures the on-chip references against themselves, in counts, with no voltage implied, so it narrows that sentence and does not contradict it (register F-747; VO-X-002, the external-voltage spread, stays open). Related to EF-024 (single-pin GIO about 20.5 k and VIO 108 k of 131,072 = 15.6 % and 82.4 %: inside this run's pin-to-pin range of 15.3 % to 19.3 % and 82.1 % to 85.2 %) and to EF-231 (8-bit GIO 45 and VIO 214 of 255 = 17.6 % and 83.9 %; this run's means 17.7 % and 83.6 % of the rails' span).
*Applicability:* as EF-355: `test-bv-12-adc-internal` re-run 4 `.bin` 37,415 bytes SHA-256 `217a68013c521a4028205f307d0cb909803b97f6d9c5696baf68c79623610e50` (container file), log `headless_261216-000127`; arm SP on P4 to P15 (three groups of four), SINC2 sampling X `%00_1100` (4,096 clocks), A = OUT low and high for Z0 and Z1; nothing attached, no wire; one chip.
*Coverage:* 4 reads × 3 runs = 12 reads per pin. Z0 0 .. 0 and Z1 8,192 .. 8,192 on all 12 pins. GIO per pin: P4 1381..1382, P5 1399..1401, P6 1485..1486, P7 1523..1525, P8 1568..1569, P9 1576..1577, P10 1497..1499, P11 1383..1384, P12 1250..1253, P13 1503..1504, P14 1396..1398, P15 1459..1460 (pooled 1,250 .. 1,577, 0.153 .. 0.193 of 8,192); VIO per pin P4 6724..6725 up to P9 6979..6981 (pooled 6,724 .. 6,981, 0.821 .. 0.852). Each pin's 12 reads lie within 3 counts of each other. All 66 GIO pin pairs have disjoint read sets, 64 of 66 VIO pairs (P10 and P13, P6 and P15 share a count). Largest gaps: GIO 323 counts (P12 max 1,253 below P9 min 1,576), VIO 254 (P4 max 6,725 below P9 min 6,979). Widest within-group range of pin means: 252 (GIO, group P12–P15) and 196 (VIO, group P8–P11); group means range 104 (GIO) and 59 (VIO). FLOAT mean less (GIO + VIO)/2: −3 to +28 counts (printed only). The bracket Z0 < GIO < (Z0 + Z1)/2 < VIO < Z1 holds at every pin and every read. **not tested:** an external voltage; other chips; temperature; VIO.
*Controls:* CONTROL SP: the two-rail bracket at every pin, read and run, no timeout, words, T0 stamps; + leg every pin's 12 GIO reads below its 12 VIO reads; − leg every pin's Z1 reads share a value with every other pin's, and every pin's Z0 reads too (L183-L187).
*Support:* repeated (12 reads per pin in one load); re-derived by two readers. Filed narrower than the first read's "on half the pin pairs" and its GIO maximum of 1,569 (P9's range, printed at L181, reaches 1,577); the second read's pooled GIO maximum of 1,586 is not in the log, which prints 1,577.
*Verdicts:* execution completed · observation PINS-DIFFER for GIO (gap 323 counts) and for VIO (gap 254 counts), counts of one chip · conformance not applicable
*Status:* accepted
*How proven:* `RERUN-4.md` §4 (arm SP), §4.2, §5.3; `RERUN-4-second-read.md` (test-bv-12-adc-internal, arm SP); log `headless_261216-000127`, L163-L192 (ranges L179-L182, controls L183-L187, sub-readings L188-L190, verdicts L191-L192).
*Result:* `VERDICT g1 adc_per_pin_spread GIO: PINS-DIFFER (P12's 12 reads all below P9's; gap 323 counts of the 13-bit sample; N=1, Rev C)` (L191); `… VIO: PINS-DIFFER (P4's 12 reads all below P9's; gap 254 counts …)` (L192); `sub-reading GIO: widest within-group range of pin means 252 counts; group means range 104 counts` (L189).

### EF-360 · With P5 reading P4's DAC pad (`P_DAC_990R_3V`, swept 0 to 255 to 0) through its Adj input in Adj Schmitt (`P_SCHMITT_B_FB`), IN first read high at DAC code 161 on the rising sweep and last read high at code 86 on the falling sweep, a hysteresis of 75 codes, the same in 3 of 3 runs (codes of the DAC ladder, not volts) — `CONFIRMED`
*KB:* `architecture/io_pin_timing.yaml` (`:207-212`, "Schmitt-trigger switching thresholds, and hysteresis in millivolts" not documented); `architecture/pin-drive-configuration.yaml` (`:98`, the logic / Schmitt / comparator family); `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_schmitt_b_fb` `:582`).
*Kind:* characterization
*Relation to the documents:* silent on a Schmitt trip point and a hysteresis (as EF-258: DS:1105 lists the mode, DS:2163 gives one logic threshold band). Compared at filing with EF-221, EF-247, EF-054, EF-055, EF-105 and EF-071: none reads a pad threshold or an Adj route, so none overlaps. It fills the Adj Schmitt gap named in EF-258's not-tested list. Observation, not a claim of equality: EF-258's Pin Schmitt on P2's own pad tripped at 163 and 88 (H 75) and this Adj route at 161 and 86 (H 75), a different pin pair and DAC source. Group A's TS result was void (its finder failed its legs) and was never filed; this is re-run 2 alone.
*Applicability:* `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file `bench/build/test-bv-13-pad-and-dac-no-wire.bin`, mtime 18:09:59 = the run's build; the size equals `run-summary.md` line 336; source `tests/test-bv-13-pad-and-dac-no-wire.spin2` at `f47e9e69`, `tests/` clean), log `headless_261215-181450`, 2026-12-15 18:14; Rev C P2 Edge (N = 1), 200 MHz, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless, RAM load; pins P4 to P11 (P15 read only through INA); P4 a 990 ohm DAC (DIR high, OUT low, ADC off), P5 the reader; nothing attached, no wire; log whole (145 report lines claimed and counted, no `[CUT]`). 1 code = VIO / 255 nominal; DAC linearity and offset unstated.
*Coverage:* each step waits 2,000 clocks, then 16 reads; U = the first code that reads high on the way up, Dn = the lowest code that still reads high on the way down. TS: U 161.00, Dn 86.00, H 75.00 in each run; ends 0/16/16/0; band 0/0 (no step read 1 to 15 of 16); one crossing per half; sum 4,240 = 16 × (512 − 161 − 86). Every step read all 0 or all 16, so the resolution is one code. 75 / 255 = 0.294 of VIO nominal. **not tested:** the Adj Schmitt with the reader driving or DIR high; other pins and groups; other DACs; a second board; VIO and temperature; other sweep rates; absolute volts.
*Controls:* BRACKET TL: Adj Logic reads 0 at code 0 and 16 at code 255 in both halves (L61); TS control: Adj Schmitt does the same (L66); finder legs (digital stand-in, P5 reading P6's pad as P6 drives code ≥ K, which does not test the Adj analog route): SNP reads U 160.00 and Dn 96.00 exactly (H 64) and SN U = Dn = 128.00, every run (L62-L63); TD (EF-361) reads U = Dn at three levels on the same route, so no generic sweep lag; CAP-T held (L49); words (L42-L43). The finder does not exclude a lag specific to the Adj Schmitt analog path.
*Support:* repeated (3 runs in fresh cogs; stability under one condition, no added coverage); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation HYSTERESIS: H = 75.00 codes in every run · conformance not applicable (documents silent)
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (T), §7.1; `BV-13-rerun2-second-read.md` §2; log `headless_261215-181450`, L51-L73 (rows L52-L60, bracket and finder L61-L66, verdict L67).
*Result:* `VERDICT g1-thr TS: HYSTERESIS (H >= 2 codes in every run); run 1 U 161.00 Dn 86.00 H 75.00; run 2 U 161.00 Dn 86.00 H 75.00; run 3 U 161.00 Dn 86.00 H 75.00` (L67); raw `TS Adj Schmitt: | run 1 U 161.00 Dn 86.00 ends 0/16/16/0 band 0/0 cross 1/1 sum 4240 | …` (L57).

### EF-361 · The same route (P5 reading P4's DAC pad) in Adj > D (`P_LEVEL_B_FBP`) tripped at the DAC code equal to D, rising and falling, at D = `$40`, `$80` and `$C0` (U = Dn = 64, 128, 192; spread 0, within one code), and Adj Logic tripped at code 121 both ways, in 3 of 3 runs — `CONFIRMED`
*KB:* `architecture/pin-drive-configuration.yaml` (`:98`); `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_level_b_fbp` `:608`, `p_logic_b_fb` `:556`); `architecture/io_pin_timing.yaml` (`:207-212`).
*Kind:* characterization
*Relation to the documents:* silent on where a level comparator trips against its reference (DS:1122 lists Adj > D; as EF-259). Compared at filing with EF-221, EF-247, EF-054, EF-055, EF-105 and EF-071: no overlap. Agrees with EF-259 (Pin > D and Pin > Adj tripped at the reference's own code on P2's own pad) on another route. Adj Logic's 121 is the code EF-258's Pin Logic row read (121.00 on P2's own pad); 121 = 474 per mille of 255 lies inside the DS:2163 band (codes 77 .. 178) and 6.5 codes below 127.5; an observation, not a conformance claim. Group A's TD result was void and was never filed.
*Applicability:* as EF-360: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P4 the 990 ohm DAC, P5 the reader; nothing attached, no wire.
*Coverage:* TD rows `Adj > $40`, `$80`, `$C0`: U 64.00 / 128.00 / 192.00 and Dn the same in every run; ends 0/16/16/0, band 0/0, sums 6,144 / 4,096 / 2,048; U − D and Dn − D are 0.00 at all three. Every step read 0 or 16 of 16, so the trip lies in (D − 1, D] codes of P4's ladder: an offset in (−1, 0] code, not exactly zero. Ladder errors common to P4's ladder and the comparator's cancel; a comparator offset and a ladder mismatch of opposite sign could cancel at all three levels. TL (Adj Logic): U = Dn = 121.00 in every run. **not tested:** levels other than `$40`, `$80`, `$C0`; trips near the rails; a step finer than one code; other pins; absolute volts.
*Controls:* TD + leg TF1 (DAC `$FF`, Adj > `$80`) reads 16 of 16 at all 512 steps, sum 8,192; − leg TF0 (DAC `$00`) reads 0 at all 512 steps, sum 0 (L64-L65); finder legs SNP and SN exact (L62-L63); bracket TL (L61); CAP-T held.
*Support:* repeated (3 runs in fresh cogs); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation OFFSET-CONSTANT: U − D spread 0 at `$40`, `$80`, `$C0` in every run · conformance not applicable
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (T), §7.2; `BV-13-rerun2-second-read.md` §2; log `headless_261215-181450`, L51-L73 (rows L52, L58-L60, legs L61-L65, verdict L68, sub-readings L69-L72).
*Result:* `VERDICT g1-thr TD: OFFSET-CONSTANT (U - D spread <= 2 codes in every run); D $0000_0040 U - D per run 0.00 0.00 0.00; D $0000_0080 U - D per run 0.00 0.00 0.00; D $0000_00C0 U - D per run 0.00 0.00 0.00` (L68); raw `TL Adj Logic: | run 1 U 121.00 Dn 121.00 …` (L52).

### EF-362 · With P6 driven by `DRVH` and P7 reading its pad through the Adj input in Adj Logic, `P_SYNC_IO` on P7 did not move the first-high knee (f 9 with and without, exact); Adj Schmitt gave f 9 and Adj > `$80` f 12 — `CONFIRMED`
*KB:* `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_sync_io` `:647`, "Select synchronous I/O"); `architecture/io_pin_timing.yaml` (`:84-106`).
*Kind:* characterization
*Relation to the documents:* the Silicon Doc v35 figure for adjacent-pin input, Clocked (`%00101MMMMMMMM`, p. 79) draws a flip-flop between the receiver and IN; no document states what it costs in clocks on a read route (DS:1139 names the Clocked bit). Not a conflict: no whole clock was seen at 200 MHz, which does not show the flip-flop absent. (Corrected 2026-12-18; the entry had said the documents are silent.) Compared at filing with EF-221, EF-247, EF-054, EF-055, EF-105 and EF-071: no overlap. "Same knee" means no one-clock shift on this pin pair at 200 MHz, not that `P_SYNC_IO` does nothing: a driver-side effect is not excluded, and arm S (EF-364) shows the instrument sees one clock of `P_SYNC_IO` on an own-pin read.
*Applicability:* as EF-360: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P6 the driven pin (`DRVH`), P7 the reader; nothing attached, no wire.
*Coverage:* f = clocks from `DRVH`'s start to `TESTP`'s start, f = 2, 4 .. 27. w0 Adj Logic knee f 9 (f 8 reads 0); w1 Adj Logic + `P_SYNC_IO` knee f 9; w2 Adj Schmitt knee f 9; w3 Adj > `$80` knee f 12 (f 11 reads 0); every sweep monotone, no mark. Sub-readings: Adj Schmitt less Adj Logic 0; Adj > `$80` less Adj Logic 3, which is not separated into the comparator's latency and the pad edge reaching a higher threshold (128 against 121 codes). P7's Adj Logic knee equals P8's own-pad `TESTP` knee (EF-363), so the Adj route adds no clock over an own-pad read at this resolution. **not tested:** other pin pairs; `P_SYNC_IO` on the driver.
*Controls:* + leg f 200 reads 1 and − leg `DRVL` at f 27 reads 0 on w0 to w3, every run (L79-L81); CAP-Y held (L46); stamps `4`, paths 2 (L82); P7 and P6 read 0 before every row (L83).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation SAME-KNEE (f 9 and f 9) · conformance not applicable
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (Y), §7.3; `BV-13-rerun2-second-read.md` §3; log `headless_261215-181450`, L74-L85.
*Result:* `VERDICT g1-dly Y: P_SYNC_IO on the ADJ input against without: SAME-KNEE (knees f 9 and f 9)` (L84); `sub-reading Y Adj Schmitt knee less Adj Logic knee: 0 (knees f 9 and f 9); Adj > $80 knee less Adj Logic knee: 3 (knees f 9 and f 12)` (L85).

### EF-363 · After `DRVH` on P8 (nothing attached), `TESTP` first read P8 high at f = 9 clocks from `DRVH`'s start and `TESTB INA` at f = 10 (both exact), `INA` one clock after `TESTP` — `CONFIRMED`
*KB:* `architecture/io_pin_timing.yaml` (`:67-73` output latency three clocks, `:84-91` an INx read three clocks old, `:98-106` a TESTP read two clocks old).
*Kind:* characterization
*Relation to the documents:* agrees in the difference: the served three-clock INx age against the two-clock TESTP age gives one clock, as measured (the program's own sub-reading line cites SD:1997 and SD:2005). The absolute f = 9 and f = 10 are in the instruction-start frame and are not compared with a documented figure. Compared at filing with EF-221, EF-247, EF-054, EF-055, EF-105 and EF-071: no overlap (EF-247's frame is `GETCT` after `DRVH`, a different instrument).
*Applicability:* as EF-360: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P8 only (INA bit 8); nothing attached, no wire. The INA bit read is P8's, not the constant-1 P15 bit (CAP-OWN reads 0 and 10 at the two levels).
*Coverage:* w0 `TESTP` knee f 9 (f 8 reads 0); w1 `TESTB INA` knee f 10 (f 9 reads 0); monotone, no mark. This is "`DRVH` to first visible high through this read route", not the pad's own propagation; both reads share the same output delay, so the INA less TESTP figure is the read-side constant. **not tested:** other pins; INB; other drive modes.
*Controls:* R + leg f 200 reads 1 on both; − leg `DRVL` at f 27 reads 0; control CAP-OWN, stamps `4` (paths 4), P8 read 0 before every row by `TESTP` and `INA` (L91-L95).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation KNEE at f 9 (TESTP) and f 10 (TESTB INA), exact · conformance agrees with the served read-latency difference, as far as tested
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (R and S), §7.4; `BV-13-rerun2-second-read.md` §4; log `headless_261215-181450`, L86-L102 (raw L87-L88, verdicts L100-L101, sub-reading L102).
*Result:* `VERDICT g2-23 R: TESTP P8: KNEE at f 9 (exact: the f before it reads 0, one clock earlier)` and `TESTB INA: KNEE at f 10 (exact: …)` (L100-L101); `sub-reading R INA knee less TESTP knee (SD:1997 three clocks, SD:2005 two): 1 (knees f 9 and f 10)` (L102).

### EF-364 · `P_SYNC_IO` on a pin that drives and reads itself (P8) moved `TESTP`'s first-high knee from f 9 to f 10 and `INA`'s from f 10 to f 11 — `CONFIRMED`
*KB:* `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_sync_io` `:647`); `architecture/io_pin_timing.yaml` (`:84-106`).
*Kind:* characterization
*Relation to the documents:* the Silicon Doc v35 figure for Logic, Clocked (`%00001MMMMMMMM`, p. 78) draws a flip-flop on each side, OUT to DRIVE and receiver to IN, so this pin's read-back passes both; no document states their cost in clocks on a read-back. (Corrected 2026-12-18; the entry had said the documents are silent.) One pin drives and reads, so the shift is the sum of any output-side and input-side clocking and cannot be placed; arm Y (an input-side change on a neighbour, EF-362) read 0 and this arm read +1, on different pins and routes, so the data do not say which side carries the shift. Compared at filing with EF-221, EF-247, EF-054, EF-055, EF-105 and EF-071: no overlap.
*Applicability:* as EF-363: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P8; nothing attached, no wire.
*Coverage:* w0 `TESTP` knee f 9, w1 `INA` f 10, w2 `TESTP` with `P_SYNC_IO` f 10, w3 `INA` with `P_SYNC_IO` f 11, each f before reading 0, monotone. **not tested:** other pins; the sync bit on an input-only pin read by `TESTP`.
*Controls:* S + leg (w0 and w2 read 1 at f 200), − leg (`DRVL` at f 27 reads 0), control CAP-OWN, stamps paths 2, P8's TESTP reads 0 before every row (L96-L99).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation LATER-KNEE by 1 (TESTP f 9 to f 10; INA f 10 to f 11) · conformance not applicable
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (R and S), §7.5; `BV-13-rerun2-second-read.md` §4; log `headless_261215-181450`, L86-L104 (raw L87-L90, verdict L103, sub-reading L104).
*Result:* `VERDICT g5-8 S: TESTP read-back with P_SYNC_IO against without (one pin: the shift is the sum of any output and input clocking): LATER-KNEE by 1 (knees f 9 and f 10)` (L103); `sub-reading S INA knee with P_SYNC_IO less without: 1 (knees f 10 and f 11)` (L104).

### EF-365 · With P10 a plain pin (DIR high) and `P_INVERT_OUTPUT` set, the odd pin P11 in TT `%10` (OTHER drives it) read NOT of P10's OUT bit (0 with OUT 1 and 1 with OUT 0), not NOT of P10's inverted pad — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`:370`, "OTHER = even pin's NOT output state (differential source)"; `behavior_by_context.smart_pin_off`); `language/spin2/symbols/spin2-builtin-symbols-complete.yaml` (`p_invert_output` `:1193`).
*Kind:* characterization
*Relation to the documents:* the served `:370` says an odd pin's OTHER is the even pin's NOT output state without saying whether that is the OUT bit or the pad after the polarity stage; this entry measures it for a plain even pin: the OUT bit, before `P_INVERT_OUTPUT`. Not a conflict. Compared at filing with EF-221, EF-247, EF-054, EF-055, EF-105 and EF-071: no overlap.
*Applicability:* as EF-360: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P11 (TT `%10`, read on its own pad), P10 the even pin, P9 (A +1) reading P10's pad, P15 the INA default bit; nothing attached, no wire.
*Coverage:* static rows, pre = post in every row, 3 runs equal. Bits: 1 P11, 2 P10, 4 P9 (= P10's pad), 8 P15. inv0 OUT0 `9` (P11 1, P10 0, P9 0); inv0 OUT1 `14` (P11 0, P10 1, P9 1); inv1 OUT1 `8` (P11 0, P10 0, P9 0); inv1 OUT0 `15` (P11 1, P10 1, P9 1). If P11 followed the inverted pad it would read the opposite on both inverted rows. Bit 8 is P15's INA bit (never driven or configured): it read 1 in all 24 row-reads of the routes that do not read P8, at both levels; no verdict reads it, and its cause is recorded as unexplained, not chased. O1 and O2 differ in DIR as well as in mode (O1's P10 has DIR high on every row; O2's reset rows have DIR low), so together they are not a clean test of OUT against smart output at one DIR. **not tested:** the even pin's pad driven by something other than OUT; TT `%11`.
*Controls:* + leg inv 0: OUT 0 gives P11 1 and OUT 1 gives P11 0 (L110); − leg P11 TT `%00` reads 0 (L111); control CAP-O, and P9 reads P10's pad as OUT inverted by `P_INVERT_OUTPUT` on every O1 row (L112); words (L42-L43).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation FROM-OUT · conformance not applicable (the served line does not say which)
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (O), §7.6; `BV-13-rerun2-second-read.md` §5; log `headless_261215-181450`, L105-L119 (rows L106-L107, legs and control L110-L112, verdict L113).
*Result:* `VERDICT g1-oth O1: FROM-OUT (P11 = NOT P10's OUT, before P_INVERT_OUTPUT)` (L113).

### EF-366 · With P10 in transition mode (smart pin on, TT `%01`) the odd pin P11 in TT `%10` followed P10's smart output (or its pad), not its OUT bit: P11 read 1 with P10 in reset and with OUT 1 or 0, and 0 with P10's output high whether OUT was 0 or 1 — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`:370`); `architecture/smart-pins/smart-pin-00101-transition-output.yaml`.
*Kind:* characterization
*Relation to the documents:* as EF-365 (the served `:370` says "NOT output state"; for a smart even pin that is the smart output or the pad). The two cannot be separated: with the output enabled they are the same level. Compared at filing with EF-221, EF-247, EF-054, EF-055, EF-105 and EF-071: no overlap.
*Applicability:* as EF-365: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P10 transition mode TT `%01`, P11 TT `%10`, P9 reading P10's pad; nothing attached, no wire.
*Coverage:* reset OUT1 `9` and reset OUT0 `9` (P11 1, P10's IN 0, P9 0); smart-high OUT0 `14` and OUT1 `14` (P11 0, P10's IN 1, P9 1); − leg `8`. If P11 followed OUT it would read 0 on reset OUT 1 and 1 on smart-high OUT 0; it read 1 and 0. The reset rows show P10's pad at 0 although P10 is undriven there (an observation, not a test of a floating pad). Sub-reading O3 (printed only): P10 rises at f 9 and P11 falls at f 9, difference 0. **not tested:** other smart modes of the even pin.
*Controls:* + leg reset OUT 0 gives P11 1 and smart-high OUT 1 gives P11 0 (L114); − leg P11 TT `%00` reads 0 (L115); control CAP-O, P9 reads P10's pad, P10's IN reads 0 on the reset rows and 1 on both smart-high rows, pre and post (L116).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation FROM-SMART-OUTPUT · conformance not applicable
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (O), §7.7; `BV-13-rerun2-second-read.md` §5; log `headless_261215-181450`, L105-L119 (legs L114-L116, verdict L117, sub-reading L119).
*Result:* `VERDICT g1-oth O2: FROM-SMART-OUTPUT (P11 = NOT P10's smart output (or P10's pad): 1 with it low and OUT 1, 0 with it high and OUT 0)` (L117).

### EF-367 · In DAC modes `%00001`, `%00010` and `%00011` (990 ohm DAC, TT `%00`, OUT low, ADC off), P4's IN first read high 5 clocks after the period's nominal end after DIRH: at periods 16, 24 and 40 in `%00001` and in `%00010`, and at 256 and 512 in `%00011` (f − P = 5 in all eight configurations, exact) — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml` (`:31`, `:37`); `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml` (`:49-50`, `:56`); `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` (`:26`, `:52`, `:60`).
*Kind:* characterization · boundary-map
*Relation to the documents:* agrees with SD:3925, :3940, :3957 (IN is raised at each period completion) and adds the timing: EF-221 showed the rises arrive but did not measure them against the period. Compared at filing with EF-221, EF-247, EF-054, EF-055, EF-105 and EF-071: consistent with EF-071 (OUT does not run the ADC at TT `%00`), which is the condition here; EF-221 is extended by the timing; no overlap with the others. A constant 5 over a factor of 32 in P excludes a delay proportional to P; it does not separate the DIRH-to-counter-start delay from the IN-to-`TESTP` read delay (`TESTP` is a 2-clock read, SD:2005), nor say whether the counter starts at DIRH. The same period + 5 offset appears in EF-356 and EF-357 (different frames).
*Applicability:* as EF-360: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P4 `P_DAC_990R_3V` with the smart mode, configured in reset, DIRH at frame 0, `TESTP` of P4's IN at f = P − 8 .. P + 16; nothing attached, no wire.
*Coverage:* first IN high at f 21, 29, 45 for P 16, 24, 40 in `%00001` and in `%00010`, and at f 261 and 517 for P 256 and 512 in `%00011`; each f before reads 0, each sweep monotone. + leg f 2P + 40 reads 1 in all eight configurations, − leg held in reset reads 0. **not tested:** `%00011` at P 16 to 40; `%00001` and `%00010` at 256 and 512; periods not multiples of 256 for `%00011`; TT `%01` or OUT high (EF-368 reads Z there).
*Controls:* IN 0 in reset before every row, stamps paths 1, words (L130-L131); + and − legs held for each mode (L132-L139).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation TRACKS-PERIOD, knee f − P = 5 for each of the three modes · conformance agrees with SD:3925, :3940, :3957 as far as tested
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (D1), §7.8; `BV-13-rerun2-second-read.md` §6; log `headless_261215-181450`, L120-L140 (raw L121-L128, legs L129, controls L130-L131, verdicts L134, L137, L140).
*Result:* `VERDICT g3-20 D1 %00001: TRACKS-PERIOD, knee f - P = 5; knee f - P per P: P 16: 5 P 24: 5 P 40: 5` (L134), `%00010` the same (L137), `%00011 … P 256: 5 P 512: 5` (L140).

### EF-368 · At `%00010` with TT `%01`, OUT high, X 256 and Y `$8080` (P4), the `RQPIN` and `RDPIN` values read about 206 clocks after DIRL, with IN low, equalled the value read before DIRL in each of 3 runs (127, 126, 128 of 256); with OUT low (ADC off) the counts read 0 — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml` (`:44-47` z_register, `:56` reset state).
*Kind:* characterization
*Relation to the documents:* silent on Z after DIRL (SD:3946 says DIRL resets the pin; the served `:56` gives IN 0 and Y captured in reset). Agrees with EF-071 and EF-221 on the on and off of the ADC (OUT high at TT `%01` runs it; OUT low does not). **Below EF-221's range, unexplained and not chased:** EF-221 read OUT high at TT `%01` as 129 .. 133 of 256 (50.4 % to 52.0 %), another pin and day; the counts here are 126 .. 128 (49.2 % to 50.0 %); the program does not gate on them. Compared at filing with EF-247, EF-054, EF-055 and EF-105: no overlap.
*Applicability:* as EF-360: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P4 `%00010` TT `%01` (`P_DAC_990R_3V | P_DAC_DITHER_RND | P_TT_01`); nothing attached, no wire.
*Coverage:* DIRH, IN, `AKPIN`, IN, `RQPIN` z1a, z1b 24 clocks later, IN, DIRL, IN, IN about 206 clocks after DIRL, `RQPIN` z2, `RDPIN` z3. OUT high: flags 15 / 15 / 15 (both rises seen, IN 1 just before DIRL, IN 1 right after DIRL, IN 0 just before z2), z1a = z1b = z2 = z3 per run (127, 126, 128; the runs differ by up to 2, marked `*`, and the verdict compares within a run). OUT low: z1b = z2 = z3 = 0. The read right after DIRL shows IN still 1, so reset does not lower IN at once; the gate reads IN at about 206 clocks, where it is 0. z2 and z3 were read inside X = 256; a longer wait was not run. The counts are not placed against the run's own GIO and VIO and are not claimed as a level. **not tested:** other X; the other DAC modes; the Z value in the first clocks after DIRL.
*Controls:* + leg both IN rises arrive and z1b in 1 .. 255 in every run (L143); − leg OUT low, both rises arrive, z1b = 0 (L144); control IN 0 in reset before DIRH, 1 just before DIRL and 0 just before z2, words (L145).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation KEPT (z2 = z3 = z1b in every run) · conformance not applicable
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (D2), §7.9; `BV-13-rerun2-second-read.md` §7; log `headless_261215-181450`, L141-L146.
*Result:* `VERDICT g3-20 D2: KEPT (z2 = z3 = z1b in every run, read with IN low after DIRL: the pin was in reset)` (L146); raw `OUT high 15/15/15*, z1a 127/126/128*, z1b 127/126/128*, z2 127/126/128*, z3 127/126/128*; OUT low: flags 15/15/15, z1b 0/0/0, z2 0/0/0, z3 0/0/0` (L142).

### EF-369 · P10 read high during a pin-enabled streamer command (`XINIT`) and low during the buffered no-pin command (`XCONT`) that followed it, in 3 of 3 runs; with the buffered command also pin-enabled it read high in the same window, and with both commands pin-disabled it read low throughout — `CONFIRMED`
*KB:* `architecture/streamer/overview.yaml` (`:121-125` a buffered command begins seamlessly; `:126-128` DAC overrides and pin outputs cease at count 0); `language/pasm2/xinit.yaml`; `language/pasm2/xcont.yaml`.
*Kind:* characterization
*Relation to the documents:* silent on the pin level during a buffered command that has pin output disabled (the cited SD:1311, SD:1327, SD:1401, SD:1439 give the command word and the pin-enable bit). Limit: B's window starts where A's ends, so "cleared at the hand-over" and "cleared at A's end" are the same instant; the registered meaning is "pins read low during a no-pin command that follows a pin command". Compared at filing with EF-221, EF-247, EF-054, EF-055, EF-105 and EF-071: no overlap.
*Applicability:* as EF-360: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P10 the streamer pin read by its own `TESTP`; nothing attached, no wire.
*Coverage:* mid A / mid B / after B per run: HA (pins on in A, off in B) 1 / 0 / 0; HNA (pins off in both) 0 / 0 / 0; HB (pins on in both) 1 / 1 / 0; the XCONT stamp less the XINIT stamp 10 / 10 / 10. **not tested:** other pins; other command lengths and rates; a no-pin command after a command with a different pin set.
*Controls:* + leg HA mid A reads 1 (L149); − leg HNA mid A and mid B read 0 (L150); control CAP-O, HB mid B reads 1, every after-B read 0, XCONT back within 100 clocks, P10 low before and after, stamps (L151-L152).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation CLEARED-AT-HANDOVER · conformance not applicable
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (H1), §7.10; `BV-13-rerun2-second-read.md` §8; log `headless_261215-181450`, L147-L153.
*Result:* `VERDICT g3-23 H1: CLEARED-AT-HANDOVER (mid B reads 0 in every run; D2: the + leg on the same row)` (L153); raw `H1 mid A / mid B / after B: HA 1/1/1 0/0/0 0/0/0; HNA 0/0/0 0/0/0 0/0/0; HB 1/1/1 1/1/1 0/0/0` (L148).

### EF-370 · `XSTOP` returned the cog DAC channel to the `SETDACS` level whichever level the streamer had driven: P8 (a cog-DAC pin, TT `%01`, read by P9 in Adj Logic) read high mid-stream and low after `XSTOP` with `SETDACS` 0 (HX1), and low mid-stream and high after with `SETDACS $FF` (HX2); a stream that ran out with no `XSTOP` (`SETDACS` 0) also read low after — `CONFIRMED`
*KB:* `architecture/streamer/overview.yaml` (`:126-128`); `architecture/streamer/dac-routing.yaml` (`:19`); `language/pasm2/xstop.yaml` (`:12`, an alias for `XINIT #0,#0`); `language/pasm2/setdacs.yaml` (`background_state`).
*Kind:* characterization
*Relation to the documents:* agrees with the served page that when the streamer stops all its DAC overrides cease (`overview.yaml:126-128`) and that `SETDACS` sets the background level the streamer overrides (`setdacs.yaml`); the measurement shows the pad back at the `SETDACS` level, not the streamer's last value. Related to EF-054 and EF-055 (a cog DAC drives with TT `%01`). Compared at filing with EF-221, EF-247, EF-105 and EF-071: no overlap.
*Applicability:* as EF-360: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P8 with TT `%01` (the engine cog's DAC channel), P9 reading it in Adj Logic; nothing attached, no wire.
*Coverage:* bits at sd / mid / post per run: HX1 `8` / `1` / `0` (SETDACS 0, stream high); HX2 `24` / `0` / `1` (SETDACS `$FF`, stream low; bit 16 is the sd level); HXN (`%dddd` 0000, no override) `8` / `0` / `0`; HXE (no `XSTOP`, SETDACS 0) `8` / `1` / `0`. The post levels are the opposite of the streamer's own on both HX rows. **not tested:** other channels than DAC0; other `SETDACS` values than 0 and `$FF`; a stop by running out of count with `SETDACS $FF`.
*Controls:* + leg HX1 mid 1, HX2 mid 0, HXE post 0 (L155); − leg HXN mid 0 (L156); control BRACKET (HX1 reads 0 and HX2 reads 1 at sd before `XINIT`), HXE mid 1, CAP-H, stamps (L157-L158).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation RESTORES-SETDACS · conformance agrees with `overview.yaml:126-128` as far as tested
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (H2), §7.11; `BV-13-rerun2-second-read.md` §8; log `headless_261215-181450`, L154-L159.
*Result:* `VERDICT g3-23 H2: RESTORES-SETDACS (D2: the + leg on the same rows)` (L159); raw `H2 at sd / mid / post: HX1 8/8/8 1/1/1 0/0/0; HX2 24/24/24 0/0/0 1/1/1; HXN 8/8/8 0/0/0 0/0/0; HXE 8/8/8 1/1/1 0/0/0 (sd bit is 16)` (L154).

### EF-371 · After the cog that had written `SETDACS $FF` was stopped, the pad of a DAC pin set to that cog's channel (TT `%01`, that cog's id) read low in 3 of 3 runs, and again 50 ms later; the same pin read high while the cog ran. An undriven pad is not excluded: no level is claimed for the channel after the stop — `CONFIRMED`
*KB:* `language/spin2/methods/cogstop.yaml`; `language/pasm2/setdacs.yaml` (`background_state`); `architecture/streamer/dac-routing.yaml`.
*Kind:* characterization
*Relation to the documents:* silent on a stopped cog's DAC channel. Related to EF-105 (a stopped cog's OUT and DIR no longer reach a pin) and to EF-054 and EF-055 (a cog DAC drives with TT `%01`). A pad that reads 0 after the stop could be a driven 0 or an undriven pad, and nothing in this run separates them (the one undriven-pad datum in the log, P15, is a different pin and mechanism). Compared at filing with EF-221, EF-247 and EF-071: no overlap.
*Applicability:* as EF-370: `test-bv-13-pad-and-dac-no-wire` re-run 2 `.bin` 35,439 bytes SHA-256 `eea241620bd403fe90add18e465c850fd9870454100bfe8a98c5fccde994e1fb` (container file), log `headless_261215-181450`; P8 TT `%01` on the engine cog's channel, read by P9; nothing attached, no wire.
*Coverage:* stop row r0 / r1 / r2 / COGCHK: 0 1 0 0 in all 3 runs; no-stop row 0 1 1 −1 in all 3 runs. r3, read 50 ms after r2 on the stop row, 0 0 0 (gates nothing). **not tested:** other channels or values; other cogs; the time before the stop completes.
*Controls:* + leg r0 0 and r1 1 on both rows, every run (L161); − leg the no-stop row's r2 reads 1 (L162); control COGCHK reads the engine stopped before the stop row's r2 and running at the no-stop row's, every handshake answered, CAP-H (L163).
*Support:* repeated (3 runs in one load); re-derived by two readers; no earlier valid measurement.
*Verdicts:* execution completed · observation R2-LOW (r2 reads 0 after the stop in every run) · conformance not applicable
*Status:* accepted
*How proven:* `BV-13-rerun2.md` §3 (H3), §7.12; `BV-13-rerun2-second-read.md` §8; log `headless_261215-181450`, L160-L165.
*Result:* `VERDICT g3-23 H3: R2-LOW (r2 reads 0 after the stop in every run; D2: r1 1 on the same run and the stop seen by COGCHK; an undriven pad is not excluded)` (L164); raw `H3 r0 / r1 / r2 / COGCHK: stop row | 0 1 0 0 | 0 1 0 0 | 0 1 0 0; no-stop row | 0 1 1 -1 | 0 1 1 -1 | 0 1 1 -1` (L160); `sub-reading H3 stop row, P9 50 ms after r2 (r3), per run: 0 0 0 (gates nothing)` (L165).

### EF-372 · An 8-pin streamer capture at one sample per clock (`XINIT` at the CT1 release) took sample 0 on the same grid as the later samples: a `DRVH` of P0 issued 7 clocks before `XINIT`'s start read high already in sample 0, one issued 6 clocks before first showed in sample 1, and the first high sample was max(0, d + 7) on all 22 rows tested (d = −40 to +40 clocks), in 3 of 3 fresh-cog runs — `CONFIRMED`
*KB:* `architecture/streamer/pin-capture.yaml`; `language/pasm2/xinit.yaml`; `language/pasm2/drvh.yaml`.
*Kind:* characterization
*Relation to the documents:* silent on the clock of the first sample. SD:1535 says the pins are read "Initially, and on each subsequent NCO rollover" and SD:1282 that `XINIT` issues immediately, zeroing the phase (as the program header quotes them); no served page gives the clock of sample 0 against `XINIT` (VO-J-164 search, 2026-12-06).
*Applicability:* Rev C P2 Edge, one board (N = 1), 200 MHz from the 20 MHz crystal, VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load. `test-bv-14-streamer-pins` `.bin` 34,691 bytes, SHA-256 `ce62dccebf350eb49771ab653e75269d8c17ee054862b9b470caa8bb7dab4fe4` (the container file `bench/build/test-bv-14-streamer-pins.bin`; its size equals the run summary's, and a rebuild on 2026-12-16 of the program as committed at `19258cef2`, with the same compiler, gave the same size and hash); log `headless_261215-160425`, 2026-12-15 16:04 (Group A); pins P0..P7 only, nothing attached by design. The program header as run carried no caution that it drives P0 high while P2 is driven low; a header comment added after the run is not part of the run's binary.
*Coverage:*
- d is the offset of the `DRVH` issue from `XINIT`'s start (negative = before). F-IN rows: d = −40, −12 to −4 (every clock), −2, 2, 4 to 12 and 40 (22 rows, each with a twin).
- Rows with e ≥ 2 (14 rows) give c' = e − d = 7, constant; d0 (the largest d whose sample 0 reads high) = −7 and the next d, −6, reads low in sample 0 and high in sample 1: the two are one clock apart, so the boundary is exact. All 22 rows satisfy e = max(0, d + 7).
- The capture control K (8 edge rows, d = 24 to 31) gives first high sample 31 to 38 = d + 7, so the same offset 7 on a separate row family.
- **not tested:** d = −3, −1, 0, 1, 3 (cannot be built); other NCO rates and capture widths; `XZERO` and `XCONT` starts. The 7 includes the cog's issue-to-pad lag and is not a pad time.
*Controls:*
- K held: static `$A5` and `$5A` exact in 64 of 64 samples, twins 64; an edge moved k clocks moves k samples; first edge sample 31, inside 1 to 47 (L41-L45).
- F-IN: + leg (d = −40: sample 0 reads high, e = 0) and − leg (d = 40: sample 0 low, a later sample high, e = 47) held; P0 low before and high after every row; XFI 200 clocks after every capture's `XINIT` (EF-195); stamps (L50-L53).
- Wire check (arbiter ruling Q5, 2026-12-16), from `headless_261215-160425`: L44 (K raw) prints the edge rows' INA[7:0] read after the edge as `$01` / `$01` (OR and AND over the rows), P0 high and P2 low, in 16 of 16 K edge rows; L49 (F-IN raw) prints the same `$01` / `$01` in 44 of 44 F-IN rows. P2 did not follow P0 where the two were driven differently, so the P0–P2 wire was not fitted during Group A.
*Support:* single-run (one load); 3 fresh-cog repeats per row that had to agree (program `RUNS = 3`; no `*` or `~` mark in the log); re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/BV-14.md` §2, §3, §9, §11 item 1) and an independent second reader (`.../BV-14-second-read.md` §1, §2); verdicts agree; no external agreement.
*Verdicts:* execution completed · observation ON-GRID (d0 −7, next d −6, c' 7) · conformance not applicable
*Status:* accepted
*How proven:* `test-bv-14-streamer-pins.spin2` arms K and F-IN; log `headless_261215-160425` L41-L45 (K), L47-L55 (F-IN rows, controls, legs, verdict); `BV-14.md` §2, §3; `BV-14-second-read.md` §1, §2.
*Result:* `F-IN d:first high sample -40:0 -12:0 -11:0 -10:0 -9:0 -8:0 -7:0 -6:1 -5:2 -4:3 -2:5 2:9 4:11 5:12 … 12:19 40:47`; `F-IN c' (sample index less d on the rows past sample 1) 7 from 14 rows, constant: yes; d0 (largest d sample 0 reads high) -7, first d it reads low -6; rows late 0, early 0, other 0`; `VERDICT F-IN g2-25: ON-GRID`.

### EF-373 · With the streamer outputting 32 immediate 1-bit values to P0 (`XINIT` D = `$4080_0040`, S all ones, one rollover per clock, 64 rollovers), a `TESTP` of P0 started 11 clocks after `XINIT`'s start first read high (10 clocks after: low), 2 clocks later than a `TESTP` after a plain `DRVH` first read P0 high (9 clocks after `DRVH`'s start; 8: low), in 3 of 3 fresh-cog runs; a `TESTP` difference in the cog's issue frame, not a pad time — `CONFIRMED`
*KB:* `architecture/streamer/modes-reference.yaml`; `language/pasm2/xinit.yaml`; `language/pasm2/testp.yaml`.
*Kind:* characterization
*Relation to the documents:* silent on the clock of the first output value after `XINIT` (VO-J-164 search, 2026-12-06; SD:1468 says each value is output in turn).
*Applicability:* as EF-372; arm F-OUT, log lines L56-L65; P0 driven low with DIR high before each row (EF-062).
*Coverage:* S all ones, `TESTP` g clocks after `XINIT`'s start at g = 2, 4 to 12, 16, 20, 24, 32, 40, 48, 56 (each with a twin): 0 through g = 10, 1 from g = 11 (exact: one clock apart); the pad knee on the `DRVH` path in the same run: 0 through g = 8, 1 from g = 9 (exact). The program also prints F = d0 + g* = 2 (EF-372's d0 = −7) and O = 11 − 9 = 2 as derived values; they assume `TESTP` and the capture see P0's pad at one lag, which nothing here measures, and are not claimed. **not tested:** other output modes and widths; rates other than one per clock; an output later than g = 56.
*Controls:* P0 low before every row, and low at 310 and at 1,020 clocks or more after `XINIT` (past the 64 rollovers), both reads agreeing; XFI after (EF-195); stamps (L59-L61). + leg (S all ones: the g = 16 to 56 rows read high through g = 56) and − leg (S = 0: P0 reads low at g = 2, 12, 40) held (L58, L62-L63). Wire check: as EF-372 (L44 and L49 of the same log: INA `$01` after the edge in 16 of 16 K edge rows and 44 of 44 F-IN rows; P2 did not follow P0, so no wire was fitted during Group A).
*Support:* single-run; 3 fresh-cog repeats per row that had to agree; re-derived by two readers (`BV-14.md` §4, §11 item 2; `BV-14-second-read.md` §2); verdicts agree.
*Verdicts:* execution completed · observation KNEE (first high g 11, the low g before it 10) · conformance not applicable
*Status:* accepted
*How proven:* arm F-OUT of the program of EF-372; log L56-L65; `BV-14.md` §4; `BV-14-second-read.md` §2.
*Result:* `pad g:P0 (DRVH, TESTP of P0 g clocks after its start) 2:0 4:0 5:0 6:0 7:0 8:0 9:1 10:1 11:1 12:1`; `F-OUT g:P0 … 2:0 4:0 5:0 6:0 7:0 8:0 9:0 10:0 11:1 12:1 16:1 … 56:1`; `VERDICT F-OUT g2-25: KNEE - first high g 11, the low g before it 10 (exact: one clock apart)`.

### EF-374 · In an 8-pin capture of 12 samples at one sample per 128 clocks (`WRFAST #0` first), every byte m was in hub RAM when read 64 + 128 m clocks after the release, 64 clocks after its sample, and byte m + 1 was not yet there; `GETPTR` less the buffer address read m + 1 at read m (1, 2, …, 12): in each of 3 rows — `CONFIRMED`
*KB:* `architecture/streamer/pin-capture.yaml`; `language/pasm2/wrfast.yaml`; `language/pasm2/getptr.yaml`.
*Kind:* characterization
*Relation to the documents:* silent on when a captured byte lands and on whether `GETPTR` moves in write mode: SD:1535 says `WFBYTE` operations record the pin data, SD:3120 that a `WAITX #20` lets "lingering FIFO data" be written, and CSV:352 only names `GETPTR` (as the program header quotes them).
*Applicability:* as EF-372; arm L (D = `$E08E_000C`, P0..P7 driven to `$A5`), log lines L66-L79.
*Coverage:* rows 0 to 2 (the capture, its twin, its release twin, every read one clock later): mask `$07FF_0FFF`, so bits 11 to 0 (all 12 bytes landed at their read) and bits 26 to 16 (bytes 0 to 10 also read as byte m − 1 about 250 clocks after their samples); byte m + 1 read at read m was `$0000_0000` (not landed) in every row; least CT1 lead 40, 40, 41 clocks against the 8-clock minimum. The landing bound is about 62 clocks after the sample at this rate (the read is 64 clocks after the sample less the first sample's offset of about 2), and no finer; it says how much earlier a byte lands only as "after its sample", because the reads are at one lag. **not tested:** one sample per clock, 16 or 32 pins, `WRFAST`'s block wrap and FBW; the hub read's own latency inside `RDBYTE`'s clocks.
*Controls:* K held; no byte lands ahead of its sample; pads `$A5` before and after; XFI after (EF-195); stamps (L72-L74). + leg (1,000 clocks after the capture bytes 0 to 11 read `$A5`, guard `$E7`) and − leg (`NOP` for `XINIT`: no read sees `$A5`, buffer stays `$E7`; row 3 mask `$0000_0000`) held (L75-L76). Wire check: as EF-372 (L44, L49 of the same log).
*Support:* single-run; 3 fresh-cog repeats per row that had to agree; re-derived by two readers (`BV-14.md` §5, §11 item 3; `BV-14-second-read.md` §3); verdicts agree.
*Verdicts:* execution completed · observation LANDS-EACH-SAMPLE; GETPTR-PER-SAMPLE (a sub-reading that gates nothing) · conformance not applicable
*Status:* accepted
*How proven:* arm L of the program of EF-372; log L66-L79; `BV-14.md` §5; `BV-14-second-read.md` §3.
*Result:* `row 0: byte m landed at read m (bits 11..0), byte m - 1 (bits 26..16) $07FF_0FFF, byte m + 1 landed at read m $0000_0000, bytes 0..11 $A5 after 12, guard 1, least CT1 lead 40` (rows 1, 2 alike); `GETPTR less the buffer: after WRFAST 0; at read m: 1 2 3 4 5 6 7 8 9 10 11 12`; `VERDICT L g3-22: LANDS-EACH-SAMPLE`.

### EF-375 · On an idle streamer, `XINIT #0,#0` and `XINIT $4000_0000` (count 0) raised no XFI at a read about 200 clocks and a read about 2,000 clocks after the command, in the row, its twin and its release twin, in 3 of 3 runs, while the count-1 forms (`XINIT #1`, `XINIT $4000_0001`) raised it by the first read — `CONFIRMED`
*KB:* `language/pasm2/xinit.yaml` (`:85`, "A count of 0 stops the streamer"); `language/pasm2/pollxfi.yaml`; `architecture/streamer/overview.yaml` (`count_field.zero`).
*Kind:* characterization
*Relation to the documents:* silent. SD:2182 says XFI is "Set whenever the streamer runs out of commands" and does not say whether a count of 0 does; the served `xinit.yaml` says a count of 0 stops the streamer.
*Applicability:* as EF-372; arm W-Z, log lines L80-L88; each engine starts with `XSTOP` and a `POLLXFI` that clears a flag a previous cog left (EF-149).
*Coverage:* two commands with count 0 (`#0,#0`, and `$4000_0000` = immediate 1-pin, e = 0), each with row, twin and release twin; XFI read about 200 clocks and about 2,000 clocks after the command. The absence is stated only for that window: a raise later than the second read, or a raise that clears itself before the first read, is not excluded, and a count of 0 read as a long count would also read 0. The count-1 rows read 0 at the second read because the first `POLLXFI` cleared the flag, as designed. **not tested:** a count-0 command behind a running or buffered command; `XZERO` and `XCONT` with count 0; other modes.
*Controls:* pre-check (XFI reads 0 200 clocks after each engine's clear) 0 in every row; stamps (L82-L83). − leg (`NOP`: no XFI at either read) and + legs (`#1` and `$4000_0001` raise XFI in all three rows) held (L84-L85, L87). Related: EF-195's XN arm read no XFI for about 2,026 clocks after `XINIT #0,#0` on an idle streamer (the case repeated here); `$4000_0000` has no earlier entry. Wire check: as EF-372 (L44, L49 of the same log).
*Support:* single-run; 3 fresh-cog repeats per row that had to agree; re-derived by two readers (`BV-14.md` §6, §11 item 4; `BV-14-second-read.md` §4); verdicts agree. The second reader's narrower wording is filed: the evidence is "no XFI within about 2,000 clocks", not "never".
*Verdicts:* execution completed · observation NO-XFI within about 2,000 clocks for both count-0 commands · conformance not applicable
*Status:* accepted
*How proven:* arm W-Z of the program of EF-372; log L80-L88; `BV-14.md` §6; `BV-14-second-read.md` §4.
*Result:* `W-Z XFI (row, twin, release twin at about 200 clocks / the same at about 2,000; pre-check): #0,#0 0 0 0 /0 0 0 (0); $4000_0000 0 0 0 /0 0 0 (0); #1 1 1 1 /0 0 0 (0); $4000_0001 1 1 1 /0 0 0 (0); NOP 0 0 0 /0 0 0 (0)`; `VERDICT W-Z g4-22 XINIT #0,#0: NO-XFI - no XFI within about 2,000 clocks, in any row, at either read` and the same for `XINIT $4000_0000`.

### EF-376 · (W1) An 8-pin capture `XINIT` of 16 samples issued after `RDFAST #0` wrote none of the 16 buffer bytes, where the same capture after `WRFAST #0` wrote all 16; the command ran (XFI set) and `GETPTR` did not move (0 against 16). (W2) An `RFBYTE` output `XINIT` (8 pins, one byte per 128 clocks) issued after `WRFAST #0` left INA[7:0] at `$00` at reads 1 to 7 (192 clocks and more after `XINIT`), where after `RDFAST #0` the same command gave `$A5`; in 3 of 3 runs — `CONFIRMED`
*KB:* `language/pasm2/wrfast.yaml`; `language/pasm2/rdfast.yaml`; `language/pasm2/rfbyte.yaml`; `architecture/streamer/pin-capture.yaml`.
*Kind:* characterization
*Relation to the documents:* silent on the wrong FIFO mode: SD:1458-1460 name `RDFAST` for read modes and `WRFAST` for write modes and say nothing of what a command does in the other (VO-J-167 search, 2026-12-06).
*Applicability:* as EF-372; arms W1 (D = `$E08E_0010`) and W2 (D = `$A08E_0008`), log lines L89-L104; W2 starts with P0..P7 driven low (DIR high) and the buffer filled with `$A5`.
*Coverage:*
- W1: bytes 0 to 15 reading `$A5` after the capture: RDFAST 0, WRFAST 16, RDFAST then `NOP` 0; guard intact (`$E7`) in all three; XFI 1 1; GETPTR moved 0 / 16 / 0.
- W2: INA[7:0] reads 1 to 7 `$0000_0000` after WRFAST and `$A5A5_A5A5` after RDFAST (reads 0 to 3 and 4 to 7 printed as two longs); read 0 (64 clocks after the release) `$00` after WRFAST, printed only and not part of the claim; P0..P7 after the command's count `$0000_0000` and 1,000 clocks later `$0000_0000`; GETPTR moved 0 after WRFAST and 8 after RDFAST.
- "Zeros streamed" and "nothing output" read alike (the streamer's output is ORed with OUT, which is low). **not tested:** other output widths and LUT modes; a FIFO set for one mode and then the other in one cog; other capture widths.
*Controls:* K held; P0..P7 `$A5` before (W1) and 0 before (W2); XFI after the + leg's command (EF-195); stamps show the `XINIT` ran (L90-L91, L98-L99). + legs (W1: after WRFAST all 16 bytes read `$A5`, guard `$E7`; W2: after RDFAST reads 1 to 7 read `$A5`) and − legs (W1: RDFAST then `NOP` leaves the buffer `$E7`; W2: WRFAST then `NOP`, reads 1 to 7 read 0) held (L92-L93, L100-L101). Wire check: as EF-372 (L44, L49 of the same log).
*Support:* single-run; 3 fresh-cog repeats per row that had to agree; re-derived by two readers (`BV-14.md` §6, §11 item 5; `BV-14-second-read.md` §4); verdicts agree. The second reader's wording is filed: reads 1 to 7 only, read 0 not claimed.
*Verdicts:* execution completed · observation NOTHING-WRITTEN (W1); NO-DATA-ON-PINS (W2) · conformance not applicable
*Status:* accepted
*How proven:* arms W1 and W2 of the program of EF-372; log L89-L104; `BV-14.md` §6; `BV-14-second-read.md` §4.
*Result:* `W1 bytes 0..15 $A5: RDFAST 0, WRFAST 16, RDFAST NOP 0; guard 1 1 1; XFI 1 1; GETPTR moved 0 16 0`; `W2 INA[7:0] reads 0..3, 4..7: WRFAST $0000_0000 $0000_0000; RDFAST $A5A5_A5A5 $A5A5_A5A5; WRFAST NOP $0000_0000 $0000_0000; XFI 1 1; GETPTR moved 0 8`; `VERDICT W1 g4-22: NOTHING-WRITTEN`; `VERDICT W2 g4-22: NO-DATA-ON-PINS`.

### EF-377 · After `SETSCP #$44` (block 1) from block 0 (`SETSCP #$40`), a `GETSCP` started 4 clocks after `SETSCP`'s start read block 1 (`$8877_6655`) and one started 2 clocks after read block 0 (`$4433_2211`); every later offset tested (5 to 13, 20, 40, 80, 160 clocks) read block 1 and no read returned neither block; the offset 3 cannot be built, so the switch lies in (2, 4], not exact — `CONFIRMED`
*KB:* `language/pasm2/setscp.yaml`; `language/pasm2/getscp.yaml`; `architecture/streamer/modes-reference.yaml` (`adc_modes`).
*Kind:* characterization
*Relation to the documents:* silent on the latency of `SETSCP`: the served `setscp.yaml` says D[6] enables the SCOPE data pipe and D[5:2] selects the 4-pin block it carries (VO-J-166 search, 2026-12-06).
*Applicability:* as EF-372; arm S-L, log lines L105-L115. The pipe is fed by P0..P7 as long-repository smart pins written by `WXPIN` (low bytes `$11`, `$22`, … `$88`), so block 0 (P0..P3) reads `$4433_2211` and block 1 (P4..P7) `$8877_6655`; no ADC is involved.
*Coverage:* 15 offsets f = 2, 4 to 13, 20, 40, 80, 160 (f = 3 cannot be built), each with a twin: f = 2 reads block 0, f = 4 and every later f reads block 1; 200 and 2,000 clocks after each f read, all rows read block 1. **not tested:** block 1 to block 0, other blocks, `SETSCP` from a disabled pipe, the instant within `GETSCP`'s 2 clocks at which it samples.
*Controls:* the `RQPIN` assemblies read block 0 and block 1 at 200 clocks after the `WXPIN`s and again at the row's end (32 of 32 rows); `GETSCP` read block 0 at 200 and 2,000 clocks after `SETSCP #$40` in every row; stamps (L110-L112). + leg (2,000 clocks after each sweep row's f read, and 200 clocks after it on the f = 160 rows, `GETSCP` reads block 1) and − leg (`NOP` for the second `SETSCP`, f = 2 and 160: block 0 throughout) held (L113-L114). Wire check: as EF-372 (L44, L49 of the same log).
*Support:* single-run; 3 fresh-cog repeats per row that had to agree; re-derived by two readers (`BV-14.md` §7, §11 item 6; `BV-14-second-read.md` §5); verdicts agree.
*Verdicts:* execution completed · observation KNEE, first f reading block 1 = 4, the f before it (2) read block 0, not exact · conformance not applicable
*Status:* accepted
*How proven:* arm S-L of the program of EF-372; log L105-L115; `BV-14.md` §7; `BV-14-second-read.md` §5.
*Result:* `S-L f:GETSCP at f (0 B0, 1 B1, 2 neither) 2:0 4:1 5:1 6:1 7:1 8:1 9:1 10:1 11:1 12:1 13:1 20:1 40:1 80:1 160:1`; `VERDICT S-L g1: KNEE - first f reading block 1 4, the f before it read block 0 2 (not exact: f = 3 cannot be built)`.

### EF-378 · `SETSCP` with D[6] = 0 left `GETSCP` returning the previous block's bytes: after `SETSCP #$00` and `SETSCP #$04` (block field 0 and 1) `GETSCP` read block 0's old bytes (`$4433_2211`) 1,000 and 2,000 clocks after the `SETSCP` and again about 200 and about 1,260 clocks after block 0's source longs were changed to `$CCBB_AA99` (while `RQPIN` of block 0 read the new value), where `SETSCP #$40` (D[6] = 1) tracked the change (`$CCBB_AA99`), in 3 of 3 runs — `CONFIRMED`
*KB:* `language/pasm2/setscp.yaml`; `language/pasm2/getscp.yaml`; `architecture/streamer/modes-reference.yaml` (`adc_modes`).
*Kind:* characterization
*Relation to the documents:* silent on what the pipe carries when D[6] = 0 (the served `setscp.yaml` says only that D[6] enables the pipe; VO-J-166 search, 2026-12-06).
*Applicability:* as EF-377; arm S-H, log lines L116-L125.
*Coverage:* V = `$00` and `$04` (the arm), `$40` (+ leg), `$44` (− leg); with V = `$04` the block field 1 changed nothing (block 0 held, not block 1). Reads: h0 (200 and 1,200 clocks after `SETSCP #$40`), h1 and h1b (1,000 and 2,000 clocks after `SETSCP V`), h2 and h2b (about 200 and about 1,260 clocks after the `WXPIN`s that change block 0). **not tested:** other values of D[5..2] with D[6] = 0; holding longer than 2,000 clocks; a pipe read by a scope capture mode rather than `GETSCP`.
*Controls:* h0 = block 0 at both reads; the `RQPIN` assemblies read block 0, block 1 and the new block 0 (`$CCBB_AA99`) at both reads, every row; stamps (L120-L121). + leg (V = `$40`: h1 = h1b = old block 0, h2 = h2b = `$CCBB_AA99`) and − leg (V = `$44`: h1 = h1b = h2 = block 1) held (L122-L123). Wire check: as EF-372 (L44, L49 of the same log).
*Support:* single-run; 3 fresh-cog repeats per row that had to agree; re-derived by two readers (`BV-14.md` §7, §11 item 7; `BV-14-second-read.md` §5); verdicts agree. It is not a clear: the held bytes are the old block's, not zero.
*Verdicts:* execution completed · observation HOLDS for V = `$00` and V = `$04` · conformance not applicable
*Status:* accepted
*How proven:* arm S-H of the program of EF-372; log L116-L125; `BV-14.md` §7; `BV-14-second-read.md` §5.
*Result:* `S-H V $00: h0 $4433_2211 $4433_2211, h1 $4433_2211, h1b $4433_2211, h2 $4433_2211 $4433_2211; … block 0 after the change $CCBB_AA99 $CCBB_AA99` (V `$04` identical); `S-H V $40: … h2 $CCBB_AA99 $CCBB_AA99`; `VERDICT S-H g1 SETSCP #$00: HOLDS` and `VERDICT S-H g1 SETSCP #$04: HOLDS`.

### EF-379 · A SINC2 Goertzel command issued after a SINC1 command ran its first clock in SINC2 with its own term: after 8 SINC1 clocks at +c and N2 SINC2 clocks at −c, the deltas were d2 = c − c(N2 − 1)(N2 − 2)/2 and d3 = (1 − N2)c at N2 = 4 and 7 on both channels (4 of 4 cells; the values an old-mode first clock would give were not read), in 3 of 3 runs — `CONFIRMED`
*KB:* `architecture/streamer/dds-goertzel.yaml`; `language/pasm2/getxacc.yaml`.
*Kind:* characterization
*Relation to the documents:* silent on the mode of the first clock of a new command (VO-J-168 search, 2026-12-06); related: the served `dds-goertzel.yaml` says a burst's last term is added on the first clock of the next burst (EF-070).
*Applicability:* as EF-372; arm G, log lines L126-L137: P3 driven low, every LUT long `$2513_0000`, one rollover per clock, each burst an `XINIT`, `WAITX 4,000` and `POLLXFI`; every delta is between idle `GETXACC` reads (EF-069).
*Coverage:* c from the run's own calibration: CAL X −1216 (64c, c = −19) and Y −2368 (c = −37). N2 = 4: X d2 38, d3 57; Y 74, 111. N2 = 7: X 266, 114; Y 518, 222 (each equal to the formula). An old-mode first clock would give d2 = c − cN2(N2 − 1)/2 and d3 = −N2·c: X 95 / 76 (N2 4), 380 / 133 (N2 7); Y 185 / 148 and 740 / 259 — none read. d1 = 7c and d4 = 0 as required. Values are in units of the run's own measured c. **not tested:** `XCONT` into SINC2 with no gap; other terms; P3 high; lengths other than 4 and 7; an old-input first clock (excluded in EF-191 at a SINC1-to-SINC2 change).
*Controls:* CAL 64c, −64c, 0; LUT 512 of 512; P3 low; XFI after every burst; no missed XFI (L127-L133). + leg (from J = 0, SINC2 at −c for N clocks reads −cN(N − 1)/2: 114 and 38,304 on X for N = 4 and 64; a SINC2 zero burst −4Nc; SINC1 zero bursts −Nc and 0; N = 64 is EF-191's length with the sign inverted) and − leg (SINC1 +c × 8 then SINC1 −c × 4 read 7c, −2c, then −c and 0; EF-070) held (L134-L135). Wire check: as EF-372 (L44, L49 of the same log).
*Support:* single-run; 3 fresh-cog repeats per row that had to agree; re-derived by two readers (`BV-14.md` §8, §11 item 8; `BV-14-second-read.md` §6), the second reader recomputing every cell by hand; verdicts agree.
*Verdicts:* execution completed · observation FIRST-TERM at 4 of 4 cells, OLD-MODE-CLOCK 0 · conformance not applicable
*Status:* accepted
*How proven:* arm G of the program of EF-372; log L126-L137; `BV-14.md` §8; `BV-14-second-read.md` §6.
*Result:* `GT4 X -133 38 57 0 Y -259 74 111 0`; `GT7 X -133 266 114 0 Y -259 518 222 0`; `G cells (N2 4 and 7, X and Y): FIRST-TERM 4, OLD-MODE-CLOCK 0, neither 0`; `VERDICT G g2-16: FIRST-TERM`.

### EF-380 · RDPIN's Z on an async-transmit pin (`%11110`, 8-bit word, 8 clocks per bit), read at every issue offset k from the base `WYPIN`: Z read the written word at k = 20, then changed at k = 21, 29, 37, …, 85; the first eight changes were each a rotate right by one place (bit 0 re-entering at bit 31; `$55` gives `$8000_002A`, `$4000_0015`, … `$5500_0000`) and a 1 entered at the ninth (`$AA80_0000`; for `$AA`, `$D500_0000`); the ninth change first read at the k at which busy first read clear (85); shown for `$55` and `$AA`, with every k alike in 3 of 3 runs; a post-hoc reading of printed values, no pre-registered class — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml` (`:36-37`, "Not documented: the Z register in this mode"; `:44`); `language/pasm2/rdpin.yaml`.
*Kind:* characterization
*Relation to the documents:* silent: the served page says "Not documented: the Z register in this mode" and SD:4684-4715 give the busy flag only (VO-J-149 search, 2026-12-06). This entry fills that gap for one word length and one bit period (register F-748). The served `:44`, "C = 0 means the transmission has completed", is consistent with arm B of the same program (filed as EF-353) in the issue frame; no change.
*Applicability:* Rev C P2 Edge, one board (N = 1), 200 MHz from the 20 MHz crystal (`clkfreq $0BEB_C200` in the DIAG lines), VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load; `test-bv-11-async-serial` `.bin` 30,819 bytes, SHA-256 `03751068a5048ebedb9720ab70986a28d1edf21596c767ca6945eeabcc51b48c` (the container file `bench/build/test-bv-11-async-serial.bin`; its size equals the run summary's, and a rebuild on 2026-12-16 of the program at `1bc2715d`, with the same compiler, gave the same size and hash), log `headless_261216-000123`, re-run 4, 2026-12-16 00:01; pins P4 (transmitter) and P5 (A = rel −1 monitor) only, no wire on either.
*Coverage:* one run's printed values for BASE (`$55`) and NEG (`$AA`): each distinct Z with its first k, and Z at every k from 20 to 30 and from 81 to 89; the ten values of each word equal the rotate model (10 of 10 each: `$0000_0055`, `$8000_002A`, `$4000_0015`, `$A000_000A`, `$5000_0005`, `$A800_0002`, `$5400_0001`, `$AA00_0000`, `$5500_0000`, `$AA80_0000`). k is the RDPIN's issue offset in clocks from the base `WYPIN`'s issue clock (the cog issue frame). In that frame the ninth change and the first busy-clear read both fall at k = 85, so the coincidence is an issue-frame statement and not a pad time: the pad-to-Z delay (4 or 12 clocks, on the same 8-clock grid) is not fixed by this log, and with it whether busy clears at the stop bit's start or end in the pin's own frame. That this register is the transmit shifter is read from the values, not shown by another measurement. **not tested:** other word lengths and bit periods (the 9-bit word's Z is not printed; its busy-clear read is 93); RQPIN; the receiver's Z (arm V is void: its low 24 bits vary between runs).
*Controls:* none of its own: arm Z prints a sub-reading by design and has no leg. The rows are arm B's base and negative-leg rows, whose controls held (K0, K1, K2 with the pad edge at 113 + k for k = 0 to 7 and the release twin 113; K-STAMP: RDPIN stamp less target 6, WYPIN stamp 8; busy-clear kClr 85 in both words, 93 for the 9-bit + leg), and the block read of the same load landed (pointer register equal to the buffer address `$0000_6D60`; the hub dump the same in every DIAG block). "Every k's Z alike in every run: yes" (L97, L100).
*Support:* single load; 3 fresh-cog runs with every k's Z alike; only run 1's values are printed; re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/RERUN-4.md` §3 arm Z, §3.2) and an independent second reader (`.../RERUN-4-second-read.md` "Z g3 6 (printed)", R4-U1); neither names a class; the second reader's issue-frame limit is carried.
*Verdicts:* execution completed · observation the values as stated (no verdict printed) · conformance not applicable
*Status:* accepted
*How proven:* arm Z of `test-bv-11-async-serial.spin2` (rows of arm B); log L95-L102; `RERUN-4.md` §3; `RERUN-4-second-read.md` (BV-11, Z).
*Result:* `BASE word $0000_0055: Z values (first k): $0000_0055 (20) $8000_002A (21) $4000_0015 (29) $A000_000A (37) $5000_0005 (45) $A800_0002 (53) $5400_0001 (61) $AA00_0000 (69) $5500_0000 (77) $AA80_0000 (85) ; every k's Z alike in every run yes`; `NEG word $0000_00AA: Z values (first k): $0000_00AA (20) $0000_0055 (21) $8000_002A (29) … $AA00_0000 (77) $D500_0000 (85) ; every k's Z alike in every run yes`.

### EF-381 · The C flag of RDPIN and of RQPIN on the internal-clock ADC mode `%11000` (P4, X 32) read 0 in 16 of 16 reads in each of SINC2 sampling, SINC2 filtering and SINC3, at the pin's GIO reference and at its VIO reference (12 cells, 192 reads); Z[31] was also 0 in all of those reads, so they do not separate C as a mode flag from C as the MSB of Z — `CONFIRMED`
*KB:* `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (`:212`); `architecture/smart_pins.yaml` (`:463`); `language/pasm2/rdpin.yaml`; `language/pasm2/rqpin.yaml`.
*Kind:* characterization
*Relation to the documents:* silent: the served pages say "Not documented: the C flag of RDPIN in this mode" (`smart-pin-11000-adc-internal-clock.yaml:212`) and "Not documented: which of the two C is in most other modes" (`smart_pins.yaml:463`); SD:3727 gives C as a mode flag or the MSB of Z. The reads fill that gap for these three sub-modes (register F-749). Related, not extended: EF-230 read the Z bits of `%11010`, a different mode.
*Applicability:* Rev C P2 Edge, one board (N = 1), 200 MHz from the 20 MHz crystal (`clkfreq $0BEB_C200`), VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load; `test-bv-12-adc-internal` `.bin` 37,415 bytes, SHA-256 `217a68013c521a4028205f307d0cb909803b97f6d9c5696baf68c79623610e50` (the container file `bench/build/test-bv-12-adc-internal.bin`; its size equals the run summary's, and a rebuild on 2026-12-16 of the program at `1bc2715d`, with the same compiler, gave the same size and hash), log `headless_261216-000127`, re-run 4, 2026-12-16 00:01; pin P4 for arm C, no wire on it.
*Coverage:* `RQPIN WC` then `RDPIN WC`, 16 reads of each sub-mode and reference, each read after an IN rise (the loop is longer than a window, so the reads are not 16 consecutive windows); X[5:4] = %00, %01, %10 at X 32, the pin configured by the program's ADC GIO word `$0010_0030` or ADC VIO word `$0010_8030` (the pin's own reference as a constant input); timeouts 0 in every row; RQPIN and RDPIN counts identical in every cell; the rows carry no `*` (the runs agree). **Not filed:** the raw-bitstream rows (X[5:4] = %11): they are marked `*` (the runs differ), so no claim rests on them (filing plan §5, unexplained). **not tested:** other pins, other X, a changing input, the first read after `DIRH`, other events, external voltages.
*Controls:* none of its own: arm C prints counts by design, with no leg and no verdict. The load's other arms show the pin and the two references live: the P4 probe read driven high and low in cog 0 and in a fresh engine (L56-L57), and arm SP's + leg held (every pin's 12 GIO reads below its 12 VIO reads; L186). The block read of the load landed (RERUN-4 §4).
*Support:* single load; unstarred rows, so all runs agree; re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/RERUN-4.md` §4 arm C, §4.2) and an independent second reader (`.../RERUN-4-second-read.md` "C g5-26 (printed)", R4-U8); both read the counts as printed and give no class.
*Verdicts:* execution completed · observation C = 0 in 192 of 192 reads, Z[31] = 0 in the same reads · conformance not applicable
*Status:* accepted
*How proven:* arm C of `test-bv-12-adc-internal.spin2` (`arm_c`); log `headless_261216-000127` L193-L199; `RERUN-4.md` §4; `RERUN-4-second-read.md` (BV-12, C).
*Result:* `sub-reading X[5:4] %00 SINC2 sampling, GIO: RQPIN C=1 0, C=Z[31] 16, Z[31]=1 0; RDPIN C=1 0, C=Z[31] 16, Z[31]=1 0; timeouts 0` and the same counts for SINC2 sampling VIO, SINC2 filtering GIO and VIO, SINC3 GIO and VIO (L194-L199).

### EF-382 · At the start of the program after a power-cycle (the operator's statement, 2026-12-16), the flash image's run, a loader reset and a RAM load, the four global filters delayed a captured lane exactly as the Table 30 settings (filt0 2 flip-flops tap 0, filt1 3 tap 5, filt2 5 tap 19, filt3 8 tap 22) set explicitly by `HUBSET` do, at every phase tested: 19 of 19 cells equal, and filt0 and filt1 also equal the model independently — `CONFIRMED`
*KB:* `architecture/smart_pins.yaml` (`reset_defaults`, lines 227-233).
*Kind:* conformance
*Relation to the documents:* agrees with SD:2794-2847 ("The filters are set to the following defaults on reset", Table 30) for the sequence stated. Which step of the sequence set the filters (the power-cycle, the flash image's run, the loader reset or the RAM load) is not separated. The flash image, by the operator's statement (Stephen, 2026-12-16), is a Spin2 program that prints one DEBUG line in a loop forever, with no pin I/O other than DEBUG; its own code writes no filter, and its start-up is the same Spin2 and debugger start-up the program under test runs (its source is not in the repository; RERUN-4 U-2).
*Supersedes:* EF-227 (void: its rig ran on P32–P35, pins this board does not break out).
*Applicability:* Rev C P2 Edge, one board (N = 1), 200 MHz from the 20 MHz crystal, VIO not measured, `pnut-ts` v1.55.13 `-d`, `pnut-term-ts` v1.1.4 headless (PropPlug `P6yh4spg`), RAM load; `test-evidence-trust-pn-filter-lag-wrap-order` re-run 4 `.bin` 32,118 bytes, SHA-256 `5168d0331653eff14f78b122844334803714ffda5675d04e26059e44e66cddbd` (as EF-270; a rebuild on 2026-12-16 of the program at `1bc2715d` gave the same size and hash), log `headless_261215-235830`, 2026-12-15 23:58; pins P4 SRC, P5 REF (A = rel −1), P6 FX (A = rel −2), P7 low, CERT P4–P15, 4-pin capture base P4 (INA side). Sequence before the AF cells: the operator states the board was power-cycled right before re-run 4 and this program was the first of that run (`bench/manifest-rerun-4.txt` line 12; the PropPlug check before the run lists the device path only); the log then shows `* Hi! from FLASH *` (INIT `$0000_0EC0 $0000_14B0`, L15), `Prop_Ver G` (L17), the download and the program's start (L12-L20). The log cannot show the power-cycle, and the program prints that it cannot (L31).
*Coverage:*
- 19 AF cells, run first and after `CERT` only: filt0 L0 T0 ×2 (`RAW #0`, `#1`), filt1 L1 T5 at 11 phases 0, 1, 2, 3, 8, 16, 24, 28, 29, 30, 31 (`#2`-`#12`), filt2 L2 T19 ×3 (`#13`-`#15`), filt3 L3 T22 ×3 (`#16`-`#18`).
- Each cell compared edge for edge with the DEF cell of the same filter, length, tap and phase, run later after `HUBSET` of the four Table 30 words (`RAW #1041`-`#1059`): lag lists identical in 19 of 19 (filt0 2 of 2, filt1 11 of 11, filt2 3 of 3, filt3 3 of 3), largest difference 0 (the program's tolerance is 0 at K = 1 and 2K − 1 above).
- Independent of the DEF cells: filt0 reads 3 = N + 1 (2 flip-flops, tap 0); filt1 equals the c = 4 model exactly in 11 of 11 cells (lags 72, 71, 70, 69, 96, 88, 80, 76, 75, 74, 73); filt2 (K = 4,096) and filt3 (K = 32,768) fit the model within one sample in 3 of 3 each (at those taps the resolution fixes length and tap to a factor, not the phase). The DEF words equal Table 30: `$4000_0000 $4000_00A5 $4000_0153 $4000_01F6` (L33).
- **not tested:** the state after a power-cycle without the flash image's run or without a load; the state at any other time; which step set the filters; other phases at taps 19 and 22.
*Controls:* the DEF words land: SEL (`%FFF = %1rr` selects filter r, 2 of 2 runs per filter, lag 3) and the HUBSET words equal `$4000_0000 | f<<7 | L<<5 | T` for every cell label (CW 1,810 of 1,810, as EF-270); CAR ok in every AF and DEF row; the AF cells ran before any `HUBSET` of this program (the only `hubset(` calls are in `hub_filt`, reached from `set_filters`, which returns at once for the as-found mode, and from `restore_filters` at the end). The previous pn run (re-run C, 21:44) ended with its `RESTORE` of the four Table 30 words, so an as-found = default result would also have been expected without a power-cycle; the reading therefore rests on the operator's statement for the power-cycle, which neither the log nor the program can confirm.
*Support:* single-run (one load; each AF cell run once); re-derived by a first reader (`campaigns/2026-12-from-chip-bench/analysis/RERUN-4.md` §1.1 "Validity of as found", §1.5) and an independent second reader (`.../RERUN-4-second-read.md`, pn, AF / DEF: 19 of 19, REPRODUCED against EF-227); verdicts agree; the second reader's qualification on the power-cycle premise is carried.
*Verdicts:* execution completed · observation AS FOUND = TABLE 30 DEFAULT for filt0 to filt3 (cells equal 2 / 11 / 3 / 3, differ 0) · conformance agrees with SD:2794-2847 for the sequence stated; not shown which step set them
*Status:* accepted
*How proven:* arms AF and DEF of the pn program of EF-270; log `headless_261215-235830` L36-L54 (`RAW #0`-`#18`), L1077-L1095 (`RAW #1041`-`#1059`), L2094-L2097 (verdicts), L31 (caveat), L15; `RERUN-4.md` §1.1, §1.5; `RERUN-4-second-read.md` (pn).
*Result:* `AF filt1 as found at program start vs set to Table 30: cells 11, equal 11, differ 0, no reading 0: AS FOUND = TABLE 30 DEFAULT` (and filt0 2 of 2, filt2 3 of 3, filt3 3 of 3); raw `RAW #6 AF f1 L1 T5 ph8 … lag 96 96 96 96` = `RAW #1047 DEF f1 L1 T5 ph8 … lag 96 96 96 96`; `RAW #16 AF f3 L3 T22 ph1048576 … lag 30375936 30375936` = `RAW #1057 DEF …`.

## Open / pending empirical questions

- **SINC2 XZS-S2 start-up sample moved with the restyled cog-0 code (2026-09-26).** In
  `test-goertzel-sinc2-iteration-count` / its reader copy, the first `XZERO` arm's `k=0` sample
  read x = 92,185,644 in both original runs (2026-09-25) and 90,090,539 in the reader-copy run;
  the difference, 2,095,105, is 2^21 − 2,047, and y moved by exactly 3× that (C_Y = 3·C_X). The
  measuring PASM is byte-identical; the cog-0 Spin2 that sequences the arms was restyled, so the
  leading hypothesis is that what the first-stage integral holds when this arm's first
  `GETXACC` lands depends on cog-0 timing between arms. Excluded from analysis (`WARM = 3`); no
  verdict or analysed value changed. To decide: re-run the as-run build and the reader copy
  back to back and compare `k=0` of every SINC2 arm.

### Resolved
- **Labeled value in a named TERM (F-136 sub-item) — RESOLVED 2026-06-18.** Settled from the
  v55 doc, no further probe needed: a named TERM **does** display a value's decimal text —
  via `` `(value) `` substitution (short for SDEC_), e.g. `` debug(`MyTerm 'T: `(x)') ``
  (v55 `spin2-v55-text.txt` L1090 + canonical example L1299). The earlier guess ("named
  TERMs don't format; use plain `debug()`") was wrong: EF-002's glyph result is the
  *value-only formatter* feeding a numeric data element, NOT proof that values can't be
  shown as text. `term.yaml` ex2 + `ch03-term.md` finished accordingly (see EF-002, F-136).

---

## Prior-session empirical facts (absorbed)

Established by capture/verification in earlier sessions; recorded here so the golden source
is whole. Their test artifacts predate this tree and are not yet migrated to a campaign
folder — backfill a campaign + `.spin2` when located.

### EF-061 · PLOT default coordinates are bottom-left / Y-UP — `CONFIRMED`
*KB:* `language/spin2/debug-displays/plot.yaml`
> **Renumbered 2026-08-16 (F-267).** This entry was absorbed into the ledger at KB v1.14.3 under
> the id **EF-020**, which was already held by the `SETQ`+`WAITSEx` finding assigned 2026-07-04
> (`:291`). That entry keeps EF-020 — it is the older assignment and the one cited from two
> released manuals' roster history. Cite this PLOT fact as **EF-061**.
The PLOT window's default origin is bottom-left with Y increasing **upward**. `CARTESIAN
flipy=1` flips it to Y-DOWN. The manual + theory-of-operations prose had this **backwards**;
trust the `PLOT_GetXY` formula + the capture, not the ToO prose. (Also verified: raw-hex
`COLOR $RRGGBB` works; the default draw color is `clCyan`.) *Evidence:* prior-session PLOT
capture verification. *Grounds:* the PLOT manual chapter; `plot.yaml`.

### EF-021 · DEBUG session-end mechanisms — three distinct forms — `CONFIRMED`
*KB:* `language/spin2/constants/debug-end-session.yaml`; `language/spin2/statements/debug.yaml` (the host --end-marker form is a tool flag, not a KB fact)
- per-window `` `CLOSE `` — frees ONE named window;
- on-chip `DEBUG(DEBUG_END_SESSION)` — constant **27**, `{Spin2_v52}` — ends the WHOLE
  session (all windows + DEBUG.LOG);
- host `--end-marker <string>` — the capture workflow uses `### CAPTURE DONE ###`.
*Evidence:* prior-session verification + compiler. *Grounds:*
`constants/debug-end-session.yaml`; the per-window `CLOSE` directives.

### EF-022 · DEBUG display-window 3-phase lifecycle — `CONFIRMED`
*KB:* `language/spin2/debug-displays/scope.yaml`; `language/spin2/debug-displays/fft.yaml`
A display window runs in three phases: **create** → **one-time configuration**
(channels/triggers as their own message — e.g. SCOPE/FFT config is NOT on the create line,
see EF-003) → **looping data updates**. LOGIC and SCOPE_XY accept their channel/label on the
create line (config-phase); SCOPE/FFT do not (update-phase). *Evidence:* the EF-003 run +
prior-session window work. *Grounds:* the create/config/update split across the
debug-display YAMLs + `statements/debug.yaml`.

### EF-023 · Top-level Spin2 code runs as its cog's task 0; task IDs are cog-local — `CONFIRMED`
*KB:* `language/spin2/methods/taskid.yaml`
In each cog, the **top-level (initial) code runs as that cog's `TASKID` 0**; `TASKSPIN(NEWTASK)`
then allocates upward (1, 2, …). Task IDs are **cog-local** — every cog has its own 0–31 task
space. *How proven:* `f198-tasks-per-cog-probe.spin2` (pnut_ts v1.55.0, `-d`, real P2 silicon,
RAM download) launched a second cog via `COGSPIN`; each cog's top-level code plus its two
`TASKSPIN(NEWTASK)` tasks reported `COGID()`/`TASKID()`. *Result (verbatim, both cogs identical):*
`TOP-LEVEL TASKID=0` · `task TASKID=1` · `task TASKID=2` · `spawned ids=1,2` — for `COGID 0` **and**
`COGID 1`. Each task's self-reported id matched `TASKSPIN`'s return (triangulated); the quantity is
discrete/deterministic, so one run is dispositive. *Verdict:* CONFIRMED 2026-07-06. *Grounds:*
`methods/taskid.yaml` + `registers/taskhlt.yaml` (F-198) — replaces the prior **unsourced** "main
task is typically ID 0" with the cog-local fact. Test replicated under
`campaigns/2026-07-cooperative-tasking/tests/`.

### EF-024 · ADC gain modes measure a window CENTERED on mid-supply (~VIO/2), not ground-referenced — `CONFIRMED` (F-202)
*KB:* `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml`
**Structural fact (definitive):** the pin-ADC gain modes (`P_ADC_1X/3X/10X/30X/100X`) measure an input
window **centered on mid-supply (~VIO/2)**, NOT a ground-referenced `0..V` range. Every gain's transfer
curve crosses its 50% point at **~1.64 V**. This refutes the fabricated `0..V/gain` framing (F-202) and
also **supersedes the derived nominal `1.65 ± 1.65/gain` (= 3.3 V/gain width) — that formula was WRONG**
(under-estimated the width ~1.4×).
**Representative magnitudes (MEASURED ON REAL P2 SILICON, N=1 — one part; vary part-to-part / VIO /
temperature; not a guaranteed spec):** 2 mV fine sweep, gain-mode raw 0..131072, 5%/50%/95% crossings:

| Gain | low | center | high | width |
|------|-----|--------|------|-------|
| 3.16× | 0.93 V | 1.648 V | 2.36 V | 1.44 V |
| 10×   | 1.41 V | 1.642 V | 1.87 V | 0.46 V |
| 31.6× | 1.57 V | 1.640 V | 1.71 V | 0.15 V |
| 100×  | 1.61 V | 1.640 V | 1.66 V | 0.05 V |

(1× = full rail 0..3.3 V.) **Widths scale ~√10 per gain step** (ratios 3.15 / 3.12 / 2.9 — confirms the
documented gain ladder); measured width ≈ **4.55 V/gain**, not 3.3 V/gain.
**How proven:** `adc-gain-window-fine.spin2` (pnut_ts v1.55.0, `-d`, real P2, RAM download) — on-chip DAC
`P0` → jumper → ADC `P1` loopback. **Bracketed:** simple digital P0→P1 loopback confirmed the jumper
(low→0, high→1); GIO/VIO internal references bracketed the scale (GIO≈20.5k, VIO≈108k); `center_raw`
≈65.5k confirmed each 50% crossing is a real transition, not noise. Reproducible across coarse (100 mV)
and fine (2 mV) sweeps. Tests + logs: `engineering/operations/correction-sweeps/f202-adc-jumper-verification/`.
**Companion (F-203 note):** the ratiometric single-pin absolute error was **≤9 mV** (reproducible; small
positive offset at low V, ~0 at mid/high) — does NOT support a **~15 mV single-pin absolute** floor; the
"~15 mV *pin-to-pin* spread" claim needs the move-jumper multi-pin extension (still open).
**Grounds:** F-202 corrections to IOSP §16.2 + Appendix B + Appendix C (print the measured centered
windows, labelled representative single-sample; DELETE the ground-referenced `0..V` ranges and DO NOT use
the derived 3.3 V/gain formula). *Verdict:* CONFIRMED 2026-07-07.
