# XBYTE guide: wording changes, before and after

In page order. Only wording changed. Two code comments (13.3 and 13.4) and two table cells (19.7 and Appendix D) are reworded; every other listing and table is the same as before.

## Part I: The Landscape

**1. Before:** This Part is the map. It says what emulation is, why the Propeller 2 is unusually good at it, and the handful of things any emulator of the kind we build must reckon with — all before a single P2 instruction is named. Read it and you will meet the P2's dispatch machinery in the next Part already knowing what you are pointing it at, and why. If you have built emulators before, skim it; if you have not, it is the ground the rest of the book stands on.

**After:** This Part says what emulation is, why the Propeller 2 is unusually good at it, and the handful of things any emulator of the kind we build must reckon with — all before a single P2 instruction is named. If you have built emulators before, skim it; if you have not, read it closely, because the rest of the book assumes it.

## 1.1 What draws people to the P2

**2. Before:** Speed lives here too, honestly sized: the host runs its own instructions far faster than the one-to-a-few-megahertz classics, so for many **low-end** guests — simple 8-bit micros, only a few steps to reproduce each instruction — it keeps up with room to spare, sometimes beating the original outright.

**After:** Speed matters here too: the host runs its own instructions far faster than the one-to-a-few-megahertz classics, so for many **low-end** guests — simple 8-bit micros, only a few steps to reproduce each instruction — it keeps up with room to spare, sometimes beating the original outright.

## 1.2 The range of emulation — and where this book sits

**3. Before:** It is named here so you know the road exists — the closing chapter (Chapter 19) notes where it would branch off.

**After:** It is named here so you know it exists — the closing chapter (Chapter 19) notes where it would branch off.

**4. Before:** This framing serves whether or not emulation is new to you. If it is new, you now know the shape of the territory and where we are standing in it. If it is not, you know exactly which trade-offs we are *not* making.

**After:** (deleted)

## 1.3 How to read this book

**5. Before:** This guide is written for two readers, and it is one road with two on-ramps.

**After:** This guide is written for two readers.

**6. Before:** You will reach the P2's dispatch engine already understanding what it is *for*, instead of gathering its details and hoping they add up.

**After:** You will reach the P2's dispatch engine already understanding what it is *for*.

**7. Before:** The next chapter meets you in the middle: it lays out, in plain terms, the handful of concerns every emulator of our kind must answer — and then, at its end, gives you the vocabulary the rest of the book will speak.

**After:** The next chapter lays out, in plain terms, the handful of concerns every emulator of our kind must answer. It ends with the vocabulary the rest of the book uses.

## Chapter 2: What This Kind of Emulation Asks of You

**8. Before:** You have chosen a lane: reproduce the guest's *behavior*, one instruction at a time, and let exact timing go.

**After:** The kind of emulation in this book reproduces the guest's *behavior*, one instruction at a time, and lets exact timing go.

## 2.1 Where the guest lives — and where it comes from

**9. Before:** This is the first fork, and it decides more than any other.

**After:** This choice decides more than any other.

**10. Before:** When a guest is too big for on-chip memory, the P2's answer is to hold it, whole, in external memory — the decisions chapter (Chapter 7) explains why holding it whole beats shuffling it in and out, and it is the right instinct to carry.

**After:** When a guest is too big for on-chip memory, the P2's answer is to hold it, whole, in external memory — the decisions chapter (Chapter 7) explains why holding it whole beats shuffling it in and out.

## 2.2 State, not timing

**11. Before:** This is the lane you chose, and it is the right one for almost everything, because matching *state* is what makes programs run correctly, while matching *timing* exactly is a separate and far costlier project.

**After:** This is the right choice for almost everything, because matching *state* is what makes programs run correctly, while matching *timing* exactly is a separate and far costlier project.

## 2.5 When you step off the engine, the in-between work becomes yours

**12. Before:** ## 2.5 When you step off the engine, the in-between work becomes yours {#sec-2-5}

**After:** ## 2.5 Work between instructions needs a place to run {#sec-2-5}

**13. Before:** It comes with one catch worth planting now: it runs the loop so completely that it leaves **no gap** between one guest instruction and the next.

**After:** It runs the loop so completely that it leaves **no gap** between one guest instruction and the next.

**14. Before:** So there is a trade at the center of this whole book: take the free loop and you give up the one place that in-between work naturally lives; keep a place for that work and you run the loop yourself, at a small cost. Which is the bargain depends on how much your guest needs done between its instructions — and that is a decision you make per project, with eyes open.

**After:** This trade runs through the whole book: take the free loop and you give up the one place that in-between work naturally lives; keep a place for that work and you run the loop yourself, at a small cost. Which is the better choice depends on how much your guest needs done between its instructions, and you decide that for each project.

## 2.7 The words for all this

**15. Before:** This book is behavior-accurate; it is not cycle-accurate, and that is a deliberate choice, not a limitation you will trip over later.

**After:** This book is behavior-accurate by choice; it is not cycle-accurate.

**16. Before:** With the picture drawn and the words in hand, the next Part is where the P2 earns its reputation — the hardware that runs the interpreter's loop — and, a few chapters on, the decision of how much of that hardware your particular guest should use.

**After:** The next Part covers the hardware that runs the interpreter's loop. Part III then helps you decide how much of that hardware your particular guest should use.

## 3.1 The loop at the center of every interpreter

**17. Before:** For an interpreter, the dispatch loop is the tax you pay on everything.

**After:** An interpreter pays for its dispatch loop on everything it runs.

## 3.5 When to reach for XBYTE

**18. Before:** They are worth knowing now, in one sentence each, because they are architectural:

**After:** All three are architectural:

**19. Before:** The first two are absolute — no amount of wanting the engine will get you past them. The third is different in kind, and it is the one people argue about:

**After:** The first two are absolute. The third is a cost:

**20. Before:** Chapter 7 is where all three come from and §19.7 is the full list; if one of the first two holds, you want the software loop of §6.4 — which is not a consolation prize, but what most working P2 emulators actually ship.

**After:** Chapter 7 is where all three come from and §19.7 is the full list; if one of the first two holds, you want the software loop of §6.4, which is what most working P2 emulators actually ship.

## 3.6 What XBYTE costs you

**21. Before:** The engine is not free, and its price is paid in cog resources rather than clocks. Know the bill before you commit:

**After:** The engine's price is paid in cog resources rather than clocks:

**22. Before:** The last one is different in kind — not a resource the engine spends but a place to work that you choose rather than inherit — and it is the subject of §7.4.

**After:** The last one is the subject of §7.4: you have to choose where per-bytecode work goes.

## 3.7 If you're building…

**23. Before:** One entry deserves saying twice, in the chapter that just explained what the engine is.

**After:** (deleted)

**24. Before:** They will tell you which of the engine's two assets you can actually take — and for a good number of guests, the honest answer is *one of them*. That is not a caveat on the way to using XBYTE; for many guest CPUs it is the finding, and acting on it early saves rewriting an interpreter around an engine that was never going to fit.

**After:** They will tell you which of the engine's two assets you can actually take — and for a good number of guests, the answer is *one of them*. Finding that out early saves rewriting an interpreter around an engine that was never going to fit.

