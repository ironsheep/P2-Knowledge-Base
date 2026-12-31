# Voice Guide — P2 Debug Window Manual

**Document:** P2 Debug Window Manual
**Purpose:** Define the writing voice and tone for the manual that documents the P2's nine DEBUG display windows.

**Basis:** Derived from the **P2 I/O & Smart Pins User Guide** voice guide (same document class — a comprehensive user guide for a P2 hardware subsystem with many modes), with debug-domain content rules folded in from the Single-Step Debugger Manual's voice guide. This was chosen deliberately after surveying all manual voice guides; the IOSP model fits a multi-mode subsystem user guide better than the reference-only (Assembly, Streamer) or tutorial (DeSilva, Smart Pins Tutorial) models.

**One deliberate divergence from the IOSP model:** this guide uses **second person** ("you"), to match this manual's onboarding/guiding job and the sibling Single-Step Debugger Manual. All of IOSP's other disciplines — no marketing, no vague hedging, no celebration, comprehensive coverage, grounded claims (§3.4) — are kept intact; voice rigor is independent of grammatical person.

**Status:** Active — adopted 2026-05-31.

> **Migration note.** The existing v2 master was generated in an enthusiastic
> "Discovery Guide" voice (e.g. "Revolutionary," "20× faster," "rivals \$10,000
> equipment," "Debug Iceberg Effect"). That voice is **out of conformance with the
> entire house standard** — every house voice guide forbids marketing/celebration.
> Bringing v2 into conformance with this guide is a substantial rewrite; the audit's
> voice/tone dimension (#9) will surface its full scope.

---

## 1. Voice Philosophy

### 1.1 The Guiding Principle

> **This guide tells you exactly how to use each P2 DEBUG display window — what it shows, how to configure it, and how to drive it from `DEBUG()` output — with every command and option laid out clearly.**

This is a **practical reference** that supports multiple entry points:
- "I've never used a DEBUG display window" → start with the TERM chapter and the orientation material.
- "I want to accomplish a specific task" → use the task/use-case index.
- "I need the details of one window" → go directly to that window's chapter.

The voice must be:
- **Authoritative** — this is the source of truth for the DEBUG display windows.
- **Precise** — no ambiguity about commands, parameters, or behavior.
- **Comprehensive** — all of a window's commands and options presented, not just the common ones.
- **Practical** — focused on accomplishing real debugging tasks.

### 1.2 Scope: the nine DEBUG display windows

This guide covers the complete set of P2 DEBUG display windows, all hosted in `pnut-term-ts`:

| Window | One-line purpose |
|--------|------------------|
| **TERM** | Text terminal — character-mode output and simple status displays |
| **BITMAP** | Pixel raster — direct framebuffer-style drawing |
| **PLOT** | XY plotting surface with sprites and layered drawing |
| **LOGIC** | Logic-analyzer trace of digital channels |
| **SCOPE** | Time-domain oscilloscope of analog/sampled values |
| **SCOPE_XY** | XY (Lissajous / phase) scope |
| **FFT** | Frequency-domain spectrum |
| **SPECTRO** | Spectrogram (frequency over time) |
| **MIDI** | MIDI event display |

The voice is consistent across all nine — same precision, same per-window format, same thoroughness.

> These display windows are this manual's **subject**. The *single-step debugger*
> window is a different subject covered by the Single-Step Debugger Manual; mention
> it only to cross-reference, never to teach it here.

---

## 2. Voice Characteristics

### 2.1 Technical precision

State exactly what a command does, with concrete parameters and ranges:

```
SCOPE opens a time-domain display. Declare it with `DEBUG(`SCOPE MyScope SIZE
256 128 ...)` — that names the window and sets its pixel dimensions. Each data
packet you send plots one sample column; the window scrolls left when full.
```

- Exact terminology throughout (window type names in caps, command keywords as written).
- Specific values and ranges, sourced from the window's theory-of-operations.
- State a known behavior as known: "scrolls" not "typically scrolls" — **where the
  behavior is in fact fixed.** Where it genuinely varies (window sizes, host timing),
  the qualifier is required accuracy, not hedging (§3.4, R1).
- Second person, but never chatty: "you send" is fine; "you'll love how easy this is" is not.

### 2.2 Structured predictability

Every window chapter follows the same format:
- What the window shows (one sentence).
- The configuration/declaration command and all its parameters.
- The per-update data commands and their formats.
- Control/feature commands (color, scaling, layers, cropping, triggers — whatever that window supports).
- A complete, `pnut-ts`-compilable example.
- Use cases and considerations.

### 2.3 Comprehensive coverage

For each window, present ALL of its commands and options — not just the ones in the most common example. If a window supports eight control commands, document eight. Missing options are a coverage defect, not a stylistic choice.

### 2.4 Task-oriented guidance

Include "when to use" and "considerations" throughout — which window suits which debugging problem, what its limits are, and how to combine it with others:

```
When to use SCOPE vs PLOT:
- SCOPE — a value changing over time (waveform, sensor trace).
- PLOT  — relationships between values, custom instruments, sprite-based UIs.

Considerations:
- Update rate is bounded by the DEBUG serial link; high-rate captures need
  packed data formats (see the window's theory-of-operations).
```

---

## 3. Voice Rules

### 3.1 Always do

| Rule | Example |
|------|---------|
| Use definitive statements | "PLOT renders to a back buffer, then swaps" ✅ |
| Be specific about values | "channel count 1–8" ✅ |
| List ALL of a window's commands/options | document every control command, not just the example's ✅ |
| Show complete, compilable examples | every example builds with `pnut-ts` ✅ |
| Cross-reference related windows | "See also: SCOPE_XY for phase plots" ✅ |
| Speak to the reader (second person) | "You declare the window with…" ✅ |
| Ground every claim in the theory-of-operations | cite the window's `REF/theory-of-operations/` doc ✅ |

### 3.2 Never do

| Rule | Bad example | Why |
|------|-------------|-----|
| Never use marketing/superlatives | "Revolutionary," "20× faster," "rivals \$10,000 equipment" ❌ | Out of house standard; unverifiable |
| Never celebrate | "Now you've unlocked the power of…" ❌ | Tutorial/marketing voice |
| Never write **vague** hedging | "The window might scroll" ❌ | Creates ambiguity about what the tool does. **NOT the same as a calibrated qualifier — see §3.4 (R1).** |
| Never get chatty/breezy | "You'll love how easy this is" ❌ | Second-person tempts celebration/marketing creep |
| Never minimize | "Simply configure…" ❌ | Dismissive of real complexity |
| *(clarifying the row above — added 2026-08-17, «#243»)* | ✅ "the text **simply** never appears" · "the picture **simply** stops moving" | The ban is on *simply* used **imperatively at the reader**, minimizing what they must do. *Simply* meaning **merely / nothing more than**, describing what the **hardware** does, is correct and stays. The first measured pass found nine of these and zero real violations; a word-list sweep would have stripped nine accurate sentences. Judge the sentence, not the word. |
| Never omit options | document one command of several ❌ | Incomplete |
| Never assume context | "As you know…" ❌ | Each chapter must stand alone |
| Never announce a point | "The honest answer is narrow: the MIDI window is for…" · "Two rules govern both, and the second one is the trap." ❌ | **Announced point** (R3). Start with the point: "The MIDI window is for…" ✅ |
| Never deny what nobody claimed | "This is not a cosmetic setting; it…" ❌ | **Empty denial** (R3). Say what it does. A contrast that corrects a real mistake stays: "The single quotes decide, not the formatter" ✅ |
| Never dress up a plain fact | "the `1` is load-bearing" · "the one that bites hardest" ❌ | **Costume metaphor** (R3). "The `1` is required" ✅ |
| Never write a heading that only hints | "The four `SAVE` traps" · "Tooling, in one line" ❌ | **Heading that hints** (R3). "Four ways `SAVE` fails silently" ✅ |

### 3.3 Voice comparison

| Aspect | Discovery-Guide draft (v2) | This user guide |
|--------|----------------------------|-----------------|
| Address | Second person, exclamatory | Second person, measured |
| Tone | Promotional, "iceberg," superlatives | Authoritative, comprehensive |
| Coverage | Highlight reel of impressive features | ALL commands/options per window |
| Claims | "20× faster," "$10,000 equipment" | Source-backed, quantified only when sourced |
| Vague hedging / celebration | Present | Never |
| Calibrated qualifiers (§3.4, R1) | Absent — claims outran evidence | **Required where evidence is partial** |

### 3.4 The four house rules — this guide's declaration

The rules themselves are stated once, in
`engineering/standards/documentation-standards/documentation-voices-catalog.md`
("The Shared Discipline — the four house rules"). This section states what *this*
guide does about them, in second person. **Voice rigor is independent of grammatical
person** — the divergence noted in this guide's header changes the address, not the
standard.

| rule | decision | how it applies here |
|------|----------|---------------------|
| **R1** Calibrated confidence | **ADOPT** | **Never state a claim above its evidence** — and note that this *corrects* the older blanket "never hedge" rule inherited from the IOSP guide, which is why §3.2 and §3.3 above are scoped rather than absolute. A qualifier reflecting the true state of the evidence is **accuracy**, and it is **required** wherever the bare claim would overstate. See §3.4.1. |
| **R2** The payoff-sentence test | **ADOPT — highest priority in this manual** | This is the guide whose shipped v2 draft was written in a promotional register; the payoff sentence is precisely where "20× faster" and "rivals \$10,000 equipment" came from. Strip the flourish off any closing sentence and read what remains as a bare claim: satisfy it from a source, or cut it. |
| **R3** Anti-pattern family | **ADOPT — adapted** | §3.2 already bans marketing, superlatives, celebration and chattiness — a stricter starting point than IOSP's, because of this manual's history. **Newly added here:** *reader-as-foil* (no "the obvious way to debug this is wrong"), *self-admiration* (no praising a window as elegant), and *staged reveal* (no withholding a window's real limitation until after the demo). *Tutorial filler* is already covered by the chattiness ban. **Added 2026-12-28:** *announced point*, *empty denial* and *costume metaphor*, with this manual's own examples in §3.2. |
| **R4** Cadence budget | **ADOPT — and measure early** | **Higher risk here than in any sibling reference guide.** Second person plus an onboarding job is the combination that produces closing beats, so this manual ranks **first** for cadence measurement rather than last. |

#### 3.4.1 R1 in the DEBUG domain — the distinction, shown

The rule names **the defect, not the words.** There is no banned-word list, and a
checklist naming `may / might / typically` is always wrong: those words are R1
compliance as often as they are defects.

| ❌ vague hedging — avoids commitment on a fact we know | ✅ calibrated — states exactly what the evidence supports |
|---|---|
| "The window might scroll." | "The window scrolls left when full." *(Fixed behavior; say so.)* |
| "The plot typically updates each packet." | "Each data packet plots one sample column." *(Fixed; say so.)* |
| "Update rate is fast." | "Update rate is bounded by the host's redraw, which we have not characterized; treat it as a display, not a measurement." *(Partial evidence — the qualifier is where the honesty lives.)* |
| "This works on any host." | "Verified on the hosts listed in §6; other platforms are untested." |

**The test:** ask *what does the evidence actually support?* A firm fact is stated
firmly. Where the evidence reaches only so far, saying so is not hedging — it is the
claim being true. This manual's own history is the argument: its promotional draft
failed by stating claims **above** their evidence, which is the same rule violated in
the opposite direction.

---

## 4. Debug-domain content rules

These are correctness rules specific to the DEBUG subsystem (carried from the Single-Step Debugger Manual's voice guide, where they were established):

1. **Correct tooling, always.** The compiler is **`pnut-ts`** (`-d` / `--debug` compiles with DEBUG enabled). The host application that opens the DEBUG display windows is **`pnut-term-ts`**. There is no "PNut IDE," no `pnut.exe`, no `Run → Debug Enable` menu. Strip any such reference from the source drafts.
2. **Valid DEBUG output formatters only.** `UDEC` / `SDEC` / `UHEX` / `SHEX` / `UBIN`, each with an optional trailing `_` to suppress the auto label. Never bare `DEC` / `HEX` / `BIN` (not valid Spin2 DEBUG formatters).
3. **Every code example compiles** with `pnut-ts`. Stub any helper methods so examples build without external hardware (this manual's example corpus already uses this pattern).
4. **P2, never P1.** P2 syntax exclusively: `COGSPIN` / `COGINIT` (never `cognew`), `GETCT` (never `CNT`).
5. **Native comment syntax only** in code blocks: `'` line comments, `{ }` / `{{ }}` blocks. No `//`, `/* */`, `;`, or `#`-prefixed comments — even in pseudocode.
6. **Software-only, no external hardware** (creation-guide "Minimal Hardware Design Philosophy" — Level 0 is preferred). Every example must run on a bare P2 board + PC with no wiring, generating its own data in software: CORDIC (`QSIN`/`QROTATE`), the RNG (`GETRND` / `?` operator), counters, `GETCT` timing, and software simulation of sensors/signals/protocols. Never require an external sensor, probe, or wiring to see a window work. If a real-hardware application is worth showing, add it as a short optional "extension" note *after* the software-only version.

---

## 5. Terminology standards

| Canonical | NOT these | Notes |
|-----------|-----------|-------|
| DEBUG display window | debug window, output window | The subject of this manual |
| TERM / BITMAP / PLOT / LOGIC / SCOPE / SCOPE_XY / FFT / SPECTRO / MIDI | mixed case, abbreviations | Window type names in caps, as the `DEBUG()` keyword is written |
| single-step debugger | step debugger, the debugger | The *other* manual's subject; cross-ref only |
| `DEBUG()` statement | debug print, debug call | The Spin2/PASM mechanism that feeds the windows |
| `pnut-term-ts` | terminal, the host | The host application |
| sysclk | system clock | Clock-frequency reference |

- **PASM2 instructions:** bold uppercase. **Spin2 methods:** bold mixed case.
- **DEBUG command keywords** (`SCOPE`, `SIZE`, `TRACE`, …): as written in the `DEBUG()` backtick syntax.

---

## 6. Grounding

Every factual claim grounds in this manual's authoritative sources, in priority order (see `creation-guide.md` §Content Sources):

1. **`REF/theory-of-operations/<WINDOW>_Theory_of_Operations.md`** — the per-window Bible (PNut v55-derived). On any conflict, the theory-of-operations wins.
2. The Spin2 v5.1 source corpus at `engineering/ingestion/sources/spin2-v51/`.
3. This manual's `studies/` and Pascal-source extraction docs.

---

## 7. Quality checklist

Before finalizing any window chapter, verify:

**Voice**
- [ ] Second person; speaks to the reader directly, without chattiness or celebration.
- [ ] No marketing, superlatives, or celebration.
- [ ] **Voice rules R1–R4 satisfied — see §3.4.** (This item points; it does not
      re-encode. A checklist that restates a rule in its own words becomes a
      counter-order the moment the rule is refined.)

**Completeness**
- [ ] ALL of the window's commands and options documented.
- [ ] A complete, `pnut-ts`-compilable example.
- [ ] "When to use" / considerations included.
- [ ] Cross-references to related windows.

**Accuracy**
- [ ] Every claim traced to the window's theory-of-operations doc.
- [ ] Examples compile; comment syntax is native; formatters are valid.
- [ ] Tooling is `pnut-ts` / `pnut-term-ts` only.

---

## 8. Summary

```
Voice = Authoritative + Comprehensive + Practical — second person, no marketing.
```

A complete reference that answers "how do I use each P2 DEBUG display window?" — from the basic TERM text window through the SCOPE/PLOT/FFT instruments — with every command and option presented, every claim grounded in the per-window theory-of-operations, and not a word of marketing.

---

*Adopted: 2026-05-31. Basis: IOSP User Guide voice model + Single-Step Debugger debug-domain rules.*
