# Changelog: The P2 Architect's Guide

All notable changes to *The P2 Architect's Guide, Thinking in Cogs, Pins, and
Forces* are recorded here. The manual owns its own version (manual head); this is
the source of truth for the version string carried in `request.json` metadata and
on the title page.

Format follows the house manual-changelog convention (audience-facing, traceable
to commits). Newest entry first.

---

## v1.1.3 (2026-12-30)

**Every pointer in the guide leads to the right place, and its terms agree from front to back.**

### Changed

- **P1 notes** each open with *same as P1* or *changed in P2*
- **Part II's introduction** says the method runs on two example applications (Chapter 7)
- **The robot's orchestrator** is assigned its cog in Step 3, which makes the three cogs of the budget (Chapter 7)
- **Glossary**: Force 4 is under *Layering*, C1–C5 are cross-cutting *concerns*, and the data-flow contracts are the five Chapter 5 teaches
- **Clearer sentences** in Chapters 1, 2, 5, 7, and 14, and in Appendix B

### Fixed

- **Pointers inside the guide**: the judging tools are in Chapter 6, the as-built audit in Chapter 7, and the six-axis arm in Chapter 8
- **Smart pins** are named as the way to move a resource off a cog (Chapter 5, Force 1)
- **The three planes** are listed from cheapest mistake to most expensive; design care goes in the reverse order (Chapter 5)
- **The image sensor's cog** exists for determinism, a reason on Chapter 6's short list (Chapter 7)
- **The robot's discrete signals** are counted as three signals (Chapter 7)
- **"Cog"** is the word for a P2 processor throughout
- **Other documents** are named by their published titles; application note P2AN005 has working code for cooperative tasks
- **Where to Next** calls this guide the design layer

---

## v1.1.2 (2026-12-30)

**The budget counts what a debug build takes, and lock-free hand-offs name their one condition.**

### Added

- **What `debug()` costs** (Chapter 6): the cog that runs it waits; a debug build takes hub RAM, two pins, and a lock
- **Signals that care which pin they get** (Chapter 2): the boot and serial pins, streamer pin groups, and streamer DAC channels

### Changed

- **Latest-wins mailbox** (Chapters 5 and 7): the producer never waits; it keeps its newest command and offers it again on its next pass
- **Plainer wording** throughout, with the same method; three section headings now name their subject (Chapters 5, 8, and 9)

### Fixed

- **Atomic hub access** holds for a byte always, and for a word or a long when it is aligned
- **Globally asynchronous, locally synchronous** is an analogy for the P2: all cogs and the hub share one clock
- **LUT sharing** works within the pairs 0–1, 2–3, 4–5, and 6–7, by writes
- **Memory in each cog** includes 512 longs of LUT
- **The robot's I²C buses** are counted as pins, two for each bus
- **CORDIC**: each cog has its own turn every 8 clocks
- **The second application**: sharing or copying a frame decides how many slots its pool in hub RAM needs
- **Glossary**: fan-out publication is listed with the data-flow contracts
- **Figure 7.1**: every label and box is fully visible
- **Ordinary words** such as "call" and "skip" print in lower case
- **Conventions**: lists only what the guide uses
- **Where to Next** names the published Spin2 manual, and says DEBUG windows open on your computer

---

## v1.1.1 (2026-10-03)

**The latest-wins mailbox states its handshake, as measured on silicon.**

### Fixed