## Chapter 4: The Skip Family

**25. Before:** They are useful on their own, and understanding them is the whole secret to understanding the engine — because XBYTE's dispatch *is* an EXECF, and its compact handlers are built with SKIPF.

**After:** They are useful on their own, and they are the key to understanding the engine: XBYTE's dispatch *is* an EXECF, and its compact handlers are built with SKIPF.

## 4.2 SKIPF — leap the PC over instructions

**26. Before:** "Free" has two lines of small print, and each costs one 2-clock `NOP`:

**After:** "Free" has two exceptions, and each costs one 2-clock `NOP`:

## 4.4 One body, many bytecodes — the shared-handler idiom

**27. Before:** The map is not decoration.

**After:** (deleted)

## 4.5 Three things a pattern does when you are not looking

**28. Before:** ## 4.5 Three things a pattern does when you are not looking {#sec-4-5}

**After:** ## 4.5 Three rules for a skip pattern {#sec-4-5}

**29. Before:** The shared body above depends on one behaviour and must step around two traps. All three matter before you write your own.

**After:** The shared body above depends on the first of these. The other two cause errors if you forget them.

**30. Before:** This is not folklore; the hardware tracks it explicitly.

**After:** The hardware tracks this.

**31. Before:** It is also the fact that makes shared bodies *practical*.

**After:** This is what makes shared bodies *practical*.

**32. Before:** If it carries more bits than the body has instructions, the leftovers do not evaporate. They fall on **whatever runs next**.

**After:** If it carries more bits than the body has instructions, the leftovers fall on **whatever runs next**.

**33. Before:** But it becomes a real trap the moment you dispatch by hand (§6.4, and Chapter 13, where it bites hardest). The discipline that prevents it is one line long: **size each pattern to the body it belongs to.**

**After:** When you dispatch by hand (§6.4, Chapter 13), nothing cancels it. To prevent the problem, **size each pattern to the body it belongs to.**

**34. Before:** This is the trap §4.6 returns to, and it is why the patterns in this book's own shared bodies are written against bodies with no `##` in them.

**After:** §4.6 returns to this, and it is why the patterns in this book's own shared bodies are written against bodies with no `##` in them.

**35. Before:** **Two defences against the `##` miscount, and you want both.**

**After:** **Two defences against the `##` miscount. Use both.**

**36. Before:** There is a third consequence, and if you dispatch by hand (§6.4) it hands you a spare bit.

**After:** If you dispatch by hand (§6.4), each table entry has a spare bit.

**37. Before:** Which makes bit 10 spare storage: **one free boolean per bytecode.**

**After:** So bit 10 can store **one free boolean per bytecode.**

## 4.6 Designing skip patterns — a process

**38. Before:** The wider and more regular the family, the more one body earns its keep.

**After:** The wider and more regular the family, the more code one body saves.

## 6.1 The table is 256 EXECF operands in LUT

**39. Before:** That number is not a limit you can raise — it is what "one byte of bytecode" means.

**After:** You cannot raise that number, because one byte cannot index any more.

**40. Before:** It is a natural thought — two cogs, two LUTs, twice the table — and it does not work.

**After:** (deleted)

## 6.4 Dispatch, by hand

**41. Before:** **This loop is not a stepping stone.** It is easy to read the next chapter and treat the hand-written version as scaffolding — needed once to understand the engine, never written again. It is the opposite: this loop is one you will come back to, for two reasons.

**After:** **You will come back to this loop.**

## Part III: Choosing Your Rung

**42. Before:** What you do not yet know is how much of it your project actually needs. This Part is the decision.

**After:** This Part helps you decide how much of it your project needs.

**43. Before:** Read both before you commit to the engine — the rest of the book is easier to place once you know which rung you are standing on.

**After:** Read both before you commit to the engine.

## Chapter 7: The Three Decisions

**44. Before:** This chapter is the judgement that belongs between the two: which of the engine's assets your guest can actually take, and whether you want them. The intuitive test is not the one that decides it.

**After:** This chapter covers which of the engine's assets your guest can actually take, and whether you want them.

**45. Before:** The intuitive test is to ask:

**After:** One test is to ask:

**46. Before:** Byte-stream and opcode-first, and you are in the sweet spot; word opcodes or fixed-width words, and you are not. That test is tidy, but it does not predict what real emulators do.

**After:** A byte-stream, opcode-first guest fits; one with word opcodes or fixed-width words does not. That test does not predict what real emulators do.

**47. Before:** There are others whose instruction shape is a poor fit, and they use half of it very happily.

**After:** There are others whose instruction shape is a poor fit, and they use half of it.

**48. Before:** Instruction shape is not the axis. **Three decisions are**, and this chapter is about them.

**After:** **Three decisions** predict it better, and this chapter is about them.

## 7.1 Two assets, three decisions

**49. Before:** XBYTE gives you two separable things — this much of the classic story is exactly right:

**After:** XBYTE gives you two separable things:

**50. Before:** They are genuinely independent: you can take the second without the first. But to see *when* you can take each one, you have to notice that an interpreter is really three mechanisms, not two:

**After:** You can take the second without the first. *When* you can take each one depends on the three mechanisms that make up an interpreter:

**51. Before:** The opcode table, the decode, the handler jump: untouched. Swap the entire memory backend and the dispatch never notices.

**After:** The opcode table, the decode and the handler jump are the same in both.

**52. Before:** That independence is the result the rest of the chapter builds on.

**After:** (deleted)

## 7.2 The dispatch ladder

**53. Before:** Dispatch is not a yes-or-no question about XBYTE. It is a **ladder with three rungs**, and you may stop on any of them.

**After:** Dispatch is a **ladder with three rungs**, and you may stop on any of them.

**54. Before:** The rungs are not merely hypothetical.

**After:** (deleted)

**55. Before:** Look at what is the same and what changed.

**After:** (deleted)

**56. Before:** A key point: **you can take the dispatch asset without taking the engine.**

**After:** **You can take the dispatch asset without taking the engine.**

## 7.3 The coupling decision

**57. Before:** They stop at rung 2 because of the fetch, and the fetch is not a feature choice but a coupling decision — one you make on the first day.

**After:** They stop at rung 2 because of the fetch. Taking auto-fetch ties the guest's code to hub, so it is a decision to make on the first day.

**58. Before:** The FIFO reads **hub memory**. That is the whole of it, and everything follows:

**After:** The FIFO reads only **hub memory**, so:

**59. Before:** A bytecode language, a small stack machine, an 8-bit micro's ROM — these fit, and the engine carries them beautifully.

**After:** A bytecode language, a small stack machine, an 8-bit micro's ROM — these fit.

**60. Before:** It lives in external PSRAM or HyperRAM, and the FIFO cannot reach it. Not awkwardly — **at all**.

**After:** It lives in external PSRAM or HyperRAM, and the FIFO **cannot reach it at all**.

**61. Before:** Had they taken auto-fetch, that port would have forced a far larger rewrite — auto-fetch welds the guest's code to hub, and undoing that means replacing the fetch throughout (§8.9 notes the one narrow exception).

