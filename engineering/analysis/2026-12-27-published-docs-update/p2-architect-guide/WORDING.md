# Architect's Guide: wording changes, before and after

In page order. Only wording changed. One table cell is reworded too: the Place-and-route row in Appendix A.

## Feasibility comes before design

**1. Before:** The sharpest version of the question is to ask what the hardware can even do before you build around it.

**After:** Ask what the hardware can do before you build around it.

**2. Before:** with it is the honest question of what's *practical*: sixty frames a second is already more than an

**After:** with it is the question of what's *practical*: sixty frames a second is already more than an

## Choosing the parts, the buses, and the partition

**3. Before:** Picking one of those is a design decision worth making on purpose.

**After:** (deleted)

## Chapter 2: Learning the Hardware

**4. Before:** Now the part nobody advertises: on a real project, most of the early effort goes into simply

**After:** On a real project, most of the early effort goes into simply

## Voltage, pins, and the physical budget

**5. Before:** Pins. This is the "Pins" the book's title promises, and it's where a design first meets the wall of a finite resource.

**After:** Pins are where a design first meets a finite resource.

## What you have to build yourself

**6. Before:** A special case worth naming: some devices don't run *your* code at all — they run *their own*,

**After:** Some devices don't run *your* code at all — they run *their own*,

## The logic analyzer

**7. Before:** Through all of it, one instrument does the heavy lifting: the logic analyzer.

**After:** Through all of it, the instrument you rely on most is the logic analyzer.

**8. Before:** shows how, in its chapter on capturing pins — but it is worth knowing the option exists before you

**After:** shows how, in its chapter on capturing pins — but consider it before you

## Where this leaves you

**9. Before:** Not one cog has been assigned yet — and that is the point.

**After:** Not one cog has been assigned yet.

## Part II — Thinking in P2: Functional Decomposition

**10. Before:** We're going to do something different now. So far — in the material that brought you this far — the work has been to *describe*: the chip, and the system you're building around it.

**After:** So far, the work has been to *describe* the chip and the system you're building around it.

**11. Before:** The good news is that the P2 makes the reasoning unusually concrete.

**After:** The P2 makes the reasoning unusually concrete.

**12. Before:** One thing before we start, and it matters enough that it shapes this whole part: **there

**After:** **There

## Chapter 3: Computing in Space, Not Just in Time

**13. Before:** Start with the idea that makes the rest of this part worth the effort. It's the one you

**After:** Start with an idea you

**14. Before:** Here's where we cash it in.

**After:** (deleted)

**15. Before:** These aren't just two speeds; they're two fundamentally

**After:** These are two fundamentally

**16. Before:** That sentence is the reason this part exists. The whole discipline of P2 decomposition is, at bottom, the practice of keeping your design on the *spatial* side of that line — of

**After:** P2 decomposition is the practice of keeping your design on the *spatial* side of that line — of

**17. Before:** Everything that follows is in service of that.

**After:** (deleted)

**18. Before:** The deep treatment of this space-versus-time framing — including an honest account of what the P2 borrows from FPGA thinking and, just as importantly, what it *doesn't* — is in

**After:** The deep treatment of this space-versus-time framing — including what the P2 borrows from FPGA thinking and what it *doesn't* — is in

**19. Before:** Here, the thesis is enough:

**After:** In short:

## Chapter 4: Where Object Shape Comes From

**20. Before:** Here's the central move of this whole part, stated plainly: on the P2, the shape of your object set is not a matter of taste picked from a menu. It is *derived* by reconciling a

**After:** On the P2, the shape of your object set is *derived* by reconciling a

**21. Before:** That distinction has a practical payoff.

**After:** (deleted)

## Two axes, co-designed

**22. Before:** And here is the insight that makes the P2 special to design for: *that physical axis is not only a constraint — it's a decomposition tool in its own right.*

**After:** That physical axis is a constraint, and *it's also a decomposition tool in its own right.*

**23. Before:** runs it?" are not two questions asked in sequence — they're one decision, made together.

**After:** runs it?" are one decision, made together.

**24. Before:** The two axes are co-designed, and they keep each other honest.

**After:** The two axes are co-designed, and each checks the other.

## The failure this prevents

**25. Before:** It's worth naming the mistake all of this exists to prevent, because it's the natural thing to do and it looks fine right up until it doesn't.

**After:** The mistake all of this exists to prevent is the natural thing to do, and it looks fine at first.

