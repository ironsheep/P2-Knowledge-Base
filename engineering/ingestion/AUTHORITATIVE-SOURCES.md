# Authoritative Sources — how we trust P2 information, and the catalog of sources

**This is the master document for trust in the P2 Knowledge Base.** It says what our sources are,
how far each can be trusted and for which question, how each one strengthens or corrects the
others, how a bench run and a silicon-errata investigation are done so that every one is done the
same way, and how what each source tells us is carried into the KB that agents download on demand
and into the manuals.

- **Part 1 — Trust model and practice.** Changes only on Stephen's rulings, each dated in §1.9.
- **Part 2 — Catalog.** The admitted documents, their tiers and editions, and board part numbers.
  It is maintained by `ingest-source` on every ingestion, exactly as before.

Other documents point here for these rules rather than restating them. The doctrine overlay keeps
the judgement behind them, the bench README and registers keep their own mechanics, and
`p2-errata/CLASSIFICATION-GUIDANCE.md` keeps the erratum class definitions and grouping rule.

---

# Part 1 — Trust model and practice

## 1.1 The three sources, and how they differ

| | **Parallax documentation** | **Bench runs** | **Silicon errata investigations** |
|---|---|---|---|
| **What it is** | What Parallax published: the Silicon Doc, datasheet, Hardware Manual, Spin2 document, PASM2 Manual (draft), board guides; Parallax's source listings at their edition; a chip maker's datasheet for its own chip; Stephen's documents for his own boards (Part 2, admission routes 1–3) | A test we designed, ran on Rev C silicon and accepted (`EF-NNN`); a partner project's run, at its grade (`XF-NNN`) | A bench investigation of a case where the silicon breaks what its design states (E1–E7). Parallax's published KNOWN SILICON BUGS list is its documentary half |
| **The question it answers** | What is **specified**: encodings, documented behaviour, intent, published limits and guarantees | What **this silicon does**, under the conditions the run recorded | **Under exactly what conditions** a deviation occurs, **what it affects**, and **what avoids it** |
| **What it cannot tell us** | What the chip did where the document is silent or wrong. 🏆 means the highest authority available, not inerrant | Anything Parallax promises (min/max, guarantees across parts, temperature or voltage); anything outside the tested scope | The specification itself. An erratum bounds an exception to a rule; it does not rewrite the rule |
| **Where it is recorded** | Ingested captures under `sources/` (frozen); tiers in Part 2; documents' own mistakes in `SOURCE-ERRATA.md` (`E-NNN`) | `hardware-verification/P2-EMPIRICAL-FINDINGS.md` (EF), `EXTERNAL-HARDWARE-FINDINGS.md` (XF); questions not yet run in `VERIFICATION-OPPORTUNITIES.md` | The served `architecture/silicon_errata.yaml` and the per-instruction `silicon_errata:` blocks, backed by EF entries; the rigs in `manuals/p2-errata/examples-library/` and the errata campaign |

**Why an erratum is a different kind of thing.** A bench run asks whether the P2 does what the
documents say, or what it does where they say nothing. Once an erratum is identified the question
changes: we are no longer gathering evidence that the exception exists, we are **mapping the
exception**. That needs a different test shape (§1.6), and its result is a bounded region and a
workaround, not a single fact.

**Two words that are easy to confuse:**
- **Documentation erratum** (`E-NNN`, `SOURCE-ERRATA.md`): *a document* is wrong. The test: if
  Parallax fixed the document tomorrow, the entry would disappear.
- **Silicon erratum** (E1–E7): *the chip* breaks what its design states. Classes and grouping are
  defined in `p2-errata/CLASSIFICATION-GUIDANCE.md`.

**"Characterization" has two senses here, and only one is ours:**
- **Behavioural characterization:** a bench run that maps what happens where the documents are
  silent, such as a divide by zero or a ninth stack push. It is a bench run and follows §1.5.
- **Parametric characterization:** ENOB, drift, noise, envelopes, limits across parts. Only
  Parallax's own figures are carried (the datasheet's DC/AC tables). We neither measure nor claim
  our own (ruling of 2026-08-19).