**After:** Had they taken auto-fetch, that port would have forced a far larger rewrite — auto-fetch ties the guest's code to hub, and undoing that means replacing the fetch throughout (§8.9 notes the one narrow exception).

**62. Before:** And there is a second, quieter cost.

**After:** There is a second cost.

**63. Before:** Chapter 3's resource budget (§3.6) is not a formality — it is the second half of this decision.

**After:** Chapter 3's resource budget (§3.6) is the second half of this decision.

**64. Before:** Swapping pieces of code in and out from microSD as the guest runs — an overlay or demand-paging scheme — is the wrong shape for this machine: a card read is orders of magnitude slower than a PSRAM access, and a guest branches wherever it likes, so there are no quiet boundaries to confine the swapping to. Load the image into PSRAM once, and let the card go back to sleep.

**After:** Swapping pieces of code in and out from microSD as the guest runs — an overlay or demand-paging scheme — does not suit this machine: a card read is orders of magnitude slower than a PSRAM access, and a guest branches wherever it likes, so there are no quiet boundaries to confine the swapping to. Load the image into PSRAM once, and run it from there.

**65. Before:** **And external memory is a shared road.**

**After:** **External memory is shared.**

**66. Before:** So you budget the bus: size the display mode so its stream leaves headroom for the emulation, or keep a small guest in hub and give the external memory wholly to the picture, or lean on a driver that arbitrates between cogs — the shared community PSRAM driver the console emulators use does exactly this, giving each cog its own mailbox and serving them by strict priority or round-robin — so a video cog and an emulation cog can share the road without the picture breaking.

**After:** So you budget the bus: size the display mode so its stream leaves headroom for the emulation, or keep a small guest in hub and give the external memory wholly to the picture, or lean on a driver that arbitrates between cogs — the shared community PSRAM driver the console emulators use does exactly this, giving each cog its own mailbox and serving them by strict priority or round-robin — so a video cog and an emulation cog can share the bus without the picture breaking.

## 7.4 There is no loop body

**67. Before:** The third decision is the subtlest, and it is why some emulators decline XBYTE for reasons that have nothing to do with memory.

**After:** The third decision is why some emulators decline XBYTE for reasons that have nothing to do with memory.

**68. Before:** Consider what that means.

**After:** (deleted)

**69. Before:** Real emulators put a great deal there. The dispatch loop of a real Z80 core is a busy place; between one guest instruction and the next it may:

**After:** Between one guest instruction and the next, the dispatch loop of a real Z80 core may:

**70. Before:** That is a great deal of cross-cutting work, in one place, once per instruction.

**After:** All of that is in one place, once per instruction.

**71. Before:** **That is a relocation, not a wall**, and it is worth saying plainly because the paragraph above reads like one. The work does not become impossible; it loses its free, uniform home and becomes something you place deliberately. Where to place it is a design question with more than one worked answer, and rung-3 emulators have shipped using them.

**After:** **The work is still possible, but you have to place it yourself.** There is more than one worked answer, and rung-3 emulators have shipped using them.

**72. Before:** **And the skip pattern is a lever most designs never pull.**

**After:** **The skip pattern can also switch this work on and off.**

**73. Before:** **Where the call-out sits is free, and it is a timing decision, not a layout one.**

**After:** **Where the call-out sits decides when its work happens.**

**74. Before:** **The prologue only needs to be one instruction**, which is what keeps this from being cramped.

**After:** **The prologue only needs to be one instruction**.

**75. Before:** One pattern bit buys unbounded work: beyond the clocks it spends, nothing limits what the call-out does. Three or four separate jobs before the next guest instruction is a design decision, not a budget the engine imposes on you.

**After:** Beyond the clocks it spends, nothing limits what the call-out does, so it can carry three or four separate jobs.

**76. Before:** **This is a shape to consider, not a recipe**: whether it holds together at your handler sizes and your table size is yours to prove on your own guest.

**After:** **Whether this works at your handler sizes and your table size is yours to prove** on your own guest.

**77. Before:** **And one place to stand was never taken away.** XBYTE leaves the cog's own interrupts working — one that arrives during a dispatch waits for it to finish, and the bytecode stream carries on afterwards (§9.4).

**After:** **The cog's own interrupts still work** — one that arrives during a dispatch waits for it to finish, and the bytecode stream carries on afterwards (§9.4).

**78. Before:** It is a different kind of place: asynchronous, landing wherever it lands, which is why §9.4 also tells you where to fence. For anything driven by elapsed time rather than by instruction count, it is the natural home, and the engine never competed for it.

**After:** An interrupt can arrive at any point in a handler, which is why §9.4 also tells you where to fence. For anything driven by elapsed time rather than by instruction count, use an interrupt.

**79. Before:** This is the trade, stated plainly:

**After:** (deleted)

**80. Before:** A software loop costs you about five extra clocks per instruction (§9.2) and gives you **a place to stand**.

**After:** A software loop costs you about five extra clocks per instruction (§9.2) and gives you **a place for that work**.

**81. Before:** Work that must genuinely happen on *every* instruction — cycle-accurate timing above all — is the kind that cannot be confined to a family, and it is where the missing loop body bites hardest.

**After:** Work that must genuinely happen on *every* instruction — cycle-accurate timing above all — is the kind that cannot be confined to a family, and it is where the missing loop body costs the most.

**82. Before:** The consequence is sharpest in debugging, and it is worth knowing now rather than discovering later.

**After:** The missing loop body also affects debugging.

**83. Before:** There was nowhere else to put it.

**After:** (deleted)

**84. Before:** Same problem; one of them pays nothing.

**After:** (deleted)

## 7.5 Choosing, in order

**85. Before:** Three roads to rung 2, and only one combination — **code in hub, little cross-cutting work, LUT free** — arrives at rung 3.

**After:** Any of the three can stop you at rung 2. Only one combination — **code in hub, little cross-cutting work, LUT free** — arrives at rung 3.

**86. Before:** That is a precise result, and it maps exactly onto what XBYTE was built for:

**After:** That combination describes what XBYTE was built for:

**87. Before:** It is no coincidence that the P2's own Spin2 interpreter is the engine's showcase — it is the shape XBYTE was designed around, and the shape it serves best.

**After:** The P2's own Spin2 interpreter is one.

## 7.6 Why the 6502

**88. Before:** Be clear about what the capstone is *not*.

**After:** (deleted)

## Chapter 8: What Will Hurt — A Guest-CPU Survey

**89. Before:** This chapter answers them for the processors people actually emulate, so you can see at a glance what you are signing up for.

**After:** This chapter answers them for the processors people actually emulate, so you can see what each one will cost.

**90. Before:** Two tables, because a reader arrives with two different questions. The first is *"can I use the engine at all?"* The second is *"what is going to hurt me regardless?"* They are not the same question, so they get separate tables.

**After:** It uses two tables, one for each of two questions: *"can I use the engine at all?"* and *"what is going to hurt me regardless?"*

## 8.1 How to read this survey

**91. Before:** A guest processor is not hard or easy in the abstract. It is hard or easy **relative to the three decisions**, and the survey is organised that way. One honesty marker, which matters:

**After:** A guest processor is hard or easy **relative to the three decisions**, and the survey is organised that way. Some rows carry a mark:

**92. Before:** That model has been checked against every marked row in this table — but a row **without** the mark is **reasoning, not observation**, and you should hold it a little more loosely than a marked one. So should we.

**After:** That model has been checked against every marked row in this table — but a row **without** the mark is **reasoning, not observation**, and you should trust it a little less than a marked one.

## 8.2 Can you take the engine?

**93. Before:** **The 65816 row is the one to dwell on.**

**After:** **The 65816 shows why the address space comes first.**

**94. Before:** The instruction shape did not decide it; the address space did — the lesson of Chapter 7 in a single row.

**After:** The address space decided it, not the instruction shape.

## 8.3 What will hurt anyway?

**95. Before:** The rest of this chapter takes each column in turn, because *what the column costs you on the P2* is the part a survey table cannot say.

**After:** The rest of this chapter takes each column in turn and says what it costs you on the P2.

## 8.4 Prefixes are two different things

**96. Before:** A distinction that is easy to get wrong: two kinds of prefix that look identical in a hex dump and want opposite treatment.

**After:** Two kinds of prefix look identical in a hex dump and need opposite treatment.

**97. Before:** Confuse the two and you either build a table you never needed or decode the wrong instruction — and the **Z80 carries both**, which makes it the sharpest example.

**After:** Confuse the two and you either build a table you never needed or decode the wrong instruction — and the **Z80 carries both**.

## 8.5 Flags — the cost nobody budgets for

**98. Before:** ## 8.5 Flags — the cost nobody budgets for {#sec-8-5}

**After:** ## 8.5 Flags — an easily missed cost {#sec-8-5}

**99. Before:** The difference is easier to believe in code than in prose.

**After:** (deleted)

**100. Before:** That is the shape of the cost: not one hard instruction, but eight extra ones, for `H` and `N` alone, on every arithmetic opcode in the set.

**After:** The cost is eight extra instructions, for `H` and `N` alone, on every arithmetic opcode in the set.

**101. Before:** That is a way to let one handler body branch four ways on which opcode selected it; it is not a guest flag register.

**After:** That is a way to let one handler body branch four ways on which opcode selected it.

## 8.6 Decimal mode

**102. Before:** The honest advice: **decimal mode is small, fiddly, well-specified, and testable.** Write it early, test it against a known-good table, and never think about it again.

**After:** **Decimal mode is small, fiddly, well-specified, and testable.** Write it early and test it against a known-good table.

## 8.7 Guest interrupts

**103. Before:** Two things are worth knowing here, at survey level:

**After:** At survey level:

**104. Before:** That is a design decision, not a detail, and it is the clearest practical consequence of taking rung 3.

**After:** You choose those points when you design the handlers.

## 8.8 Cycle accuracy

**105. Before:** And now the catch: **that per-instruction pacing has no cheap home under XBYTE**

**After:** **That per-instruction pacing has no cheap home under XBYTE**

## 8.9 Edge cases

**106. Before:** The survey tables stop where the honest advice becomes *"it depends on your guest."* Three things routinely bite, and none of them are P2-specific:

**After:** Three more costs depend on your particular guest, and none of them are P2-specific:

**107. Before:** Another quiet consequence of rung 3, and one more reason a self-modifying guest wants rung 2 — though not an absolute one.

**After:** That is one more reason a self-modifying guest wants rung 2, though not an absolute one.

**108. Before:** (A guest that rewrites code only occasionally can be smarter: flush *only* when a store lands in the code region, not blindly per instruction.) The technique is real; it is almost never the right trade, and the usual answer stays rung 2.

**After:** (A guest that rewrites code only occasionally can be smarter: flush *only* when a store lands in the code region, not blindly per instruction.) The technique works, but the usual answer stays rung 2.

## 8.10 Reading the survey for your own guest

**109. Before:** Nothing in these tables is magic, and the method transfers to a guest that is not listed.

**After:** The method also works for a guest that is not listed.

## Part IV: The XBYTE Engine

**110. Before:** This Part is the engine itself — the cycle that runs those pieces in hardware, the single instruction that arms it, the table-size and compression options that shape it, the rules the handlers must follow, and how to see inside a loop that has no body.

**After:** This Part covers the engine itself: the cycle that runs those pieces in hardware, the single instruction that arms it, the table-size and compression options that shape it, the rules the handlers must follow, and how to see inside a loop that has no body.

## Chapter 9: The Dispatch Cycle

**111. Before:** Chapter 7 put the engine on the table and Chapter 8 priced it for the common guests. This chapter is what that choice buys.

**After:** (deleted)

**112. Before:** This chapter walks it clock by clock — not because you write any of it, but because knowing exactly what the engine touches, and when, is what lets you reason about `PA`, `PB`, the flags, and timing inside a handler.

**After:** This chapter walks it clock by clock. Knowing exactly what the engine touches, and when, lets you reason about `PA`, `PB`, the flags, and timing inside a handler.

## 9.2 The overhead, exactly

**113. Before:** The figures from the silicon documentation, stated precisely so they are not confused:

**After:** The figures from the silicon documentation are:

**114. Before:** This is the tax XBYTE charges; the handler's own work is on top of it.

**After:** The handler's own work is on top of it.

## 9.4 Interruption — and the fence you will need

**115. Before:** ## 9.4 Interruption — and the fence you will need {#sec-9-4}

**After:** ## 9.4 Interrupts, and protecting a handler from them {#sec-9-4}

**116. Before:** The interrupt routine has two rules to keep, because it shares the cog with the engine:

**After:** The interrupt routine shares the cog with the engine, so:

**117. Before:** All this has a flip side worth stating plainly: **an interrupt can land in the middle of your handler.** The stream will be right afterwards — but the engine makes no promise whatever about the *work your handler was halfway through* when the interrupt fired. If that work had to be atomic, it has just been cut in half.

**After:** **An interrupt can also land in the middle of your handler.** The bytecode stream is safe, but work your handler had half done is not protected.

**118. Before:** The cases are easy to recognise once you know to look:

**After:** The cases are:

**119. Before:** This is not a theoretical hazard, and it is not a rare one.

**After:** (deleted)

**120. Before:** The rule of thumb is simple: **XBYTE leaves interrupts working, and it is your job to say where they may not go.**

**After:** **XBYTE leaves interrupts working, and you decide where they may not go.**

## Chapter 10: Arming XBYTE

**121. Before:** Starting the engine is a single instruction — but it is an unusual one, because it does two things at once and relies on a value already sitting on the hardware stack.

**After:** Starting the engine is a single instruction. It does two things at once and relies on a value already sitting on the hardware stack.

## 10.1 One instruction, with $1FF on the stack

**122. Before:** The *Parallax Propeller 2 Documentation v35* puts it plainly:

**After:** From the *Parallax Propeller 2 Documentation v35*:

## 10.2 The mode operand

**123. Before:** **Bit 1 is worth stating plainly, because it is the one that silently changes what a bytecode means.**

**After:** **Bit 1 changes what a bytecode means, and nothing reports a wrong setting.**

## 10.3 Persistent vs one-shot — SETQ and SETQ2

**124. Before:** You have already used it both ways in this book, and it is worth stopping to notice:

**After:** You have already used it both ways in this book:

## 11.5 A real mode operand, decoded

**125. Before:** Everything in this chapter is easier to trust once you have taken a real one apart. So here is the mode operand the **P2's own Spin2 interpreter** arms with — the reference XBYTE program, written by the silicon's designer:

**After:** Here is the mode operand the **P2's own Spin2 interpreter** arms with — the reference XBYTE program, written by the silicon's designer:

**126. Before:** The three choices are independent — that is the point of packing them into one value.

**After:** The three choices are independent.

## 12.3 Inline operands — the FIFO and PB

**127. Before:** Sooner or later a handler must do something the FIFO cannot survive — call out to hub code for a device, or run a routine that itself uses `RDFAST`. Either one leaves the FIFO pointing somewhere else entirely, and when your handler returns, the engine will happily fetch the next "bytecode" from wherever the FIFO now happens to be.

**After:** A handler may have to call out to hub code for a device, or run a routine that itself uses `RDFAST`. Either one leaves the FIFO pointing somewhere else, and when your handler returns, the engine will fetch the next "bytecode" from wherever the FIFO now happens to be.

**128. Before:** The fix is two instructions, and it is the standard idiom:

**After:** The standard fix is two instructions:

## Chapter 13: Debugging XBYTE

**129. Before:** You have now written handlers, built a table, and armed the engine. Sooner or later it will not do what you meant, and you will want to look inside it — which is where XBYTE presents its one genuinely awkward property.

**After:** When a handler or the stream goes wrong, you will want to look inside the engine, and XBYTE makes that awkward.

**130. Before:** Fortunately, the silicon anticipated this.

**After:** The silicon gives you a way to read the engine's state.

## 13.1 What the hardware will tell you

**131. Before:** Note what is **not** among them — how many instructions remain in the current bytecode routine.

**After:** They do **not** tell you how many instructions remain in the current bytecode routine.

**132. Before:** This is not a debugging curiosity; it is a load-bearing fact about the engine, and it is the reason a handler can `CALL` a shared helper at all.

**After:** This is the reason a handler can `CALL` a shared helper at all.

## 13.2 The debugger shows you the engine's state

**133. Before:** Better still: in the disassembly view, **an instruction that the current skip pattern will cancel is drawn struck through.**

**After:** In the disassembly view, **an instruction that the current skip pattern will cancel is drawn struck through.**

**134. Before:** And XBYTE survives being debugged, for a reason worth knowing: the debug interrupt enters and exits through its dedicated debug-interrupt vectors (`IJMP0`/`IRET0`, via `RETI0`) rather than the 8-level call stack.

**After:** XBYTE survives being debugged because the debug interrupt enters and exits through its dedicated debug-interrupt vectors (`IJMP0`/`IRET0`, via `RETI0`) rather than the 8-level call stack.

**135. Before:** You can stop the world, look around, and let it run on.

**After:** You can stop, look around, and let it run on.

## 13.3 The technique the engine cannot give you

**136. Before:** ## 13.3 The technique the engine cannot give you {#sec-13-3}

**After:** ## 13.3 Tracing bytecodes with the software loop {#sec-13-3}

**137. Before:** The answer is a direct one: **take the engine out and put the loop back.**

**After:** For that, **take the engine out and put the loop back.**

**138. Before:** That was not merely a teaching device. It is the **debug mode** — a software loop that does exactly what the engine does, with one crucial difference:

**After:** That loop is also the **debug mode**. It does what the engine does, with one difference:

**139. Before:** ' Debug mode: the software equivalent of the engine, with a place to stand.

**After:** ' Debug mode: the software equivalent of the engine, with a loop body.

**140. Before:** Each step of the hardware cycle (Chapter 9) now has a line you can see — that is the point.

**After:** Each step of the hardware cycle (Chapter 9) now has a line you can see.

**141. Before:** **The landing pad is not decoration — it prevents a specific trap.**

**After:** **The landing pad absorbs leftover skip bits.**

**142. Before:** If a handler's pattern is *longer than the handler* — more bits than there are instructions to cancel — the leftover bits do not evaporate. They fall on **whatever executes next**.

**After:** If a handler's pattern is *longer than the handler* — more bits than there are instructions to cancel — the leftover bits fall on **whatever executes next**.

**143. Before:** The root cause is worth fixing at the source:

**After:** Fix the cause as well:

**144. Before:** Size each pattern to its body and the problem never arises — and the pad insures you anyway.

**After:** Size each pattern to its body and the problem never arises. Keep the pad as well, in case one slips through.

## 13.4 Leaving the switch in

**145. Before:** ## 13.4 Leaving the switch in {#sec-13-4}

**After:** ## 13.4 Keeping both loops in your program {#sec-13-4}

**146. Before:** _ret_   setq    #mode               ' ...and away it goes

**After:** _ret_   setq    #mode               ' ...the engine starts

**147. Before:** The cost of keeping the software loop in your source is a few longs of cog space. The cost of *not* keeping it is rediscovering, at the worst possible moment, that your hardware dispatch loop has no window in it.

**After:** Keeping the software loop costs a few longs of cog space, and it is there when you need a trace.

**148. Before:** Two failure modes, two tools.

**After:** (deleted)

## Part V: Building Interpreters and Emulators

**149. Before:** This Part proves it by building, and it builds in rungs. Chapter 14 is the floor: a complete, working bytecode VM, the smallest thing that exercises the whole engine. Chapter 15 grows that same machine until its dispatch table has to work for a living — a family of operations on one shared body, variables, and a branch.

**After:** This Part builds with it, one step at a time. Chapter 14 is a complete, working bytecode VM, the smallest thing that exercises the whole engine. Chapter 15 grows that same machine with a family of operations on one shared body, variables, and a branch.

**150. Before:** The charter constrains *faithfulness*, not size: three programs here are complete and compile — the Chapter 14 VM, the Chapter 15 machine it grows into, and the Chapter 19 display list — and they can be, because each is a machine of our own design that owes fidelity to nothing. What the charter rules out is a partial implementation of something real, offered as though it were whole. The 6502 of Chapter 16 is exactly that case, and says so in its opener; the shorter handlers elsewhere are representative fragments.

**After:** Three programs here are complete and compile: the Chapter 14 VM, the Chapter 15 machine it grows into, and the Chapter 19 display list. They can be complete because each is a machine of our own design. The 6502 of Chapter 16 is a partial implementation of a real processor, and its opener says so; the shorter handlers elsewhere are representative fragments.

## Chapter 15: Growing the VM

**151. Before:** Chapter 14 was the floor: four bytecodes, one pass through every part of the engine, and a dispatch table small enough to read at a glance. Nothing in it is wrong, and nothing in it is enough. A machine you would actually run has variables, not just a stack; it loops, so it needs a branch; and it has families of similar operations, which is the moment a dispatch table stops being a list of addresses and starts being the thing that does the work.

**After:** Chapter 14 used four bytecodes and a dispatch table small enough to read at a glance. A machine you would actually run also has variables, a branch so that it can loop, and families of similar operations, where the dispatch table's skip patterns do much of the work.

**152. Before:** Here they run.

**After:** Here they are in one complete program.

