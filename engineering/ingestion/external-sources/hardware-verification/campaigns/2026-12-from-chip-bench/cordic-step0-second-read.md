# CORDIC result latency: second read

Reading under review: cordic-step0-reading.md

**1. Assumed clocks: AGREES.** I re-opened each cited line.
- The CSV rows match the reading (clock column, physical lines): ADD :34 is 2, TJZ :198 is "2 or 4", QMUL :259 is 2...9, GETQX :282 is 2...58, GETCT :284 is 2, JMP D :341 is 4, CALL :427 is 4.
- EF-053 and EF-117 carry no assumed clock.
- EF-178 carries the two assumptions the reading marks: no clocks at the REP exit, and TJZ taken costing 4.
- The EF-178 JMP+GETQX control reads 6 (log :312, :364), which supports 4 + 2 for those two instructions.
- Finding 1 (minor, no effect on the verdict): the TJZ taken-is-4 inference rests on SD:286 and the JMP rows. Nothing ingested states it for TJZ itself. The reading already marks it as assumed.

**2. Sequences: AGREES.**
- T053:208-217 runs `qmul vx,vx`, `getct`, `getqx`, `getct`, `sub`, and stores the raw difference. The printed 58 is confirmed by log :25 ("58 ticks").
- T117:1289-1299 runs `qmul`, `call #k_mread`, `getct`, `getqx`, `getct`. The log shows pair 2 and pending reads of `$34` (52). The `$0000_0034` is hex, which I decoded as 52.
- T178:3033-3041 matches the reading's account. The REP block holds only QMUL and ADD, and TJZ sits outside it. Row `1, 0, %00, 2` is at :4019 and the log (:258) shows "2 0 : 50 2". The first-read figure subtracts the pair (:1358).
- All three programs run in cog execution (`org`/`org 0`).

**3. Arithmetic: AGREES.**
- EF-053: 2 + 56 = 58.
- EF-117: 4 + 2 + 52 = 58.
- EF-178: 0 + 2 + 4 + 2 + 4 + 46 = 58, where 46 = 52 − 6, which is 52 less the cited 2 + 4 = 6 (the JMP is inside the measured 52).

**4. Frame and unknowns: AGREES.**
- P1 is a premise, and the back-to-back pair of 2 is consistent with it.
- Absence of a U1 statement: a search of the silicon doc for "hand.?off" returns only SD:3315, and that line is the control hit.
- Absence of a U2 statement: a search for `getq[xy]` in the silicon doc finds nothing on when a waiting GETQX completes. The SD:3413 text only gives the 2-clock empty read.
- The hardware manual's CORDIC lines (HM:645-735, including :655) give "55 clocks later" and "ready to be picked up at any moment". They give no U1 or U2 offset.
- Finding 2 (observation, no effect on the verdict): the demo listing at SD:3468 shows a GETQY with running sum 60, labelled "no waiting". The legend leaves open whether that figure is the end or the hand-off clock. The reading already says the demo does not narrow the range.

**5. Conclusion: AGREES.**
- With L = 58 − c − (H − T) and c in 0..2, a latency of 55 needs H − T of 1 to 3 clocks.
- A latency of 52 needs H − T of 4 to 6 clocks.
- If H ≤ T, then L ≥ 56.
- The 56–58 range for a bench arm follows from c in 0..2 and is correctly labelled an inference.
- The observation that 58 equals the GETQX table maximum is correctly marked as not a derivation.

**6. Should it be SETTLES? No.** The 58-clock interval is sound and fully cited, with no assumed row in EF-053 and EF-117. A latency from the hand-off still needs two offsets that no ingested document gives: the hand-off position (U1) and the read-out offset (U2). The rule says any assumed timing makes the verdict DOES NOT SETTLE, and the runs bound the latency without pinning it.

**Second-read verdict: DOES NOT SETTLE**

I agree with the first reading's verdict and with its named range: 58 clocks from the QMUL's end to the stalled GETQX's end, with a latency of 56..58 minus (H − T).

Not checked:
- Each of the seven EF-053 logs (I opened one), and the second EF-178 log lines (:240, :300, :228, :364).
- The LEDGER lines (:710, :2048, :2811) themselves.
- The spacing claim behind the 8-clock slots at SD:3413.
- The bodies of the T117 `k_put` and `k_done` routines.
- Whether `pollqmt` and `c_st` changed anything before the QMUL.
- Any CSV or hardware-manual statement outside the searched terms.

*(Returned by a separate read-only agent on 2026-12-01 and saved verbatim by the arbiter.)*