## Chapter 5: The Forces That Do the Cutting

**26. Before:** A word on emphasis before we start: for each force, the *why* matters more than the *what*.

**After:** For each force, the *why* matters more than the *what*.

## Force 1 — Who owns this wire?

**27. Before:** This isn't "a race you might lose." A

**After:** A

**28. Before:** And notice what decides the *shape* of that transport — it's the

**After:** The *shape* of that transport comes from the

## One owner, several shapes

**29. Before:** ### One owner, several shapes

**After:** ### Three forms an owner can take

**30. Before:** The trap here is believing "one owner" forces one shared copy of the driver code — it doesn't.

**After:** "One owner" does not force one shared copy of the driver code.

**31. Before:** The through-line is worth carrying away: don't confuse the *rule*

**After:** Don't confuse the *rule*

## Force 2 — What does each seam promise?

**32. Before:** There's a design *stance* hiding in that second contract, worth pulling out because it shapes how a

**After:** The second contract also shapes how responsive a

**33. Before:** One of these carries a caution the others don't.

**After:** (deleted)

**34. Before:** Why is this a *design* act on the P2 rather than a detail? Because the P2 has no operating

**After:** This is a *design* act on the P2 because the P2 has no operating

**35. Before:** That absence is a feature: it means

**After:** That means

## One seam, three planes

**36. Before:** Here's the part that sharpens Force 2 from a single choice into a real tool.

**After:** (deleted)

**37. Before:** Notice they're ranked by the cost of getting them wrong, and you spend your design care in

**After:** They're ranked by the cost of getting them wrong, and you spend your design care in

**38. Before:** There's one small discipline from the control plane worth carrying away by name, because it

**After:** One discipline from the control plane

## Force 3 — Where do two cadences meet?

**39. Before:** Two kinds of adapter fall out, and they're worth telling apart:

**After:** There are two kinds of adapter:

**40. Before:** There's a placement question hiding inside the sampler, and it's worth surfacing because it's easy to get lazily wrong.

**After:** The sampler also raises a placement question, and it's easy to get wrong.

**41. Before:** That second reason is a real one, and it's the first hint of a judging tool we'll sharpen later: a cut can be correct and still be one

**After:** That second reason returns later as a judging tool: a cut can be correct and still be one

**42. Before:** And there's a third situation that belongs to this force, where it collides with Force 1 in a way worth seeing.

**After:** In a third situation, this force collides with Force 1.

**43. Before:** That's a gift, but it's also *more cadence boundaries to cross*: every time

**After:** That also means *more cadence boundaries to cross*: every time

**44. Before:** The fabric got wider; mind the seams between its cells.

**After:** (deleted)

## Force 4 — How high does each piece sit?

**45. Before:** The honest answer is not a line count and not a component count. It's this:

**After:** The answer does not come from a line count or a component count:

**46. Before:** On the P2 this force negotiates against a hard limit, and you should know it's there:

**After:** On the P2 this force works against a hard limit:

## Reconciling the forces

**47. Before:** Here's the thing the four-forces list can hide: the real skill isn't applying each force, it's *reconciling* them, because they pull against each other and against plain simplicity.

**After:** The real skill is *reconciling* the forces, because they pull against each other and against plain simplicity.

## Keeping a budget

**48. Before:** The budget earns its keep through one sharp signal.

**After:** The budget gives you one clear signal.

**49. Before:** There's an honest

**After:** There is one

## Judging the cut

**50. Before:** This is the part most worth slowing down for, because it turns "that seems cleaner" into something you can actually check.

**After:** Take this part slowly: it turns "that seems cleaner" into something you can actually check.

**51. Before:** Four tools, in increasing sharpness:

**After:** There are four tools:

**52. Before:** *countable* — it stops being a vibe.

**After:** *countable*.

**53. Before:** **Change-coupling — the sharpest tool.** The second tool sharpens the first: rather than *count* what

**After:** **Change-coupling.** The second tool refines the first: rather than *count* what

**54. Before:** On the P2 the dangerous case is specific and worth memorizing:

**After:** On the P2 the dangerous case is specific:

**55. Before:** There's a P2-specific gift in this fourth tool.

**After:** The P2 makes this fourth tool easy to use.

**56. Before:** And there's no rule of one: several cogs can watch the same seam at once, because

**After:** Several cogs can watch the same seam at once, because

## A decomposition is revisable — expect to dial it in