## 15.1 The instruction set

**153. Before:** Two things about that table matter more than its contents.

**After:** (deleted)

## 15.3 Variables: a second kind of inline operand

**154. Before:** Two operand forms in one machine, and the choice is the ordinary one: `RFVAR` when the value's range is open, a fixed-width read when it is bounded.

**After:** Use `RFVAR` when the value's range is open, a fixed-width read when it is bounded.

## 15.4 Branching: the stream is the program counter

**155. Before:** The first line is the one to look at.

**After:** (deleted)

**156. Before:** Putting `rfvars` above the test makes the mistake unavailable, which is a better guarantee than remembering not to make it.

**After:** Putting `rfvars` above the test prevents that mistake.

## 15.6 Running twice, and why the stack cares

**157. Before:** ## 15.6 Running twice, and why the stack cares {#sec-15-6}

**After:** ## 15.6 Running twice: pop the $1FF first {#sec-15-6}

**158. Before:** The program above runs two jobs. That is not padding: it is what makes §12.4's rule visible.

**After:** The program above runs two jobs, to show §12.4's rule at work.

**159. Before:** That is the whole difference between the two chapters, in one instruction. Chapter 16 takes the same machinery to a processor somebody else designed, where the instruction set is a given and the technique has to stretch to fit it.

**After:** Chapter 16 takes the same machinery to a processor somebody else designed, where the instruction set is already fixed.

## Chapter 16: A Tiny CPU Emulator (6502)

**160. Before:** It is **not** a complete or cycle-accurate 6502, by charter; it is the technique, shown end to end on a representative handful of instructions.

**After:** It is **not** a complete or cycle-accurate 6502; it shows the technique end to end on a representative handful of instructions.

## 16.3 Representative handlers

**161. Before:** Both handlers end the same way, and that is the point of the helper — but a shared routine needs a stated calling convention, because the two callers compute their results in *different* registers.

**After:** Both handlers end the same way, so they share a helper. A shared routine needs a stated calling convention, because the two callers compute their results in *different* registers.

**162. Before:** The fold is everywhere in this chapter — `set_nz` above ends `_ret_ muxc`, the `JMP abs` handler below ends `_ret_ rdfast` — and this is where it stops.

**After:** The fold is everywhere in this chapter — `set_nz` above ends `_ret_ muxc`, the `JMP abs` handler below ends `_ret_ rdfast` — but it does not work with `CALL`.

**163. Before:** The program finished, having silently done work it was never asked to do.

**After:** (deleted)

**164. Before:** This is where "the PC is the FIFO position" pays off.

**After:** The re-point is the whole branch, because the PC is the FIFO position.

## 16.4 What this slice shows, and what it omits

**165. Before:** The point is the shape of the solution, not a finished emulator. One omission would shape a real build, so it gets its own note.

**After:** One of those omissions would change the design of a real build:

**166. Before:** Working emulators do something better — the 68000 core in Appendix C among them: **dispatch twice.**

**After:** Working emulators, the 68000 core in Appendix C among them, **dispatch twice.**

**167. Before:** It is the industrial-strength version of the shared-body idiom in §4.4, and it is what keeps a full instruction set manageable.

**After:** It extends the shared-body idiom of §4.4, and it keeps a full instruction set manageable.

## Chapter 17: Servicing Guest Interrupts

**168. Before:** Your guest has an interrupt line. Almost all of them do — and Chapter 16's 6502 is no exception, with its `IRQ` and `NMI` vectors sitting at the top of memory waiting to be honoured.

**After:** Almost every guest has an interrupt line. Chapter 16's 6502 has two, `IRQ` and `NMI`, with their vectors at the top of memory.

**169. Before:** In a software interpreter this is a solved problem so ordinary that nobody writes it down: you check the interrupt line once per pass, at the top of the dispatch loop, and if one is pending you push the guest's program counter and vector to its handler. One check, one place.

**After:** In a software interpreter you check the interrupt line once per pass, at the top of the dispatch loop, and if one is pending you push the guest's program counter and vector to its handler.

## 17.1 The guest's interrupt state is just cog registers

**170. Before:** Start with the easy half.

**After:** (deleted)

**171. Before:** There is no P2 mechanism involved and no cleverness required.

**After:** No P2 mechanism is involved.

## 17.2 Getting the signal in

**172. Before:** ## 17.2 Getting the signal in {#sec-17-2}

**After:** ## 17.2 Signalling an interrupt from another cog {#sec-17-2}

**173. Before:** The P2 has exactly that, in the **attention** mechanism.

**After:** The P2 provides that with its **attention** mechanism.

**174. Before:** That is a two-clock, non-blocking poll — exactly what this needs.

**After:** (deleted)

## 17.3 Where to poll — the real question

**175. Before:** ## 17.3 Where to poll — the real question {#sec-17-3}

**After:** ## 17.3 Where to poll {#sec-17-3}

**176. Before:** Now the hard half, and it is a **design decision**, not a technique.

**After:** Under a software loop, you poll once, at the top, and every guest instruction is an interrupt boundary.

**177. Before:** Under a software loop, you poll once, at the top, and every guest instruction is an interrupt boundary. Simple, uniform, correct.

**After:** Under XBYTE there is no loop to put it in. The poll has to live **inside handlers** — and you must choose *which* handlers, because putting it in all of them costs two clocks on every guest instruction, out of the five the engine saves you (§9.2).

**178. Before:** Under XBYTE there is no top. The poll has to live **inside handlers** — and you must choose *which* handlers, because putting it in all of them costs two clocks on every guest instruction, out of the five the engine saves you (§9.2). The choice has a real consequence:

**After:** The choice sets how long a guest interrupt waits, and what the check costs:

**179. Before:** A shipped 8080 emulator takes the third road: it polls in the shared body that ends its **control-flow** instructions, on the reasoning that a guest's program counter is unambiguous at a branch and that real 8080 code branches constantly. That is a defensible engineering trade, not a universal answer — a guest running a long unrolled loop would see its interrupts arrive late.

**After:** A shipped 8080 emulator takes the third choice: it polls in the shared body that ends its **control-flow** instructions, on the reasoning that a guest's program counter is unambiguous at a branch and that real 8080 code branches constantly. That suits 8080 code, but a guest running a long unrolled loop would see its interrupts arrive late.

**180. Before:** This is the sharpest practical consequence of taking rung 3 (§7.4).

**After:** This follows from taking rung 3 (§7.4).

**181. Before:** Treat it as a **faithfulness dial**, set by what your guest actually needs, exactly like decimal mode (§8.6) or cycle accuracy (§8.8) — but know the dial is here, because the "consistent state" rule above will otherwise let an interrupt through a full instruction too early.

**After:** Decide by what your guest actually needs, as with decimal mode (§8.6) or cycle accuracy (§8.8). If your guest does need it, remember that the "consistent state" rule above, on its own, lets an interrupt through a full instruction too early.

## 17.4 Injecting the interrupt

**182. Before:** The mechanism rests on one observation about the dispatch table.

**After:** A dispatch-table entry is **just a long** — a handler address in the low ten bits, a skip pattern above (§6.1). The engine reads one from LUT and hands it to `EXECF`. An `EXECF` operand does not have to come from the table. **You can build one yourself and execute it.**