- **Latest-wins mailbox** (Chapter 5, Force 2; Chapter 7, the walking robot's Step 6): the producer posts again only after the consumer copies and acknowledges the command; a one-long command needs no wait
- **The publish-last discipline** (Chapter 5 and the glossary): the writer does not publish the next update until the reader has handed the slot back, by an acknowledgement or a ring buffer's tail

---

## v1.1.0 (2026-09-28)

**The guide follows a project's own order — decide, learn, decompose, build, ship — and says what it is for.**

### Added

- **Preface**: the design question the reference manuals leave open, what you can do by the book's end, and its four parts' proportions
- **The P2 as its own logic analyzer** (Chapter 2): a neighbour pin watches a bus pin undisturbed, on connectors no probe can reach
- **Chapter 12**: the decomposition walked with an agent, through the same nine steps and walking robot Chapter 7 derives
- **The as-built audit** (Chapter 13): an agent compares the derived decomposition with the shipped source

### Changed

- **Four parts in project order**: Part I decides and learns, Part II decomposes, Part III builds and ships, Part IV repeats it with an agent
- **The project spine opens Chapter 1**: decide, learn, decompose, build, ship, each step labelled with the Part that teaches it
- **Part I navigation**: section headings throughout, and its provenance stated — twelve projects, each built, debugged against hardware, and released
- **Part II in the contents**: the four forces are listed, and the five cross-cutting concerns carry the glossary's C1–C5 labels
- **Part II closes on the work it leaves unfinished**, and hands each piece to Part IV
- **Chapter titles** each name what their chapter is about, on the contents page and in the running heads

---

## v1.0.3 (2026-08-08)

A licensing change. No technical content changed.

- **Licensed CC BY-SA 4.0**: share and adapt this guide, including commercially, with attribution and under the same terms.


## v1.0.2 (2026-07-21)

A readability refinement. No chapters added, no technical content changed.

- **Prose**: the narrative reads with steadier pacing across its section endings. The method, the two worked derivations, and every design point are unchanged.

---

## v1.0.1 (2026-07-11)

An accuracy refinement. No chapters added.

- **External memory**: PSRAM is named as an external resource, distinct from the P2's on-chip LUT RAM, CORDIC, and streamer.

---

## v1.0.0: Maiden release (2026-07-08)

**Initial release for community review.** *The P2 Architect's Guide, Thinking in Cogs, Pins, and
Forces* is a short, narrative **design and realization** book that picks up where its prerequisite,
*Getting Started with the Propeller 2*, leaves off: where *Getting Started* teaches the chip, this
guide teaches how to **design a real system on it**, and then how to do that same work with an AI
agent at your side.

What makes it distinctive is its stance, it teaches a **method, not a catalogue**. It moves in three
acts (get a project off the ground · *derive* an architecture from physical forces rather than guess
it · walk the whole process again with an agent); its two worked derivations are labeled
demonstrations on deliberately different hardware, never templates; and it is grounded throughout in
the P2 Knowledge Base and in real, hardware-verified projects.

---

## v0.2.0: Design-book re-cut (in progress)

**Status:** re-cut sprint, started 2026-07-04. Plan: `PLANNING.md` (v2, §5 + §16 + §17).

The first draft was split after a walkthrough review: the orientation Chapters 1–3 became the
separate *Getting Started with the Propeller 2* manual (released v1.0.0), and **this book was
re-cut into the design + realization book**: the same title, *Thinking in Cogs, Pins, and
Forces*, now spanning three acts (design the system → decompose onto the P2 → realize with agent
support). This entry covers the re-cut's first pass.

- **Re-scoped to a design/realization book.** *Getting Started* is now a stated prerequisite; this
  book opens at the design desk and no longer teaches orientation. Title locked; the three-act
  architecture replaces the four-chapter plan (`PLANNING.md` §5).
- **Trimmed the migrated orientation chapters** (Meet the Propeller 2 / Reading P2 Code / Putting
  It to Work) from the master, they ship in *Getting Started*. The functional-decomposition
  chapter becomes **Act II**, bracketed by Act I (design) and Act III (agent-assisted realization),
  both still to be authored.
- **Augmented Act II against the current knowledge base.** The chapter, first drafted against an
  earlier decomposition reference, was brought back into lockstep with it: a **shared-resource
  family** under Force 1 (one owner as a shared transport, a broker cog for one-bus-many-cogs, and
  the rule-vs-encoding distinction for replicated buses); a **fan-out publication** contract under
  Force 2 with its can't-walk-it-back caution; a **decimation-placement** choice under Force 3; a
  **one-forcing-sentence-per-cog** check in the budget; a **fourth judging lens, observability**;
  a post-ship **as-built audit**; and a compact **second worked machine** (a data-plane streaming
  pipeline) that reaches a deliberately different answer from the robot dog, the clearest proof the
  method is a grammar, not a template. Also grounded the robot's servos (13: three per leg ×4 + head).

_(In development, not a public release. Front matter, creation-guide, and voice-guide re-scoping,
and the authoring of Acts I and III, are the remaining re-cut work. Two walkthrough term questions
stay open pending an author decision: the "connascence" wording and the word for the embedded
application itself.)_

---

## v0.1.0: First Draft (in progress)

**Status:** first-draft build sprint (`arch-guide-v0.1`), started 2026-06-22.
Plan: `engineering/planning/P2-ARCHITECT-GUIDE-FIRSTDRAFT-SPRINT-PLAN.md`.

The inaugural draft of a new slim manual, the orientation layer that teaches the
P2 mental model and functional decomposition, then links out to the reference
manuals rather than duplicating them. First manual born directly on the unified
presentation platform (`p2kb-platform-*`).

- Born on the unified presentation platform (`p2kb-platform-*`): the first manual
  stood up directly on the shared stack.
- **Four chapters** authored from the trust-chain sources: **Ch 1 "Meet the Propeller 2"**
  (the chip, architecture YAML + Silicon Doc v35 + datasheet) · **Ch 2 "Reading P2 Code"**
  (the language *structure* for readers new to Spin2/PASM2, the six blocks, methods,
  indentation, the `...` continuation, objects, PASM2 anatomy, from the Spin2 v55 doc +
  the Assembly manual) · **Ch 3 "Putting It to Work"** (hands-on, pnut-ts-verified
  examples) · **Ch 4 "Thinking in P2"** (functional decomposition, derived from the
  decomposition reasoning layer, anti-prescription gate applied throughout).
- Back matter: Appendix A (space-vs-time + the FPGA-terminology table), Appendix B
  (further reading, every citation verified), Glossary, Where-to-Next. House-standard
  front matter with the four reading paths and the conventions block.
- **Five figures**: a Parallax P2-Edge-on-Breakout photo; two diagrams reused verbatim
  from the Assembly manual (8 COGs around the hub; the memory hierarchy); and two new
  TikZ diagrams (the space-vs-time spectrum; the worked-derivation object/COG map).
- Verified on the PDF Forge, production PDF generated clean (48 pp); open cosmetic
  items logged to `PUNCH-LIST.md`.

_(In development, not yet a public release. Code examples pnut-ts-verified; code lines
audited to K=76. The original 3-chapter plan grew to four when Ch2 "Reading P2 Code" was
added for from-zero readers, see PLANNING D2.)_