**57. Before:** The four tools help you *judge* a cut, but they carry one honest caveat: a decomposition is not

**After:** The four tools help you *judge* a cut, but a decomposition is not

**58. Before:** That isn't a failure of skill; it's the nature of designing against hardware.

**After:** That is the nature of designing against hardware.

## The first-contact procedure

**59. Before:** One more property worth knowing: the procedure is **fractal**.

**After:** The procedure is also **fractal**.

**60. Before:** One more practice belongs to the method even though it runs *after* the code ships — because it's what keeps the method honest.

**After:** One more practice belongs to the method even though it runs *after* the code ships.

**61. Before:** **as-built audit** — tells you which of your forces were truly load-bearing, and it catches the one thing a forward derivation never can: the mechanism you *built but only half-adopted*

**After:** **as-built audit** — tells you which of your forces really mattered, and it catches what a forward derivation never can: the mechanism you *built but only half-adopted*

## Watching the method run: a walking robot

**62. Before:** quadruped "dog." Before we start, the one thing that matters most about this section: **this is one

**After:** quadruped "dog." **This is one

**63. Before:** That's the whole point of having a method rather than a catalogue.

**After:** (deleted)

**64. Before:** two I²C buses are multi-byte stateful protocols; they survive triage and need software owners — but hold on to the distinction the budget will hold you to: *no smart pin can own the I²C protocol*, yet

**After:** two I²C buses are multi-byte stateful protocols; they survive triage and need software owners. *No smart pin can own the I²C protocol*, yet

**65. Before:** What the physical axis bought here isn't fewer *owners* — it's fewer

**After:** What the physical axis bought here is fewer

**66. Before:** Now step back and notice what just happened — and especially what *didn't*. We never started from a parts list and reached for the nearest matching template.

**After:** We did not start from a parts list and reach for the nearest matching template.

## A second application, a different answer

**67. Before:** The strongest evidence that this is a method and not a catalogue is to watch it produce a *different* answer on a different application — so let's do that, quickly.

**After:** The same method gives a *different* answer on a different application.

**68. Before:** One nuance from this application's triage step is worth keeping, because it guards against applying a rule too

**After:** This application's triage step also guards against applying a rule too

**69. Before:** The point isn't the answer; it's that "you're

**After:** That "you're

**70. Before:** Notice what did and didn't carry over from the robot. None of these boundaries did — not the cog map, not

**After:** None of these boundaries came from the robot — not the cog map, not

**71. Before:** The *procedure* did. That is the entire claim of this part in one line:

**After:** The *procedure* did:

## Where this leaves you

**72. Before:** A closing word on how to hold all this.

**After:** (deleted)

## Designing the interface

**73. Before:** And a lesson that repays attention: every time you layer a new capability

**After:** Every time you layer a new capability

## Chasing performance

**74. Before:** Then there's the thing that keeps a P2 developer up at night in the best way: *performance.*

**After:** Then there is *performance.*

## Characterizing, then verifying

**75. Before:** And here's the quiet payoff: those measurements don't stay in a lab notebook — they *become the features and the limits of the product.*

**After:** Those measurements *become the features and the limits of the product.*

**76. Before:** verify: checksums, round-trip confirmation, and again the logic analyzer as the court of final appeal, proving the protocol is tight before you call it done.

**After:** verify: checksums, round-trip confirmation, and again the logic analyzer, proving the protocol is tight before you call it done.

## When the limit is yours, not the chip's

**77. Before:** ## When the limit is yours, not the chip's

**After:** ## When a project goes beyond your own expertise

**78. Before:** One honest note before we move on.

**After:** (deleted)

## The long tail

**79. Before:** ## The long tail

**After:** ## Keeping up after the first release

**80. Before:** And then the long tail the first release never shows you.

**After:** Then comes the work after the first release.

## Where this leaves you

**81. Before:** And a promise to close on.

**After:** (deleted)

## Part IV — The Same Work, with an Agent

**82. Before:** Be clear about what does **not** change.

**After:** (deleted)

## Chapter 10: Sufficient Guidance, Not the Perfect Prompt

**83. Before:** That is not the mindset this chapter teaches.

**After:** This chapter teaches a different mindset.

**84. Before:** worth asking is never "what words summon the result," it is:

**After:** to ask is:

**85. Before:** The reason this matters is the shape of the change an agent makes. The right image is not a faster typist; it is an **exoskeleton**.