**183. Before:** A dispatch-table entry is **just a long** — a handler address in the low ten bits, a skip pattern above (§6.1). The engine reads one from LUT and hands it to `EXECF`. But nothing says an `EXECF` operand has to *come* from the table. **You can build one yourself and execute it.** So servicing a guest interrupt is not a special mechanism at all. It is a **bytecode that never came from the stream**:

**After:** So servicing a guest interrupt is dispatching a **bytecode that never came from the stream**:

**184. Before:** The engine does not know, and does not care, that this bytecode was not in the stream. It jumps and skips exactly as it would for a real one.

**After:** `EXECF` jumps and skips exactly as it would for a real one.

**185. Before:** This generalises. **`EXECF` is the dispatch primitive; the table is merely the usual place to keep its operands.** A whole class of problems opens up once you see it that way — synthesising a dispatch, chaining one handler into another, or building an entry from parts at run time. The interrupt is simply the first place you need it.

**After:** **`EXECF` is the dispatch primitive; the table is the usual place to keep its operands.** The same method lets you synthesise a dispatch, chain one handler into another, or build an entry from parts at run time.

## 17.5 Halt, and waiting for an interrupt

**186. Before:** It looks like it needs special support, but it does not — the FIFO handles it.

**After:** The FIFO handles it without special support.

## 17.6 What this costs you

**187. Before:** Nothing here is expensive in clocks.

**After:** The clock cost is small.

**188. Before:** What it costs is **a decision you would not have had to make** on a software loop:

**After:** What it does cost is **a decision you would not have had to make** on a software loop:

**189. Before:** The engine bought you five clocks per bytecode and handed you that question in exchange. For a language interpreter — which has no interrupts to service — it costs nothing. For a CPU emulator it is a real, if modest, tax, and one more entry on the ledger of Chapter 7.

**After:** A language interpreter has no interrupts to service, so for it the question does not arise. For a CPU emulator it is one more cost to weigh in Chapter 7's decisions.

## Chapter 18: Prefixes and Alternate Tables

**190. Before:** XBYTE has an instruction that looks made for exactly this: the one-shot **SETQ2** (§10.3), which borrows an alternate dispatch table for precisely one bytecode and then reverts on its own. `SETQ2` is *an* answer to prefixes — but only to half of them. Knowing which half is what separates a clean prefix implementation from a tangle.

**After:** XBYTE's one-shot **SETQ2** (§10.3) borrows an alternate dispatch table for one bytecode and then reverts on its own. It is the answer for one of the two kinds of prefix, but not the other.

## 18.1 Prefixes are two different things

**191. Before:** Pointing it at an alternate table would mean duplicating every handler once per segment register, which is absurd. The right answer is a register (§18.3).

**After:** Pointing it at an alternate table would mean duplicating every handler once per segment register. Use a register instead (§18.3).

**192. Before:** **The Z80 carries both kinds, which makes it the best teacher and a genuine trap.**

**After:** **The Z80 carries both kinds.**

## 18.2 Map prefixes — the 6809's pages

**193. Before:** What matters here is what is **absent**.

**After:** (deleted)

## 18.3 Modifier prefixes — state, not dispatch

**194. Before:** Now the other half, which `SETQ2` cannot help with.

**After:** (deleted)

**195. Before:** That is the whole mechanism. The Z80's `DD`/`FD` are the same idea wearing a different hat: they do not select a table, they change which register `HL` means for one instruction.

**After:** The Z80's `DD`/`FD` work the same way: they change which register `HL` means for one instruction, and do not select a table.

**196. Before:** Be honest about what this costs under XBYTE.

**After:** Under XBYTE, setting state and returning works well: the engine dispatches the next bytecode, and the modified handler consults the register.

**197. Before:** Setting state and returning is fine — the engine dispatches the next bytecode, and the modified handler consults the register. No problem.

**After:** The awkward case is a modifier that must **re-execute** the following instruction rather than change how it behaves. x86's `REP` is the best-known example: it runs the *next* instruction over and over until a counter expires. XBYTE fetches a **new** bytecode on every `_RET_`, so a `REP` handler cannot express *"run that one again"* as a plain return. It must fetch and dispatch the repeated instruction **itself**, in a loop — which is to say it hand-rolls exactly the loop the engine was supposed to save it (§6.4).

**198. Before:** The awkward case is a modifier that must **re-execute** the following instruction rather than merely colour it. x86's `REP` is the notorious example: it runs the *next* instruction over and over until a counter expires. XBYTE fetches a **new** bytecode on every `_RET_`, so a `REP` handler cannot express *"run that one again"* as a plain return. It must fetch and dispatch the repeated instruction **itself**, in a loop — which is to say it hand-rolls exactly the loop the engine was supposed to save it (§6.4). The engine still dispatches everything else; it simply has nothing to offer this one pattern, which is worth knowing before you design around it.

**After:** The engine still dispatches everything else.

## 18.4 `SETQ2` is bigger than prefixes

**199. Before:** ## 18.4 `SETQ2` is bigger than prefixes {#sec-18-4} One-shot `SETQ2` is more than "the prefix trick," and the Spin2 interpreter shows why.

**After:** ## 18.4 Other uses for `SETQ2` {#sec-18-4}

**200. Before:** Prefixes are merely the most obvious instance of a much larger idea:

**After:** Prefixes are one instance of a more general idea:

**201. Before:** Seen that way, a whole class of designs opens up: a two-stage bytecode grammar, a parser whose states *are* tables, a decoder that switches interpretation mid-stream.

**After:** That allows other designs: a two-stage bytecode grammar, a parser whose states *are* tables, a decoder that switches interpretation mid-stream.

## Chapter 19: XBYTE Beyond Interpreters

**202. Before:** Everything so far has taught XBYTE as the engine under a language or a CPU, because that is what it was built for and where it shines. But strip the word "bytecode" away and the machine is more general:

**After:** Everything so far has taught XBYTE as the engine under a language or a CPU, because that is what it was built for. The machine is more general:

**203. Before:** This chapter widens the lens: the engine that runs a VM will also parse a protocol, decode a format, drive a display, or sequence a show.

**After:** The engine that runs a VM will also parse a protocol, decode a format, drive a display, or sequence a show.

## 19.1 Two assets, three widening features

**204. Before:** The rest of the chapter applies these to problems that are not interpreters — with the same honest fit-grading Chapter 7 used for CPUs, because the engine helps some of them far more than others.

**After:** The rest of the chapter applies these to problems that are not interpreters — and grades how well each one fits, because the engine helps some of them far more than others.

## 19.2 The application map

**205. Before:** A survey of where XBYTE earns its keep beyond languages and CPUs.

**After:** This table surveys uses for XBYTE beyond languages and CPUs.

**206. Before:** Each is **tiny and illustrative** — a handful of handlers to show the shape, not a finished driver — the same charter as the rest of Part V.

**After:** Each is **tiny and illustrative** — a handful of handlers to show the shape, not a finished driver.

## 19.3 A terminal reader — the table as state

**207. Before:** Again, what matters is what is *absent*.