**Adjacent registers** (same proof standard, outside this Part's three sources):
- **CP** compile proofs (`compiler-verification/COMPILE-PROOFS.md`) are the authority on
  **legality**. A behaviour fact inferred from a compile moves to EF once a P2 run proves it.
- **Our derived documents, our reasoning and our extractions are never sources** (doctrine overlay,
  *Provenance is for us*).

## 1.2 How much we trust each, and for which question

Trust is decided **by the question being answered**, not by a single ranking. A trust score would
hide the distinctions that matter.

| Question | Governs | The others' role |
|---|---|---|
| **What does Parallax specify or promise?** | Parallax documentation only | A bench run can corroborate or challenge our reading of the document. It never turns an observation into a specification, and it never widens a published limit |
| **What does the P2 do?** | An accepted bench run, within its recorded scope. **On this question the bench outranks the page** | The documentation is the expectation the run is designed against |
| **What happens where the documents are silent?** | An accepted bench run: "observed on Rev C under these conditions" | Never "guaranteed" |
| **What can generated code rely on?** | Behaviour that is both documented and corroborated is strongest. Where the two disagree, the code is written for what the chip does, in a form that is correct under both readings where one exists (§1.7.1) | — |

**What one Rev C part proves.** Every P2 we hold is Rev C, and so is the fielded population we
serve, so a bench result speaks for Rev C. One part settles a **structural fact** (a yes/no
property, a bit order, which value is returned) outright. A **measured magnitude** from one part is
a representative single-part value, never a limit. A run across several of our parts is used only
when part-to-part spread is itself the question, which is rare, because parametric work is not
ours. Our independent confirmation is:
- a second reader re-deriving the verdict from the raw log;
- analysis code proven separately from the rig;
- a partner run (XF), where one is available.

It is not more parts.

## 1.3 How the sources strengthen and correct each other

- **Agreement strengthens the claim.** A documented behaviour that a bench run corroborates is the
  strongest thing we can serve.
- **Disagreement is made visible on our side, never averaged and never silently reconciled.**
  - When an accepted bench run contradicts an official document, the documented error is filed in
    `SOURCE-ERRATA.md` with the run that proves it, so it can be reported to Parallax.
  - The KB serves the measured fact. It reaches the agent as a conflict only when an agent that
    believed the documented statement would write wrong code. It is then served as a trap, under the
    served-content boundary (§1.7.1).
  - Documentation does not suppress a reproducible observation, and an observation does not
    silently rewrite a vendor promise.
- **A weaker figure that a bench run supersedes is dropped.** A forum estimate (a hint, whoever posts it), a
  community figure or a derived nominal that a measurement replaces is not mentioned at all
  (ruling 2026-10-01). This is a different case from a contradicted official document, which agents
  meet elsewhere as an authority.
- **Where Parallax's sources contradict each other,** every conflict is called out. That covers one
  document against itself, against another document, or against Parallax's own listings or the
  compiler.
  - The conflict is entered in `SOURCE-ERRATA.md`.
  - The KB serves the settled fact. It names the wrong expectation only under the served-content
    boundary (§1.7.1).
  - A bench run settles what the chip does; the compiler settles legality.
  - An unsettled conflict that matters to code is settled before it is served.
- **Passes and counterexamples are not symmetric.** Passing cases support those cases; they do not
  establish a universal claim. One genuine counterexample shows the universal claim does not hold as
  stated. "Genuine" means the run met the preconditions, observed the relevant behaviour and
  excluded a rig or capture defect. Never "999 passed, so the document is 99.9% right": the claim is
  corroborated for those cases and the counterexample stands.
- **An erratum refines the scope of an exception.** It does not replace the specification, and it
  does not replace Parallax's own erratum wording where Parallax lists the bug.

## 1.4 Parallax documentation in practice

- **Admission and tier:** Part 2. 🏆 needs all four admission criteria; a draft gets ⚠.
- **Editions are pinned.** A listing citation names its edition. A newer ingested edition makes
  every citation of the older one stale until the fact is re-checked.
- **Ingested documents are never edited** (doctrine overlay). A wrong extraction is fixed by a new
  ingestion run, which owns the data it produces.
- **A document's own inconsistencies** (self-contradictions, omissions, an incomplete section) go to
  `SOURCE-ERRATA.md`. They do not lower the document's tier, but they do make the point a bench
  question.
- **Only what the document states is carried.** Arithmetic on a documented bound, a consequence of a
  documented rule, or advice a reader would draw is derived, and derived content does not ship
  (ruling 2026-10-13).
- **Legality is the compiler's.** Where the Spin2 document and `pnut-ts` disagree on what compiles,
  the KB teaches what compiles and the document's error is filed once our compile has proven it
  (ruling 2026-10-09).

## 1.5 Bench runs — how every one is done

### 1.5.1 When a bench run is justified

- **Only where the ingested sources are silent or contradict each other.** The search that found
  them silent is recorded with the question: the terms, the files, and a control hit. If a source
  answers the question, the source settles it and no run happens (ruling 2026-10-08).
- **A conflict among Parallax's sources about how the P2 runs is a standing reason for a bench run.**
  - Every such conflict in `SOURCE-ERRATA.md` gets a bench question unless a stronger Parallax
    artifact already settles it. For legality that is the compiler; for an encoding, the assembler
    and the instruction CSV; for boot, the ROM booter listing, which is what the silicon runs. A
    printing slip needs no run.
  - The run is designed to tell apart:
    - statement A;
    - statement B;
    - both being true under different conditions (an applicability difference).
  - It settles which statement the chip matches, and under what conditions. It does not explain why
    a document says what it says: that would be our reasoning, which is not a source.
  - Where the rig cannot reach the point (for example, pins outside the bench's free set), the
    question is catalogued with its rig need, and the KB serves both statements until it is settled.
- **The answer must be a specific P2 fact:** a mode's behaviour, an instruction's result, a
  documented limit. A tool's limits (compiler caps, debugger layouts) are not P2 facts and are never
  benched for the KB (ruling 2026-10-07). **A tool's limits are not KB facts at all**, even read
  exactly from its source. The KB teaches techniques that stay well inside them, never a soft residue
  ("keep well under").
- **A lead's "bench" or "XF" label is not a bench need**; nothing waits on silicon until the
  exhaustive search has run for that claim.
- **A "gated on Chip" item is triaged, never waited on**: silicon behaviour is benched,
  discriminator stated up front, result to the EF ledger;
  characterization (ENOB, drift, envelopes) is out of scope, written qualitatively or omitted; tool
  behaviour is a source study by whoever holds the source; only intent may reach Chip
  (`DRAFTS/QUESTIONS-FOR-CHIP-GRACEY.md`), after re-grepping the primary. "I think I saw that
  already" is a re-check trigger.
- **Classify the rig first:**
  - **jumper-only:** we run it;
  - **external hardware:** catalogued with its benefit;
  - **a partner's standing rig:** we specify, they run, and the result returns as XF.

  The register is `VERIFICATION-OPPORTUNITIES.md`.

### 1.5.2 Designing the test

A test we publish from must prove its answer beyond doubt (ruling 2026-10-09). Every test is
designed to these rules, and they are the checklist the run audit (§1.8 A) reads:

1. **Discriminating power.** The test is written to tell the documented (or expected) behaviour
   apart from the **plausible alternatives**, and the alternatives are named. A test that would
   print the same thing under two hypotheses settles neither.
2. **A sound oracle.** The expected result for every reading is derived from the source before the
   run and reviewed by someone who did not derive it.
3. **Pre-registered readings, every one reachable.** Each outcome and its meaning is written into
   the program before the run. A result outside them prints its raw values as the finding instead of
   being forced into a label.
4. **Controls that can fail.** A positive control shows the rig can see the effect. A negative
   control, or a nearby case that should differ, shows the reading is not produced by the rig. A rig
   that cannot see the effect prints `RIG FAIL`, never a verdict.
5. **Coverage designed, not accumulated.**
   - Inputs are split into meaningful classes, and each class and its boundaries are exercised.
   - Initial state is set deliberately, never left to start-up defaults.
   - Factors are varied one at a time first, then in the combinations a plausible mechanism suggests.
6. **No unjudged steps.** Every step the test runs is judged by its own verdict logic. A step the
   test cannot interpret produces an observation nobody can use.
7. **The analysis code is proven, not only the rig.** It is hand-traced on a constructed record for
   every reading, including a repeated-identical record and a varying one.
8. **Every arm has a positive and a negative leg**: the
   positive leg is a case where the effect is known present and the rig must see it; the negative leg,
   a case where it is known absent and the rig must report it absent. One
   control showing one side does not count, and either leg failing makes the arm a rig failure, never a
   reading.
9. **A rig precondition gates the whole suite**: a failed wiring continuity check stops the
   run before any dependent arm, and the runner does not go on; per-arm INCONCLUSIVE is not enough.
10. **A result taken on a pin whose attachment is not known is void, automatically**: no reading, no
    question to Stephen about whether it counts; it is re-run on a cleared pin (Stephen, 2026-12-15).
11. **A test's evidence is its source, and the source explains itself to an outside reviewer.**
    A bench run's artifact of record is its source plus the compiler version, never a `.bin`, which
    explains nothing and can differ under a later compiler. The source carries, for an outside
    reviewer: our licence block; its purpose with the internal ids it answers (VO, E, G, F rows), each
    with its versioned file; the instructions and modes under test; the concern behind it; what it
    looks for; and every outcome with its meaning, inconclusive ends and faults the controls do not
    exclude included. It must not depend on a review record or run sheet.

A verdict must be impossible to reach for any reason but the one it names.

### 1.5.3 Running and reading the result

- **Raw values are always printed**, so the verdict can be re-derived from the log.
- **A second reader re-derives the verdict** from the raw lines. An EF entry is written only when the
  program's pre-registered verdict and that re-derivation agree. A withheld verdict is never
  overridden from the raw lines: the test is fixed and re-run.
- **At the bench, the run is Stephen's and everything around it is ours.** His part: load each
  program, let it finish, save the log. Ours: which log came from which run (its
  `DOWNLOAD TO RAM` line names the `.bin`), the analysis, the verdict; a run sheet never asks him to
  run an analysis, name a log or look anything up. A command for a machine of his (Windows, macOS, the
  bench) ships in one self-contained folder, says it runs inside that folder and its host needs
  (shell, runtime, no network), and is run here first as he will run it. A re-run is first hardened
  against the defect that forced it and widened to collect every observable the load can cheaply
  produce, each with a pre-registered reading.

### 1.5.4 What every accepted result records

| Field | Content |
|---|---|
| **Claim** | The fact established, as a declarative sentence |
| **Kind** (one or more) | `conformance` (checks a documented claim) · `characterization` (behaviour where documents are silent) · `erratum-reproduction` · `boundary-map` · `workaround-validation` · `regression` · `tool` (a host or toolchain behaviour, not silicon) |
| **Relation to the documents** | `agrees` (cite) · `contradicts` (cite the statement) · `silent` (the search) · `documents-conflict` (cite both) |
| **Applicability** | Silicon revision · board · system clock · VIO where it matters · `pnut-ts` version · the built binary's size **and hash** |
| **Coverage** | The cases tested, and **the cases not tested** |
| **Controls** | Positive and negative, and what each showed |
| **Support** | `single-run` · `repeated (n)` · `re-derived` (by whom) · `external` (XF agrees) |
| **Verdicts, kept separate** | *execution* (completed / `RIG FAIL`) · *observation* (what was seen) · *conformance* (satisfies / violates the documented claim / not applicable) |
| **Outcome** | `CONFIRMED` (the claim held) · `CONFIRMED-FALSE` (it did not) · `NOT-OBSERVED` (could not be reproduced; not asserted) · `HOST` (a toolchain or host behaviour, not silicon) |
| **Status** | `accepted` · `superseded → EF-NNN` · `retracted` (with the reason) — the entry's lifecycle, not its result |
| **Feeds** | The KB YAML files and register entries it grounds |

The legend is the **Outcome** and **Status** rows together, these values and nothing else. An undeclared
variant is a defect in the entry. A ledger heading's leading token is its Outcome, and a qualifier after
it is carried to the field it names: `CONFIRMED` (characterisation) is Outcome `CONFIRMED` with Kind
`characterization`. A heading variant this rule cannot place is a record defect, listed as such in the
EF index, never silently accepted.

### 1.5.5 What a result does and does not support

- A result supports **its tested scope**. Wider wording needs a wider test.
- **Repeated identical runs show stability under one condition.** They add no input coverage and
  cannot remove a shared interpretation error, so confidence does not grow with the run count.
- **A negative measured once is not a property** (D2). Before recording an absence, state what would
  make it transient and check that.
- Say "no occurrence was observed in the tested configurations", never "safe". Say "within the
  exhaustively tested domain D, it occurred exactly when C held", never "C is the complete
  condition".

### 1.5.6 Acceptance and lifecycle

- An accepted result is **frozen**. It is corrected only by a new entry that supersedes it, and the
  old entry's status names the new one.
- A retracted result keeps its entry, marked with the reason. A disproven claim is as valuable as a
  confirmation, because it stops the claim coming back.
- The `.spin2` and the ledger entry are versioned. Raw logs and binaries are not; the recorded
  binary hash is what ties a later rebuild to the run.

## 1.6 Silicon errata investigations — how every one is done

### 1.6.1 Classification comes first, and it is not ours to bend

- Whether a finding is a silicon erratum, an anti-pattern or an open question, and which findings
  form one erratum, is decided by `p2-errata/CLASSIFICATION-GUIDANCE.md`:
  - one erratum is one trigger, one window or condition, and one workaround;
  - a shared mechanism alone never groups findings;
  - **documented behaviour is not an erratum, however surprising**.
- The classification is made where the design reading, Parallax's published intent and a run on
  silicon meet.

### 1.6.2 Authority is kept separate from how well we have mapped it

- An erratum's **authority** is either:
  - **listed by Parallax** (the Silicon Doc's KNOWN SILICON BUGS: E1, E2); or
  - **found on our bench and ratified by Stephen** (E3–E7; all seven approved for the manuals,
    2026-10-04).
- Its **characterization confidence** is how thoroughly our runs have mapped it. The two are
  independent: a Parallax-listed erratum can be sparsely mapped, and a bench-found one can be mapped
  thoroughly without becoming a vendor erratum.
- Our evidence refines an erratum's scope and its workaround's reach. It never replaces Parallax's
  own wording for a bug Parallax lists.

### 1.6.3 Test roles

One test can carry several roles. Roles are tags, not exclusive categories.

| Role | Question | Result |
|---|---|---|
| **Reproduction** | Can the deviation be observed under the stated conditions? | reproduced / not observed / inconclusive, with the raw values and applicability. Establishes the anchor, not the region |
| **Boundary map** (characterization) | Where does the behaviour change as the conditions vary? | The transition points tested, the cases around them, and the gaps. A suspected boundary is distinguished from one established exhaustively over a finite domain |
| **Workaround validation** | Does the workaround restore the required behaviour, within its claimed scope? | Supported or contradicted, with its restrictions and side effects |
| **Regression** | Has previously recorded behaviour changed after a board, toolchain or harness change? | Match or mismatch against the recorded baseline. A mismatch starts an investigation; it is never taken as evidence the silicon changed |

### 1.6.4 Shaping the investigation

1. **Anchor plus control.** A minimal reproducer that shows the erratum and a closely matched control
   that does not, with everything else kept the same and the difference recorded. Both are kept for
   good. The unmodified reproducer is never replaced by the workaround: without it, "the workaround
   works" cannot be told from "the trigger stopped occurring".
2. **Four boundaries, each asked explicitly:**
   - **trigger:** which inputs, states or sequences make it appear;
   - **effect:** which results, flags, registers, memory, pins or later operations it touches. Never
     stop at "the result is wrong" when a flag or a later operation may be the bigger consequence;
   - **persistence:** whether it ends with the operation, carries into later ones, or needs
     re-initialization;
   - **applicability:** which parts, boards, clocks and conditions.
3. **Probe each edge from both sides.** For a threshold: just below, at, just above, and further out.
   For a sequence: vary the preceding operation, the following one, the separation, the initial
   state, and once versus repeated. For a state: set contrasting initial states deliberately.
4. **Never assume the affected region is contiguous.** Failing at separations 0 and 1 and passing at
   2 does not show that every larger separation passes; sweep it.
5. **Isolate, then combine.** Single factors first, then the interactions a plausible mechanism
   suggests. Where the suspected trigger space is small and the erratum matters, test it exhaustively.
   Combination coverage covers only the factors and values chosen; it never proves no other trigger
   exists.
6. **Intermittent errata record a rate.** Trials, occurrences, resets and execution history, never
   just "reproduced". Example: E7, 43 of 64 hub alignments.

### 1.6.5 Validating a workaround

- Use **paired runs**: the reproducer as-is, then the same case with the workaround.
- Confirm the intended result **and** the relevant side effects.
- Repeat across the mapped affected region and its boundaries.
- Check the workaround **does not break cases that were not affected**.
- The workaround is its own claim, with its own result entry and its own coverage line.

### 1.6.6 Verdicts for an erratum run

Never one PASS/FAIL. A reproduction can succeed as an experiment while showing that the chip
violates its specification. Each run records:
- **execution**: completed, or `RIG FAIL`;
- **observation**: erratum signature present or absent;
- **conformance**: to the documented behaviour, satisfied or violated;
- **match** to the erratum baseline;
- **workaround assessment**, where the run applies one.

When the signature is absent where it was expected, the disposition is *investigate the setup or the
applicability*, never "fixed".

### 1.6.7 What an erratum record holds

The measured region is kept **separate from our explanation of it**. A record holds:
- the observed affected cases;
- the tested cases where the deviation was **not** observed;
- the untested cases;
- the hypothesized trigger rule, with the evidence for and against it;
- the validated scope of the workaround.

## 1.7 Carrying information forward

### 1.7.1 Into the served KB (what agents download)

- **The served-content boundary.** A statement is served only if it changes the code an agent
  writes, or stops it writing wrong code, and it can be stated with confidence (ruling 2026-11-09).
  Everything else stays in the repo for us:
  - where a fact came from (titles, EF numbers, run counts, file and line), which is stripped on
    delivery (doctrine overlay, *Provenance is for us*);
  - conflicts between documents;
  - our evidence quality;
  - what we do not know.

  The download-on-demand KB spends the agent's context, so every served line must earn its place.
- **How each case is written:**

| Documents | Bench | Served text |
|---|---|---|
| state it | untested, or agrees | The fact |
| state it | contradicts, **and** believing the document would produce wrong code | The measured fact plus the wrong expectation as guidance: "returns `$8000_000F`, not −1; test with `< 0`". No mention of Parallax or its documents |
| state it | contradicts, no code would differ | The measured fact only |
| silent | structural fact measured | The fact (one Rev C part settles it) |
| silent | magnitude measured | The value as a measured single-part value, never as a limit |
| contradict each other (or a listing, or the compiler) | settled | The settled fact; "not X" only by the same code-difference test |
| contradict each other | unsettled, matters to code | Not served until settled, or only a form correct under either reading |
| any | bounded run | The tested scope where using an untested form would produce different code |

- **What code may rely on.** Where a form exists that is correct under both the documented and the
  measured behaviour, the KB teaches that form. Otherwise it teaches the measured behaviour and states
  the assumption. This is carried by the keys the KB already serves (`silicon_errata.workaround`,
  `anti_patterns`, `limitations`). No reliance field is served; the states behind it live in the
  evidence record, joined to a claim through its `source:` line (ruling 2026-11-09).
- **An unknown is ours to turn into a known.**
  - If no code depends on it, it is not served, and is recorded in `KNOWLEDGE-GAPS.md`.
  - If code depends on it, it is a bench question (or a partner's, as XF). The measured fact is
    served once the run is accepted.
- **An absence is served only when it stops wrong code** — in the YAML only; a manual is judged by
  §1.7.2 (Stephen, 2026-12-23: *"why is a missing
  specification mentioned at all in yaml how does this benefit a consuming agent?"*):
  - a missing figure, rating, count or rule (no SNR figure, no per-statement clock count, no stack
    size, no naming rule) is **not served**; it goes to `KNOWLEDGE-GAPS.md` if worth keeping;
  - where code must cope with the missing number, the KB serves **the action** ("size the stack by
    measuring its high-water mark", "time it with `GETCT()`"), never the absence;
  - a missing feature, setting or field that an agent would otherwise try to use is served as a
    fact about the chip or tool ("this mode has no slew-rate setting"), never as a fact about a
    document.
- **Wording:**
  - "always", "never", "guaranteed", "safe" and "complete" appear only where a document states them,
    or where the tested domain was finite and exhaustive;
  - a single-part magnitude is never written as a minimum or maximum;
  - a published limit is never widened by a measurement.
- **Every served erratum record has the same shape,** `silicon_errata.yaml` included:
  - `condition`, `effect`, `workaround`;
  - `not_affected` (tested, not observed);
  - `untested`, where code using an untested form would differ.

  Whether Parallax's KNOWN SILICON BUGS list carries an erratum is recorded on our side, not served.

### 1.7.2 Into the manuals

- **Manuals are driven by the YAML.** A manual carries the fact the KB carries, under the same
  evidence rules: tested scope, the wording rules, and single-part magnitudes never written as
  limits. It never names a difference between Parallax's documents and ours. That difference is
  resolved upstream (§1.7.3), not explained to the reader (ruling 2026-11-10).
- **A manual shares the YAML's facts and evidence rules, not its serving rules** (Stephen,
  2026-12-23: *"remember we are auditing .yaml the need for manuals is very different"*). §1.7.1's
  served-content boundary is the agent's bar. A human reader can use what an agent cannot: context,
  explanation, and what a specification does not give. So a line removed from the YAML is never
  removed from a manual on that ground alone; the manual is judged for its own reader.
- A manual carries only errata Stephen has ratified. E1–E7 are ratified, but each is stated
  self-contained at the point of use: no E-number, and no citation to our unreleased P2 Errata.
- The source citation waits until Parallax publishes the amended Silicon Doc.

### 1.7.3 To Parallax

This is how a difference between Parallax's documents and the chip, or between the documents
themselves, is resolved (ruling 2026-11-10):
1. A documentary error our evidence proves is filed in `SOURCE-ERRATA.md` with the exact source
   text and the run (or compile) that proves it. A suspicion is not filed.
2. It is fed back to Parallax. Sending it is Stephen's, because it leaves the repository.
3. When Parallax publishes a corrected edition, it is ingested (`ingest-source`). The entry closes
   and the difference disappears; the YAML already carries the right fact.
4. At that ingestion, every served trap that exists only because the old document stated the wrong
   thing (its "not X" half) is re-checked against the new edition.

### 1.7.4 What stays in the repo

The full result record (§1.5.4), the classification reasoning, register entries, raw-log references
and every number about how we know something.

## 1.8 The audits this Part defines

**A. Run audit: did our bench runs and erratum investigations meet §1.5 and §1.6?**
- Each accepted EF entry and each erratum record is read against the §1.5.2 design rules, the
  §1.5.4 record and, for errata, §1.6.3–§1.6.7.
- Each gets one verdict:
  - **meets the standard;**
  - **record incomplete:** the run is sound, but fields are missing; they are filled in the EF index,
    never by editing the frozen entry;
  - **needs more work:** a named gap such as no negative control, no discriminator, or an untested
    boundary the KB's wording reaches past. The result is a specific bench question;
  - **does not support its claim:** the claim is narrowed or withdrawn in the KB, and a superseding
    entry follows the re-run.

- **Every conflict among Parallax's sources in `SOURCE-ERRATA.md` is triaged** under §1.5.1: it is
  either settled by the stronger artifact (named), or gets a bench question in
  `VERIFICATION-OPPORTUNITIES.md` with its discriminator, or is a printing slip.

**B. Carry-forward audit: does the served KB say what §1.7 requires?**
- Both directions of the served-content boundary:
  - every conflict where believing the documented statement would produce wrong code is served as a
    trap;
  - every served line that changes no code is removed. That includes "Parallax's documents also
    give…" clauses that pass no code-difference test, and served statements of what we do not know.
  - Each line's judgement is checked by a second reader.
- Every magnitude is framed as single-part.
- Every bounded run's scope and untested forms are served where they change the claim.
- No over-reaching words rest on a bounded run.
- Every erratum record is uniform.
- Findings are fixed in the same pass and released through `release-yamls`.

**Order:** A first, because its verdicts are B's worklist.

## 1.9 Rulings this Part rests on

| Date | Ruling (Stephen) |
|---|---|
| 2026-08-19 | Parametric characterization (ENOB, drift, envelopes) is out of scope: neither asked nor claimed |
| 2026-09-19 | Partner rigs: we specify, they run; results return as XF |
| 2026-09-25 | The erratum / anti-pattern / open classification governs, by reference to `CLASSIFICATION-GUIDANCE.md` |
| 2026-10-01 | A bench measurement replaces a weaker figure on the same point, and the weaker source is not mentioned; one erratum is one trigger with one workaround |
| 2026-10-04 | E1–E7 approved for the manuals; no E-number or P2 Errata citation until Parallax publishes |
| 2026-10-07 | A tool's limits are not KB facts |
| 2026-10-08 | Bench runs only where the ingested sources are silent |
| 2026-10-09 | Tests we publish from must prove their answer beyond doubt; our reasoning is not a source; the compiler decides legality |
| 2026-10-13 | Derived content does not ship |
| 2026-11-09 | This document is the master for trust. The three sources are distinguished by the question each answers. Served-content boundary: a statement is served only if it changes the code an agent writes, or stops it writing wrong code, and can be stated with confidence; everything else stays in the repo. Every conflict, whether bench against document or within Parallax's sources, is called out on our side. A documentation conflict about how the P2 runs warrants a bench run. All our parts are Rev C, so multi-part runs are rarely the right tool |
| 2026-11-10 | Manuals are driven by the YAML and never name a documentary difference. Documentary issues are fed back to Parallax, and the difference disappears when the corrected edition is ingested |
| 2026-11-10 | §1.5.4 gains an **Outcome** row (`CONFIRMED` · `CONFIRMED-FALSE` · `NOT-OBSERVED` · `HOST`) beside the lifecycle **Status** row, and the closed legend is the two rows together — a drafting correction that changes no rule ("yes A", on the evidence-trust plan's Q4) |

## 1.10 Decided by the audits, not in advance

- **Every served "Not documented" and "Not established" is classified first.** Each one is sorted
  as:
  - no code depends on it;
  - benchable on our rig;
  - needs a partner's rig;
  - needs external hardware or pins our rig does not drive;
  - out of scope.

  What each class gets is decided only after the classification exists.
- **The EF index covers every accepted entry,** because the run audit (§1.8 A) reads every one, and
  the index is what that audit produces.

---

# Part 2 — Catalog

> Backing doc #1 of the ingestion quad (with the README dashboard + `DOCUMENT-LINEAGE` + `KNOWLEDGE-GAPS`).
> The dashboard's **Auth** column derives from this catalog. Tiers rank **documents against
> documents**; how a document's claim meets a bench result is Part 1 §1.2–§1.3.
> Per-source assignments marked _(re-ground)_ are confirmed during the verification pass. _Live 2026-06-12._

## Source-ID scheme  ‹decision: folder slug = canonical ID›
The **`sources/<slug>/` folder name IS the canonical source ID** (e.g. `silicon-doc`, `smart-pins-titus`,
`spin2-v55`). Reference a source anywhere as the grep-sigil **`src:<slug>`**. The **edition** (v51a, rev 5, …)
is a *field*, never part of the ID — except frozen lineage editions, which each keep their own version-suffixed
folder (`spin2-v51` prior, `spin2-v55` current). Where a doc has been called other names, list the **aliases**
so lookups resolve. Genuine gaps (a source with no ID/tier) are surfaced, never invented.

| Canonical ID (slug) | Aliases / former names |
|---------------------|------------------------|
| `spin2-v55` | `spin2_lang_ref_v55` *(renamed 2026-06-12)* · "Spin2 Language Reference v55" |
| `spin2-v51` | spin2-v51a · "Spin2 Documentation v51" |
| `smart-pins-titus` | "Smart Pins (Titus)" · SPTutTItus · "Smart Pins rev 5" |
| `smart-pins` | "P2 SmartPins" · smart-pins community doc |
| `hardware-verification` | "empirical evidence" · "hardware tests" · `external-sources/hardware-verification` |
| `p2-hub75-adapter` | #64032 · "P2 Eval HUB75 Adapter Board" · "HUB75 adapter" · "RGB LED matrix adapter" · "LED panel interface" · "HUB75E Adapter for P2 Eval" *(the schematic's title)* *(folder created 2026-08-26 from two loose captures in `sources/`; ingested 2026-10-10 from the designer's schematic)* |
| _…seed the rest during the research pass…_ | |

## Trust tiers (existing mechanism — adopted as-is)
| Tier | Meaning | How to use |
|------|---------|-----------|
| 🏆 Authoritative | A revision of an official Parallax document. A person's clarifications, forum posts and comments, the chip designer's included, are hints that need proving (bench, or a Parallax document revision) and are never cited as a source of a fact (ruling 2026-11-25) | cite without verification; wins conflicts |
| 🟢 Green | Community-validated, cross-verified, tested | trusted; light verification |
| 🟡 Yellow | Community / unverified | corroborate before use (cross-check role) |
| 🔴 Red | Contradicted / P1-applied-to-P2 / untrusted | do not use |
| ⚠️ Draft/Partial | Official but incomplete / not fully vetted | trusted on what it covers; flag the gaps |

## Conflict-resolution precedence (authority order)
**hardware-verification** (a clean run on real P2 silicon — empirical ground truth; see `external-sources/hardware-verification/`) → `pnut_ts` compiler (matched edition) → Silicon Doc → P2 datasheet / spec-sheet → instructions-CSV → community / cross-check.
A designer's clarification is a hint and has no place in this order: it is proved by a bench run or a Parallax document revision, and only then does the proof carry weight. _(from `ingest-source` §4 corroboration matrix)_

## Per-source trust assignments  ‹seeded — re-ground in the research pass›
| Source | Tier | Origin / rationale | Edition |
|--------|------|--------------------|---------|
| silicon-doc | 🏆 | Parallax — Propeller 2 Documentation, the P2 architecture reference (written by Chip Gracey; the standing is the Parallax document revision, not the person) | **v35 (Rev B/C silicon), CONFIRMED 2026-08-26** — re-extracted DOCX-primary from `Parallax Propeller 2 Documentation v35 - Rev B_C Silicon.docx`; edition read off the document itself (`v35 (Rev B/C silicon)`, `P2X8C4M64PES`, `LPD1941 (Rev B) or LHU2019 (Rev C)`, dated 2021-05-18). Tier unchanged at 🏆 and now better earned: 48/48 tables recovered where the prior capture had none. **One qualification worth carrying:** the document is not self-consistent everywhere — its self-contradictions are the Silicon Doc entries in the kind-(i) group of `SOURCE-ERRATA.md` (*Errata by kind*, "(i) A document against itself"), E-014 is an omission found in this edition, and E-015 is a section that omits a bug the document's own review thread raises (the reply there is a hint; the omission is argued from the document's text). 🏆 means highest available authority, not inerrant. |
| hardware-verification | 🏆 | **empirical** — the chip's own behavior, proven by test (`external-sources/hardware-verification/`) | running ledger |
| Spin2 Language Reference | 🏆 | Parallax — language spec; matched-compiler edition | v55 |
| pnut-ts-pasm-ref | 🏆 | matched compiler — ratified authority for PASM | _(verify)_ |
| chip-gracey-clarifications | 🟡 hint | Chip Gracey's clarifications are hints that need proving (bench, or a Parallax document revision) and are never cited as a source of a fact (ruling 2026-11-25) | — |
| p2-datasheet · p2-spec-sheet | 🏆 | official Parallax hardware specs | _(verify)_ |
| p2-hardware-manual | 🏆 | official Parallax — **P2X8C4M64P Hardware Manual** (release, not draft). Core hardware reference. **Re-ingested DOCX-primary 2026-08-24** (7 passes; tier re-confirmed 🏆 — release document, matching edition, no conflicts against it). Carries clean table structure for four tables the **p2-datasheet** PDF lost, so it is the datasheet's **cross-check partner** for electrical/pin-mode facts. **Aliases:** Hardware Manual, P2X8C4M64P, P2 hardware reference. | Nov-2022 |
| Edge modules · eval board · add-on boards | 🏆 | official Parallax product guides | _(verify)_ |
| Accessory Set schematic (#64006-ES), Rev A | 🏆 | official Parallax **schematic**, 8 sheets, Rev A "engineering sample", last update 18 Dec 2018 (PDF git-ignored). **Only sheet 6, Control, has been read** (2026-12-22, rendered page): 470 ohm in series with each button and LED, no pull resistor on a button pin. Scope: the Rev A set; no schematic of the individually sold boards is held. Read record: `sources/p2-eval-add-on-boards/p2-eval-add-on-boards-complete-extraction-audit.md`, *Third source*. |
| HyperRAM/HyperFlash Add-on (#64004-ES) | 🏆 | official Parallax product guide (board Rev A, Open Source Hardware CC BY-SA 4.0). Ingested 2026-06-22 via forced OCR (corrupt PDF text layer); pin map triple-validated. **Aliases:** 64004-ES, HyperRAM, HyperFlash, HyperBUS, hyper memory add-on. | Guide v1.0 (2019) |
| p2-click-adapter (#64008) | 🏆 | official Parallax **schematic**, Rev A 2020-08-10, **Open Source Hardware CC BY-SA 4.0**. **Given its own row rather than folded into "add-on boards" because its provenance is unusual: there is NO user guide for this board** — the schematic plus the MikroElektronika mikroBUS standard are the complete documentation set. Ingested 2026-08-26 by **rendered-page visual read**; the sheet is vector art with its text converted to curves, so no text-extraction path can work on it (proven by negative control: 0 occurrences of every net and refdes token). All 12 pin offsets confirmed, 0 corrections. **Limit of this tier:** it is authoritative for the P2-side wiring only — Click-side signal MEANINGS come from the mikroBUS standard, which this repo does not hold (→ G-022). | Rev A (2020-08-10) |
| p2-hub75-adapter (#64032) | 🏆 | **The designer's own documents — golden source** (admission route 2, below). Iron Sheep Productions, LLC designed, makes and sells this board through the Parallax store; Stephen M Moraco is its designer. **Ingested 2026-10-10** from the board's **schematic**, *"HUB75E Adapter for P2 Eval"*, **H/W Rev 1.4, 2020-11-25** (KiCad, one sheet, no text layer → rendered-page visual read with OCR as the second leg; `p2-hub75-adapter-netlist.md`), plus the **designer's statement of 2026-10-10** for the three figures the sheet does not carry: hand-measured board size, current draw, maximum clock (`p2-hub75-adapter-designer-statement-2026-10-10.md`). **Supersedes** the three authored captures (`official-specs`, `complete-pinout`, `preliminary-knowledge`), retired to `archived/` after the schematic proved six of their claims wrong (`p2-hub75-adapter-complete-extraction-audit.md`). Feeds `deliverables/ai/P2/hardware/hub75_adapter.yaml`. **Aliases:** 64032, HUB75 adapter, HUB75 Adapter Board, P2 Eval HUB75 Adapter, HUB75E Adapter for P2 Eval, RGB LED matrix adapter, LED panel interface. | schematic H/W Rev 1.4 (2020-11-25) · designer's statement 2026-10-10 |
| rom-booter | 🏆 **for what the ROM does** | **P2 boot code itself** — `rom_booter_v33_01j.lst`, the assembly listing of the **silicon** boot ROM (`ver = "G"`, *Prop2 Silicon v2*). A distinct trust category from documentary sources: this is **what the silicon actually runs**, so on boot behaviour it outranks prose that describes it — which is why E-014 (the Silicon Doc omits microSD boot) resolves against the Silicon Doc and not against this. Was 🟢 *"because neither has had an audit or cross-source pass"*; both now exist — audit of record `sources/rom-booter/rom-booter-complete-extraction-audit.md` (2026-11-27) and the formal-set conflict sweep (`central-analysis/FORMAL-SET-CONFLICT-SWEEP.md`, which counts it among the 25) — so the row's own condition for 🟢 no longer holds. **Raised to 🏆 2026-12-01; confirmed by Stephen the same day ("yes keep it").** **`ROM_Booter.lst` is the 2018 FPGA build: lineage only (ruled 2026-11-25), never evidence of what the silicon does** (`DOCUMENT-LINEAGE.md`). | silicon ROM v33_01j |
| flash-loader | 🟢 | `flash_loader.spin2` and its Theory of Operations. **Not counted (ruled 2026-11-25):** *"The flash loader changes potentially with each compiler release, so I wouldn't count it, and it's probably not useful to count it anyway."* No audit or cross-source pass is owed. | changes with each compiler release |
| parallax-wx-wifi (#32420) · p2-wx-adapter (#64007) · propplug-rev-e (#32201) · p2-universal-motor-driver (#64010) | 🏆 | official Parallax peripherals (WX/adapter/motor-driver **re-extracted 2026-06-27**; **Prop Plug Rev E re-extracted 2026-06-29**, addon-wave-2026-06; prior captures archived §0.6). **Aliases:** WX ESP8266 Wi-Fi module, P2-WX adapter, Universal Motor Driver RevB, **Prop Plug, PropPlug, FTDI FT231X programming adapter, USB-to-serial programmer**. | guides v1.0 / RevB v2.0 / Prop Plug doc v3.0 (Rev E) |
| p2-microSD-addon (#64009) · P2-RTC-Add-on (#64013) · P2-HD-Audio-Add-on (#64014) | 🏆 | official Parallax add-on board guides — **ingested 2026-06-27** (addon-wave-2026-06). **Aliases:** P2 microSD Add-on/Accessory; P2 RTC Add-on (NXP PCF8523); P2 HD Audio Add-on Set (AKM AK5704EN codec). | guides 2022 |
| AK5704 datasheet (companion to #64014) | 🏆 **own-chip facts only** (admission route 3) | AKM *"AK5704 Low-Power 4-ch 32-bit ADC with MIC-Amp"*, document 019000890-E-01, **Rev.1**, 2022/01, 109 pp. **Was 🟡 cross-check until 2026-10-10;** by route 3 (below) it is now citable for facts about the **AK5704 chip itself** — I2C address (`%001000C`, set by the CAD pin), register map $00-$46, SDTO2E / TDMIN pin behaviour, 400 kHz I2C — and **never** for a claim about the #64014 board or the P2 (CAD level, pull-ups, wiring: the board guide or unknown). Short ingestion 2026-10-10: `ak5704-datasheet-text.txt` + `ak5704-datasheet-reading.md`. Feeds the `adc_codec_chip` block of `hardware/addon-hd-audio.yaml`. | Rev.1 (019000890-E-01, 2022/01) |
| PCF8523 datasheet (companion to #64013) | 🏆 **own-chip facts only** (admission route 3) | NXP *"PCF8523 Real-Time Clock (RTC) and calendar"*, *Product data sheet*, **Rev. 7 — 28 April 2015**, 78 pp. (PDF held in `P2-RTC-Add-on/NO-COMMIT/`, git-ignored). Citable for the **PCF8523 chip itself** — I2C address ($68, write $D0 / read $D1), register map 00h-13h, BCD, software reset ($58 to Control_1), CLKOUT frequencies, I2C clock limits — and **never** for a claim about the #64013 board or the P2 (pull-ups, wiring, driver speed: the board guide or unknown). Short ingestion 2026-10-10: `pcf8523-datasheet-text.txt` + `pcf8523-datasheet-reading.md`. Feeds the `rtc_chip` block of `hardware/addon-rtc.yaml`. | Rev. 7 (28 April 2015) |
| TSL235R datasheet (companion to P2AN004) | 🏆 **own-chip facts only** (admission route 3) | TAOS *"TSL235R Light-to-Frequency Converter"*, document **TAOS038E**, **September 2007**, 10 pp. (PDF held in `tsl235r/NO-COMMIT/`, git-ignored; it prints no "Rev.", so the document number is the edition). Citable for the **TSL235R chip itself** — supply range and maximum, decoupling, output high level, dark frequency, output frequency against irradiance — and **never** for a claim about a board or the P2. Short ingestion 2026-12-24: `tsl235r-datasheet-text.txt` + `tsl235r-datasheet-reading.md`. Feeds `application-notes/p2an004-frequency-rotation-rc-timing-measurement.yaml`. | TAOS038E (September 2007) |
| APS6404L-3SQR datasheet (companion to #P2-EC32MB) | 🏆 **own-chip facts only** (admission route 3) | AP Memory *"APS6404L-3SQR QSPI PSRAM"*, **Rev. 2.3 — Apr 30, 2020**, 24 pp. (PDF held in `aps6404l/NO-COMMIT/`, git-ignored). Citable for the **APS6404L-3SQR chip itself** — organization, supply range, clock limits by burst mode, temperature grade, CE# low time — and **never** for a claim about the #P2-EC32MB module or the P2 (chip count, pins, supply on the board: the module guide or unknown). Short ingestion 2026-12-24: `aps6404l-datasheet-text.txt` + `aps6404l-datasheet-reading.md`. Feeds the PSRAM statements of `hardware/edge-32mb-module.yaml`. | Rev. 2.3 (Apr 30, 2020) |
| p2-instructions-csv | 🏆 | Parallax's instruction spreadsheet (instruction rows with encodings, timing and flag columns); a trusted source (ruling 2026-11-25) and one of the 25 formal documents. Audit of record `sources/p2-instructions-csv/p2-instructions-csv-complete-extraction-audit.md`. | P2 Instructions v35 — Rev B/C Silicon (`.csv`) |
| p2-qa-spreadsheet | 🟢 | A scratchpad question-and-answer list (`Propeller 2 Questions & Answers.xlsx`, 991 rows), not instruction data. **Outside the formal set (ruled 2026-11-25):** *"that's probably hints more than real information. Let's just leave it classified as it is."* Tier kept; no cross-source pass. | — |
| PASM2 Manual (Parallax) | ⚠️ Draft/Partial | official but preliminary / not fully vetted | Nov-2022 |
| smart-pins | 🟢 | Jon Titus's smart-pins document as a 54-page PDF render (`P2 SmartPins-220809.pdf`): by its own page header the **same rev 5 (2020-06-11)** as the Titus row below (`DOCUMENT-LINEAGE.md`). Community, not Parallax. **Outside the formal set; current tier kept (ruled 2026-11-25, "yes A").** | rev 5, 2020-06-11 (PDF render) |
| Smart Pins (Titus) | 🟡 | community (Jon Titus), not Parallax — **cross-check** role. **Outside the formal set; current tier kept (ruled 2026-11-25, "yes A").** Same edition as the `smart-pins` row (`DOCUMENT-LINEAGE.md`). Ingested rev5 2026-06-12: corroborates the mode taxonomy, but a WRPIN bit-field table here was **demonstrably wrong** (x101/x111 swapped vs silicon-doc, caught in peer review #21) — **never an encoding/bit-field authority**; use for technique/app-note color only. | rev 5 |
| iron-sheep-compiler | 🟢 | validated / Iron Sheep production | _(verify)_ |
| taqoz · quick-bytes-code · p2docs-github-io · marketing-materials | 🟡 | community / informal | _(verify)_ |
| p1-propeller-manual · p1-datasheet | 🏆 | official Parallax (P1) | _(verify)_ |
| desilva-p1-tutorial | 🟢 | community tutorial (P1) | _(verify)_ |

## Hardware part numbers  ‹Parallax board SKUs — carried from old AUTHORITATIVE-SOURCES›
| Board (source) | Part # |
|----------------|--------|
| p2-eval-board (Rev C) | #64000 |
| edge-standard-module | #64000-ES |
| edge-32mb-module | #64000-32MB |
| edge-module-breadboard | #64020 |
| edge-breakout-board | #64029 |
| edge-mini-breakout | #64019 |
| p2-wx-adapter | #64007 |
| p2-microSD-addon | #64009 |
| p2-universal-motor-driver | #64010 |
| P2-RTC-Add-on | #64013 |
| P2-HD-Audio-Add-on | #64014 |
| p2-hub75-adapter | #64032 |
| parallax-wx-wifi | #32420 |

## Admission & usage  ‹carried from old AUTHORITATIVE-SOURCES›
**Authoritative-tier admission criteria** (all four required): (1) official Parallax documentation; (2) current/production version; (3) covers P2 (not P1) specs; (4) complete (not draft/partial). *A draft/partial official doc gets ⚠ Draft, not 🏆.*

**Admission route 2 — the designer's own hardware** (Stephen, 2026-10-10). For a board Stephen M Moraco designed, built and sells (Iron Sheep Productions, LLC), his documents for it (schematics, specifications) and his hand measurements are **golden sources**, 🏆 for that board, equal to a vendor primary. Each statement he gives is recorded verbatim, dated, in the board's source folder, and a KB page cites it by name and date. When he hands over another such document, add the board here.

| Designer's-own board | Part # | Golden documents held |
|---|---|---|
| P2 Eval HUB75 Adapter (`p2-hub75-adapter`) | #64032 | schematic *HUB75E Adapter for P2 Eval* H/W Rev 1.4 (2020-11-25); designer's statement 2026-10-10 |

**Admission route 3 — a chip maker's datasheet, for its own chip** (Stephen, 2026-10-10). A chip maker's own datasheet is a citable source for facts about **that chip only**: the I2C address, registers, reset values, pin behaviour. It is **never** a source for a claim about the Parallax board that carries the chip, or about the P2 — those come from the board's guide (or the designer's own documents, route 2), or are *unknown* until a document states them. Parallax's example drivers and a board schematic that is not ingested may not be cited either. Each citation gives the datasheet's **printed title, its printed revision (and date), and the page**; the claim-sourcing gate (`audit-yaml-claim-sourcing.py`) refuses a datasheet citation with no revision, a stale revision, no page, or one that names our text extract / reading file instead of the datasheet. A KB page keeps the chip's facts in a block of their own, with their own `source:`.

| Chip datasheet | Chip | Board / KB page | Printed title · revision |
|---|---|---|---|
| AK5704 (`P2-HD-Audio-Add-on`) | AKM AK5704EN | #64014 · `hardware/addon-hd-audio.yaml` (`adc_codec_chip`) | *AK5704 Low-Power 4-ch 32-bit ADC with MIC-Amp* · Rev.1, 019000890-E-01, 2022/01 |
| PCF8523 (`P2-RTC-Add-on`) | NXP PCF8523 | #64013 · `hardware/addon-rtc.yaml` (`rtc_chip`) | *PCF8523 Real-Time Clock (RTC) and calendar* · Rev. 7, 28 April 2015 |
| TSL235R (`tsl235r`) | TAOS TSL235R | no Parallax board · `application-notes/p2an004-frequency-rotation-rc-timing-measurement.yaml` | *TSL235R Light-to-Frequency Converter* · TAOS038E, September 2007 |
| APS6404L-3SQR (`aps6404l`) | AP Memory APS6404L-3SQR-ZR | #P2-EC32MB · `hardware/edge-32mb-module.yaml` | *APS6404L-3SQR QSPI PSRAM* · Rev. 2.3, Apr 30, 2020 |

**Usage (AI consumers + developers):** treat 🏆 Authoritative as the highest documentary authority — cite it, and among documents conflicts resolve in its favor. Where an accepted bench run disagrees, Part 1 §1.2–§1.3 decides, not the tier. 🟢 Green = trusted, light verification. 🟡 Yellow = corroborate before use. All derived docs must align with Authoritative sources.

## Maintenance
Updated by `ingest-source` on each ingestion (new source → assign a tier; edition change → re-confirm). The dashboard's
Auth column reads tiers **from here** — manuals derive trust from this catalog, they don't re-tier. Genuine gaps (a source
with no assignment) are surfaced for the user, never invented.