**After:** The right image for an agent is an **exoskeleton**.

**86. Before:** And the corollary is important: you amplify what you *already know*, you

**After:** You amplify what you *already know*, you

**87. Before:** This is not a rule about which product to use — it's a permission slip: bring whatever

**After:** Bring whatever

**88. Before:** That is a better way to learn, not just a faster one.

**After:** (deleted)

## Chapter 11: Deciding and Learning, with an Agent

**89. Before:** The move worth naming here is the **theory of operations**: on first

**After:** The key step is the **theory of operations**: on first

**90. Before:** Which is the boundary worth stating plainly.

**After:** That is the boundary.

## Chapter 12: Through the Decomposition, with an Agent

**91. Before:** it is the place an agent is most easily misunderstood, in both directions.

**After:** an agent's part in it is easily misunderstood.

**92. Before:** architecture for you. Nor does it merely type faster while you do all of the thinking. The true account is narrower and more specific than either, and describing it in the abstract tends to produce exactly the two misreadings above.

**After:** architecture for you, and it does more than type faster while you do all of the thinking.

**93. Before:** So we will not describe it. We will run a derivation you have already watched: the walking robot

**After:** To see exactly what it does, we will run a derivation you have already watched: the walking robot

## The same nine steps, with an agent in the loop

**94. Before:** The triage is the step an agent changes most, and it is worth being precise about why.

**After:** The triage is the step an agent changes most.

**95. Before:** What you gained is not the answer; it is confidence

**After:** What you gained is confidence

**96. Before:** That matters more than it sounds.

**After:** (deleted)

**97. Before:** The other three (C2, C3, C5) are largely unchanged, which is worth saying plainly rather than inflating: naming a translator, separating per-unit trim from design constants, and owning a launch

**After:** The other three (C2, C3, C5) are largely unchanged: naming a translator, separating per-unit trim from design constants, and owning a launch

## What the agent does not own

**98. Before:** It is worth being exact about the division, because it holds at every step above.

**After:** One division holds at every step above.

## Chapter 13: Building and Shipping, with an Agent

**99. Before:** There's a deeper shift underneath all of this.

**After:** (deleted)

**100. Before:** It isn't drafting code for you to run and report back on; it is running its own experiment on silicon and reading its

**After:** It is running its own experiment on silicon and reading its

**101. Before:** And the long tail, the most demoralizing part of Part III, is where the agent earns its keep most surprisingly.

**After:** And keeping up after the first release, the most demoralizing part of Part III, is where the agent helps a great deal.

## Chapter 14: Beyond What You Could Build Alone

**102. Before:** Every phase you've just walked with an agent got cheaper, and that is the smaller half of the story. The change worth ending this part on is not the speed — it's the **reach**. The most important thing an agent changes is not the work you could already do, done faster; it's the work you *couldn't do at all* coming within reach.

**After:** Every phase you've just walked with an agent got cheaper. The larger change is the **reach**: work you *couldn't do at all* comes within it.

**103. Before:** Notice, too, that the same tool reads differently to different people.

**After:** The same tool reads differently to different people.

## In Closing

**104. Before:** There's a symmetry worth ending on.

**After:** (deleted)

## What transfers, and what doesn't

**105. Before:** Three honest qualifications keep the

**After:** Three qualifications keep the

**106. Before:** Hold those three in mind and the vocabulary is a gift: it imports decades of hardware-design

**After:** Hold those three in mind and the vocabulary is useful: it imports decades of hardware-design

## The terminology, mapped

**107. Before:** | Place-and-route | The synthesis step mapping a design onto physical gates and wires | *(no equivalent)* — you write software and launch cogs; nothing is synthesized | The sharpest "does not transfer": there is no P2 place-and-route at all |

**After:** | Place-and-route | The synthesis step mapping a design onto physical gates and wires | *(no equivalent)* — you write software and launch cogs; nothing is synthesized | Does not transfer: there is no P2 place-and-route at all |

**108. Before:** The last row is the one to remember.

**After:** (deleted)

## The logical axis — cohesion, coupling, and what to hide

**109. Before:** (this guide's **change-coupling**) is the sharpest tool in Chapter 6's "judging the cut" section — and the

**After:** (this guide's **change-coupling**) is one of the four tools in Chapter 6's "judging the cut" section — and the

## Where to Next

**110. Before:** That is the library.

**After:** (deleted)