**After:** (deleted)

**208. Before:** A multi-byte sequence (`ESC [ 3 1 m`) chains the same trick — each state's handler arms the table for the next byte — so the parser *is* its table set, not a tangle of conditionals.

**After:** A multi-byte sequence (`ESC [ 3 1 m`) chains the same trick — each state's handler arms the table for the next byte — so the parser *is* its table set.

**209. Before:** The reverting one-shot is the whole reason this stays clean.

**After:** (deleted)

## 19.4 A MIDI dispatcher — the byte as data

**210. Before:** This is "the byte is both the selector and an operand" in its cleanest form.

**After:** Here the byte is both the selector and an operand.

**211. Before:** That is not free — but it is small, and the FIFO's self-advancing read keeps the note/velocity pairs aligned.

**After:** That cost is small, and the FIFO's self-advancing read keeps the note/velocity pairs aligned.

## 19.5 A display list — the stream as a movable cursor

**212. Before:** Here is the whole thing — the complete **non-interpreter** build, and the counterpart to the VM of Chapter 14. It compiles, and it exercises every asset the engine has:

**After:** Here is a complete **non-interpreter** build, the counterpart to the VM of Chapter 14. It compiles, and it uses both of the engine's assets:

**213. Before:** Note what each handler leans on:

**After:** What each handler uses:

**214. Before:** - **`h_repeat`** is the interesting one. It re-points the FIFO at the top of the list, and that single `RDFAST` *is* the loop.

**After:** - **`h_repeat`** re-points the FIFO at the top of the list, and that single `RDFAST` *is* the loop.

**215. Before:** This is the mental shift the chapter turns on: XBYTE runs bytecode, and a display list is just bytecode whose "instructions" draw.

**After:** A display list is bytecode whose "instructions" draw.

**216. Before:** One mechanism, three very different uses.

**After:** (deleted)

## 19.6 SETQ2 is a general mode switch

**217. Before:** Chapter 18 introduced one-shot `SETQ2` through the 6809's prefix pages, where it can read as a CPU-emulation trick. It is neither a trick nor about CPUs.

**After:** Chapter 18 introduced one-shot `SETQ2` through the 6809's prefix pages, but it is not limited to CPUs.

## 19.7 When XBYTE is the wrong tool

**218. Before:** The engine is not free. Some problems are stream-shaped and still do not want it, and this section is the honest list.

**After:** Some problems are stream-shaped and still do not suit the engine.

**219. Before:** **Two of them are disqualifying** — they are not a matter of degree. If either holds, the engine is simply unavailable to you, and no amount of wanting it will help:

**After:** **Two conditions are disqualifying.** If either holds, the engine is unavailable to you:

**220. Before:** **A third is a budget, not a bar** — and it is the one most often misread as a bar:

**After:** **A third is a cost you can budget for:**

**221. Before:** If the work is heavy or must run on *every* symbol, take the software loop (§6.4): five clocks more per symbol, and you get a place to stand |

**After:** If the work is heavy or must run on *every* symbol, take the software loop (§6.4): five clocks more per symbol, and you get a loop body to hold the work |

**222. Before:** **The rest are matters of degree too** — the engine will work, it just will not earn its keep:

**After:** **The rest are matters of degree too** — the engine will work, but it will not be worth its cost:

**223. Before:** This is not hypothetical; it is what the P2's RISC-V implementation does.

**After:** The P2's RISC-V implementation does this.

**224. Before:** XBYTE is an interpreter engine; interpretation is not always the goal.

**After:** (deleted)

**225. Before:** The through-line is Chapter 7's three decisions, generalised beyond CPUs:

**After:** Chapter 7's three decisions apply beyond CPUs:

## Appendix C: Further Implementations

**226. Before:** The useful thing to read from this table is **which rung of the dispatch ladder (§7.2) each one stands on** — the pattern is not the obvious one:

**After:** The table shows **which rung of the dispatch ladder (§7.2) each one stands on**:

## C.2 P2 Arc8de — eight 8080 arcade machines on one P2

**227. Before:** Its dispatch mechanism is not documented in the public materials, so it appears here as an existence proof, not a mined technique.

**After:** Its dispatch mechanism is not documented in the public materials, so it appears here only to show that it has been done.

## C.3 8080 games emulators — XBYTE in production

**228. Before:** They are also where three techniques in this book were found: the **guest-interrupt injection** of §17.4, the **halt-and-back-the-stream-up** idiom of §17.5, and — usefully — the **de-arm-and-substitute** debug technique of §13.3, which appears in the source as a commented-out arming pair beside a hand-rolled loop carrying a `debug()`.

**After:** Three techniques in this book come from them: the **guest-interrupt injection** of §17.4, the **halt-and-back-the-stream-up** idiom of §17.5, and the **de-arm-and-substitute** debug technique of §13.3, which appears in the source as a commented-out arming pair beside a hand-rolled loop carrying a `debug()`.

## C.4 The "Yume" emulator suite — console emulators on P2 + PSRAM

**229. Before:** **These use no XBYTE at all** — the appendix's sharpest illustration that instruction shape does not decide the rung.

**After:** **These use no XBYTE at all**.

**230. Before:** MisoYume makes the point sharply: the 65816 is byte-stream and opcode-first — by instruction shape the *ideal*

**After:** MisoYume shows that instruction shape does not decide the rung: the 65816 is byte-stream and opcode-first — by instruction shape the *ideal*

## C.5 MOS 6502 — the complete emulator behind Chapter 16's slice

**231. Before:** It carries everything the capstone leaves out by charter: all 256 opcodes including the

**After:** It carries everything Chapter 16 leaves out: all 256 opcodes including the

**232. Before:** Two details are worth reading closely, because both are techniques this book teaches, arrived at independently:

**After:** Two of its details are techniques this book also teaches:

**233. Before:** pattern that outran its handler — §13.3's trap, and §13.3's remedy, in shipped code.

**After:** pattern that outran its handler, as §13.3 recommends.

## C.8 riscvemu — the road not taken

**234. Before:** ## C.8 riscvemu — the road not taken {#sec-c-8}

**After:** ## C.8 riscvemu — translating instead of interpreting {#sec-c-8}

**235. Before:** It is here because of what it *does not* do: rather than interpret 32-bit fixed-width instructions, it **translates them to native PASM2** and runs the translation (§19.7).

**After:** Rather than interpret 32-bit fixed-width instructions, it **translates them to native PASM2** and runs the translation (§19.7).

## C.9 A minimal community example — the "essential XBYTE" VM

**236. Before:** This last pointer is the opposite, and just as useful: the **smallest complete XBYTE VM** a community member could reduce it to — four bytecodes (`PUSH`, `ADD`, `SUB`, `HALT`) that compute a value and blink it on an LED.

**After:** This last pointer is the **smallest complete XBYTE VM** a community member could reduce it to — four bytecodes (`PUSH`, `ADD`, `SUB`, `HALT`) that compute a value and blink it on an LED.

## Appendix D: Troubleshooting

**237. Before:** *This is the bug that will cost you the most time, because it is timing-dependent and will not reproduce* |

**After:** *This one is hard to find, because it depends on timing and may not reproduce* |
