# P-F design: the first word in `%11100` continuous mode (enable order, WYPIN gap, clock rate)

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pf-sync-tx-first-word.spin2`
Build (after the round-3 changes, §14): `pnut-ts -d` v1.55.12, exit 0; `.bin` 23,926 bytes, sha256
`a1e88a2ae4c0f20371334b11686e3acccba4ab457bc4b8aebb878a4ced475e6b`.
- Round 2 was 23,662 bytes, `95565db0…5566e`.
- Round 1 was 23,234 bytes, `b280e70b…b1f23`.
- Round 0 was 22,370 bytes, `51d7f6b8…5890d`.

The listing (`-l`) was made in a
scratch directory outside the repo; a rebuild there has the same hash. DEBUG data is 8 of 10,746 bytes, and
the program has two `debug()` sites. Every line is built in a hub buffer and printed with `zstr_`.

## 1. Questions

- **VO-J-081** (`…/hardware-verification/VERIFICATION-OPPORTUNITIES.md:126`), screen ids **F2–F4**
  (`need-screen.md:23`). In `%11100` continuous mode, which of these decides whether the first word
  survives: the WYPIN gap (F2), the enable order (F3), or the clock rate (F4)? EF-090's two arms changed
  the order and the gap together, at one clock rate.
- **F1 (EF-015) is cut** (`need-screen.md:42`) and is not built.
- The plan names P4–P6 for P-F (`P2KB-EVIDENCE-TRUST-SPRINT-PLAN.md:420`). The rig uses exactly P4, P5
  and P6, which lie inside P0–P7.

## 2. Sources

SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`.

| Fact used | Source |
|---|---|
| Continuous mode X.[5]=0: "a first word is written via WYPIN during reset (DIR=0) to prime the shifter. Then, after reset (DIR=1), the second word is buffered via WYPIN"; the buffer advances to the shifter and IN rises after each word | SD:4650 |
| Start-stop mode X.[5]=1: a WYPIN before the first clock flows through to the shifter | SD:4652 |
| X.[4..0] = bits − 1 | SD:4654 |
| Single-stage buffer; "During reset, the buffer flows straight into the shifter" | SD:4656 |
| Output low in reset; at release it shows the LSB of the word written in reset | SD:4660 |
| A new bit is output 2 clocks after a registered B rising edge | SD:4644 |
| RX X.[5]=0 samples A just before the B edge; data is MSB-justified, `SHR 24` for 8 bits | SD:4671, :4677, :4679 |
| `%00101` transition output: the base period runs freely from release; Y transitions begin "at the next base period"; IN rises when they complete; output low in reset | SD:3991, :3993, :3995, :3997 |
| Reset keeps the configuration; "some mode-related state bits will be reset while DIR is low"; 126 state bits are shared between modes | SD:3854-3862 (:3856) |
| WRPIN, WXPIN, WYPIN, RDPIN and AKPIN acknowledge (lower IN); IN takes 2 clocks to drop | SD:3845, :3847-3851 |
| COGINIT loads $000..$1F7 | SD:376-377 |
| WAITX 2+D, WYPIN 2, DIRH 2, NOP 2, JMPREL, WRC, TESTP, GETCT | CSV `P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`:290, :243, :374, :25, :348, :417, :365, :284 |
| EF-090: arm A (W1 in reset, DIRH, W2) gave `$A5,$3C` 5/5; arm B (DIRH, W1, W2) gave `$3C,$3C` 5/5; P4/P5/P6, words `$0100_0078` / `$4A` / `$6700_003A`, 100 clocks per transition | `P2-EMPIRICAL-FINDINGS.md:1631-1649`; rig `campaigns/2026-10-kb-findings/tests/test-f526-sync-tx-prime-in-reset.spin2` |

The VO row records the source search for this question. No source says a WYPIN after reset loses the first
word, and none states a gap or clock-rate dependence.

## 3. What the VO text leaves open, and what the rig adds (lesson 8: the review text was checked, not followed blindly)

1. **EF-090 cannot tell "W2 sent twice" from "the old word sent first".** EF-090's arm B ran straight after
   arm A, whose last word was W2 = `$3C`. Under the documented model the pin still held that `$3C` at the
   reconfiguration, because SD:3856 lets state outlive DIR low. If the shifter keeps it, the B result
   `$3C,$3C` is "stale `$3C`, then W2"; it is not necessarily "W2 twice". The VO row's discriminator
   (`$A5,$3C` vs `$3C,$3C` vs other) prints the same thing under both readings.
   - The rig therefore sets the pin's earlier word **on purpose** in every run, with a **pre-load**: TX is
     configured, `$C6` is written in reset, then all three pins are reset.
   - `$C6` is a marker that is neither W1 nor W2. W1 and W2 stay EF-090's `$A5` and `$3C`.
2. **The pre-load is not EF-090's history.** EF-090's arm B followed a pin that had been released and
   clocked. The pre-load writes in reset only.
   - The EF-090 B control is run as **B0**: no pre-load, run straight after arm A (`pins_ok` checks that
     `A_B0 = A_A + 1`).
   - **B** is the same sequence with a `$3C` pre-load.
   - B against B0 is a pre-registered reading, **HISTORY**. It is not a gate, because ORDER, GAP and RATE
     compare only pre-loaded arms with each other.
   - **Superseded in round 2 (§13).** Every factor arm now starts from a **pre-run**: arm A's own sequence
     at N = 100, run inside the same worker and checked for `$A5,$3C`, then a reset. That is EF-090's
     state. The pre-load is kept only on B (`$3C`), BS and R (`$C6`). HISTORY is now B against BH, both
     in-run.
3. **"A gap longer than one word time"**: in EF-090 the clock starts only after both writes, so no clock runs
   during any gap here either. "Word time" is a duration (1,600 clocks at N = 100); no shifting happens in
   it. A gap with the clock running is a different procedure and is not measured.
4. **Order and gap held apart.** Arm A writes `WYPIN W1, DIRH, WYPIN W2`: the W2 write starts 4 clocks after
   the W1 write, with a DIRH between them.
   - **BP** is `DIRH, WYPIN W1, DIRH, WYPIN W2`: the same interval and the same instruction between the
     writes. Only the leading DIRH differs from AH, which is A after the pre-run (round 1: AS, A with the
     `$C6` pre-load).
   - **BN** puts a NOP in place of the second DIRH. If BP and BN differ, the DIRH with DIR already high
     acted, and ORDER prints NOT SEPARABLE.
5. **Clock rate (F4)** is varied through the clock pin's base period (its WXPIN X), at N = 10, 30, 100, 300
   and 1000 clocks per transition. The system clock is never changed. The question can be answered this
   way, so nothing needed a system-clock change.

## 4. Rig

- **Board and build.** Bare P2 Edge at 200 MHz from the 20 MHz crystal, set once. `DEBUG_COGS = %0000_0001`,
  so the debugger is only in cog 0, on P62/P63.
- **Supervisor and workers.**
  - Cog 0 supervises and prints. Each run is a fresh worker started with `COGINIT COGEXEC_NEW`. Its record
    is filled with `SENT` and `R_SELF = @rec`.
  - The worker checks `h_self == PTRA` (lesson 5: both are absolute hub addresses). It writes its eleven data
    longs (seven for the arm's own run, four for the pre-run), and then DONE last.
  - Cog 0 stops the worker as soon as DONE appears. A worker that has not reported in **20 ms** is stopped
    and the run is **HUNG**.
  - PINCLEAR on P4..P6 runs before and after every run.
- **Pins.** Nothing may be attached to P4, P5 or P6.

| Pin | Word | Mode | Selectors reach | Drives |
|---|---|---|---|---|
| P4 TX | `$0100_0078` = `P_SYNC_TX\|P_OE\|P_PLUS1_B` | `%11100` | B = P5 | P4 |
| P5 CLK | `$0000_004A` = `P_TRANSITION\|P_OE` | `%00101` | own pin (not read by the mode) | P5 |
| P6 RX | `$6700_003A` = `P_SYNC_RX\|P_MINUS2_A\|P_MINUS1_B` | `%11101` | A = P4, B = P5 | none (TT %00) |

`pins_ok()` checks the following before anything runs; any failure prints RIG FAIL and nothing runs:
- the pin numbers;
- each word's A/B selector field and mode field, and the RX TT field;
- the words being distinct, and the rate table;
- every arm-table row: sequence, rate, words, pre-load, transitions vs words expected, and X vs sequence;
- the rate-group slots and the gap-ladder rows and intervals;
- the record and register layout (offset against offset);
- the worker image: long-aligned and exactly `$1F8` longs.

**One run (worker, cog RAM only):**
1. Reset all three pins: DIRL, WRPIN #0, OUTL, WAITX 100. The four pre-run data longs are set to NONE.
2. Set the starting state from the arm's `pre`. There are three choices (round 2):
   - **none** (C1/C2, A, B0): nothing is done.
   - **pre-run** (every factor arm, i.e. every arm except C1/C2, A, B0, B, BS and R):
     - `w_cr` at N = 100;
     - TX WRPIN, then WXPIN `%0_00111`, then WYPIN `#$A5` in reset, then DIRH, then WYPIN `#$3C`;
     - `w_col` with 32 transitions and 2 words, copied to the pre-run longs;
     - then reset all three.
   - **pre-load** (B, BS, R): DRVL P5 (TX's B input held low rather than floating), TX WRPIN, then WXPIN
     `%0_00111`, then WYPIN pre in reset, then WAITX 100, then reset all three.
3. Configure the clock and receiver (`w_cr` at the arm's N): CLK WRPIN, WXPIN N, DIRH; then RX WRPIN,
   WXPIN `%0_00111`, DIRH; then WAITX 100. No clock edge occurs before the clock WYPIN.
4. Configure TX: WRPIN, then WXPIN with the arm's X. `JMPREL` jumps to the arm's sequence, which ends
   `JMP #w_run`.
5. Read the words. `w_run` loads the transitions and the words expected, then calls `w_col`. `w_col` does
   GETCT t0 and WYPIN of the transitions to CLK. For each expected word, it polls TESTP RX, then does RDPIN,
   SHR 24 and records t = CT − t0. The limit is 400,000 clocks per word.
6. Wait for the clock run to end: TESTP CLK, with an 800,000-clock limit.
7. Check for an extra word: WAITX 4N, then TESTP RX goes into `extra` (WRC).
8. Reset all three pins, write the data (SETQ+WRLONG, 11 longs), then write DONE.

From the last TX write to the clock WYPIN, every arm runs the same instructions: `JMP #w_run`, MOV, MOV,
CALL `w_col`, GETCT, WYPIN.

**Lesson 6 (image).**
- Every register is an initialised `long`; there is no `res`.
- `$0DF..$1F7` hold `$FD80_0075` = `JMP #\$075` = `w_halt`, which is a self-loop (round-2 listing; it was
  `$0B9..` / `$07F` in round 0).
- `$000` is `TJNZ w_once,#w_halt`, so a re-entry at `$000` stops there.
- Executable at start: `$000..$1F7`, all from the image. `$1F8..$1FF` are the special registers. The LUT is
  not loaded (it may hold an earlier cog's data) and no code branches to it.
- One branch target is computed: `JMPREL h_seq`. It is bounded by `cmp h_seq,#S_N wc` / `if_nc jmp
  #w_halt` before it, so it lands only in the 12-entry table. No other cog-RAM, LUT or hub branch address
  is computed. (Round 0 said "no address is computed"; the review's check 7 corrected it.)

**Lesson 1 (hub phase).** No hub instruction lies between the first pin write and the last word read.
- The listing shows the hub instructions only at `$002`/`$003` (SETQ, RDLONG header) and at the end (SETQ,
  WRLONG data, WRLONG DONE).
- The timed path is all cog execution. The clock's base-period phase is set by its own DIRH inside the
  run. No two cases are subtracted.

**Lesson 2 (flags traced).**
- RX IN: RX is reset in every run (DIRL plus WRPIN #0 at step 1) and released at step 3. No B edge occurs
  before the clock WYPIN, so nothing can raise IN early. Each RDPIN acknowledges it (SD:3845). The SD
  states no reset value of IN for `%11101`; an early IN would show as a TIME or RX round.
- CLK IN: the clock WYPIN acknowledges it; it rises only when the transitions complete (SD:3995).
- C through `w_word`:
  - TESTP WC sets C.
  - On the `.got` path, GETCT, RDPIN, SHR and SUB carry no WC, so C stays 1.
  - On a timeout, CMP WC gives C = 0, and RET without WCZ keeps the flags.
- Z: `cmp w_nexp,#2 wz` comes before the second `call #w_word`, and `w_word` has no WZ. So the
  `if_z_and_c` lines see the CMP's Z and the second word's C.
- The pre-run's state is cleared before the arm runs. Its RX and CLK IN, and its extra, t1 and t2 values,
  are dropped by the reset after the pre-run and overwritten by the arm's own `w_col`. Only the copied
  words, word count and clock-done flag are kept.

**Lesson 7.** There are no two-cog arms. Cog 0 does not touch P4–P6 while a worker runs.

## 5. Arms

Defined in the arm table `atab`, in run order, 5 rounds each (round 2).
- **N** is clocks per transition.
- **Start** is the starting state: none, a pre-load word, or the pre-run (arm A at N = 100, then a reset).
- **Interval** is from the start of the W1 WYPIN to the start of the W2 WYPIN.
- 16 transitions carry one 8-bit word.
- Every arm is at N = 100 unless the table says otherwise.

| Arm | Sequence after TX WRPIN/WXPIN | Start | Interval | Role |
|---|---|---|---|---|
| C1, C2 | start-stop (X `%1_00111`): DIRH, WYPIN W (C1 `$A5`, C2 `$3C`); 16 tr | none | — | CONTROL: gRate |
| A | WYPIN W1 (reset), DIRH, WYPIN W2; 32 tr | none | 4 | CONTROL: gEf (EF-090 A) |
| B0 | DIRH, WYPIN W1, WYPIN W2 | none (after A) | 2 | CONTROL: gEf (EF-090 B, EF-090's history) |
| B | as B0 | pre-load `$3C` | 2 | HISTORY (vs BH), PRE-LOAD WORD (vs BS) |
| BS | as B | pre-load `$C6` | 2 | PRE-LOAD WORD; W1'S PLACE |
| R | DIRH, no write | pre-load `$C6` | — | W1'S PLACE: what the pin sends with no write after the reconfiguration |
| AH | as A | pre-run | 4 | PREMISE gAH (keep); ORDER base; primed-gap base; RATE base |
| BH | as B | pre-run | 2 | PREMISE gBH (loss); ladder base; BD base; RATE base; HISTORY |
| BP | DIRH, W1, DIRH, W2 | pre-run | 4 | ORDER (vs AH) |
| BN | DIRH, W1, NOP, W2 | pre-run | 4 | ladder; DIRH check for BP |
| BG1 / BG2 / BG3 | DIRH, W1, WAITX 30 / 4000 / 100000, W2 | pre-run | 34 / 4004 / 100004 | ladder |
| BD | DIRH, WAITX 4000, W1, W2 | pre-run | 2 (DIRH→W1 4004) | GAP DIRH→W1 (vs BH) |
| AGP | W1 (reset), WAITX 4000, DIRH, W2 | pre-run | 4006 | GAP primed, before DIRH (vs AH) |
| AGQ | W1 (reset), DIRH, WAITX 4000, W2 | pre-run | 4006 | GAP primed, after DIRH (vs AH) |
| AA | W1, W2 (both in reset), DIRH | pre-run | 2 | RESET-ONLY |
| AAG | W1, WAITX 4000, W2 (both in reset), DIRH | pre-run | 4004 | RESET-ONLY |
| C1@N, C2@N | as C1, C2 | none | — | rate gates, N = 10, 30, 300, 1000 |
| AH@N, BH@N | as AH, BH | pre-run (always at N = 100) | — | RATE cells |

That is 35 arms and 175 runs. 4004 and 100004 clocks are more than one word time at N = 100 (1,600
clocks). `pins_ok` checks every row's start against its role (`xpre`).

## 6. Readings (pre-registered; also in the program header)

**Round class**, computed by cog 0 from the raw record, in this order:

| Class | Condition | Status |
|---|---|---|
| HUNG | no DONE within 20 ms | NO READING |
| PRE | (pre-run arms) the pre-run did not receive exactly 2 words, `$A5`,`$3C`, with its clock run complete | RIG FAIL |
| CLK | CLK IN not seen within the limit | RIG FAIL |
| RX | words received ≠ expected, or an extra word | RIG FAIL |
| TIME | t1 ∉ [13N, 16N+64], or (2 words) t2−t1 ∉ 16N ± (N+32) | RIG FAIL |
| Controls | EXACT (the word sent) / WRONG | — |
| R | RMM `$C6,$C6` / RM `$C6`,other / R00 `$00,$00` / OTHER | — |
| Others | K `$A5,$3C` · L3C `$3C,$3C` · LM `$C6,$3C` · L00 `$00,$3C` · OTHER | — |

RX frames words on clock edges alone, whatever TX sends, so word count and word timing are properties of the
rig. The TIME window is derived as follows:
- The first transition comes within N clocks of the WYPIN (SD:3993).
- The 8th rising edge is transition 15, at d0 + 14N.
- Pin-input latency, RX latency and the 14-clock poll loop add a few tens of clocks.
- Word spacing is 16N, with ±(poll jitter + latency).

A one-word error would move t by 16N, so the window cannot pass one. The window proves in-run that the clock
ran at the commanded N (lesson 3).

**Arm status**, in this order:
1. A gate it rests on failed: RIG FAIL. If only gAH failed: NO READING.
2. Any round PRE, CLK, RX or TIME: RIG FAIL.
3. Any round HUNG: NO READING.
4. Rounds in different classes: NO READING.
5. Otherwise the arm reads its common class.

The per-class tally prints on every READ line before the status, so an effect seen in some rounds is shown
before any NO READING. Kept = K. Lost = L3C, LM or L00.

**Factor readings** (round 2; §12 and §13 give the changes). F2–F4 are read only on pre-run arms. Every pair
below differs in one thing, and both arms of a pair start from the same pre-run.
- **Premise for ORDER, GAP and RATE: gAH (AH kept) and gBH (BH lost).** If either fails, all three print
  NO READING ("no loss to decompose" for gBH). PRE-LOAD WORD, W1'S PLACE and RESET-ONLY still read. HISTORY
  reads only with gBH TRUE (round 3). Under every hypothesis in §7, BH is in B0's state (the pin has run, last word `$3C`), so neither H-HIST
  nor H-PRE can fail gBH.
- **ORDER (F3)**, read only with BN read:
  - BP and BN both read and differ: NOT SEPARABLE.
  - BN OTHER: NOT SEPARABLE (the DIRH check cannot pass).
  - BN not read: NO READING ("BN check not read").
  - Otherwise: BP kept, does not decide; BP lost, DECIDES; BP OTHER, OTHER; BP not read, NO READING.
- **GAP (F2)** has four parts.
  - The W1→W2 ladder (BH 2, BN 4, BG1 34, BG2 4004, BG3 100004):
    - All read, all lost or all kept: does not decide.
    - Lost, then kept, monotone in the interval: DECIDES, with the threshold pair printed.
    - Not monotone: OTHER.
    - Some cells unread: a kept and a lost cell both seen gives DECIDES (seen); otherwise OTHER, else NO
      READING.
  - DIRH→W1: BD against BH; DECIDES if they differ.
  - Primed: AGP lost, or AGQ lost, gives DECIDES (AH is K by gAH).
  - GAP DECIDES if any part does. Otherwise it is OTHER, or NO READING, if any part is. Otherwise it does
    not decide.
- **RATE (F4).** For each N ≠ 100: AH@N kept/lost against AH, and BH@N against BH. The pre-run is always at
  N = 100, so only the arm's own clock run changes.
  - Any read pair that differs: DECIDES.
  - The same kept/lost but a different lost class prints "replacement word differs".
  - Otherwise as for GAP.
- **HISTORY.** B against BH: the same sequence and the same last word, `$3C`. What differs (round 3, R3-S2):
  - **B** has had a reset-time WYPIN since the pin last ran (its pre-load);
  - **BH**, like B0, has run since its last reset-time WYPIN (the pre-run).

  Every arm reconfigures TX before its sequence, so "run since its reconfiguration" names nothing that
  differs. Readings:
  - gBH FALSE: NO READING ("BH did not reproduce B0"), followed by an observation line "B0 lost, BH
    <class>: the in-worker pre-run differs from a run in a stopped worker" (R3-S1).
  - Otherwise, both read and kept/lost differ: DECIDES.
  - Same: does not decide; a different replacement word is printed.
  - Otherwise: OTHER or NO READING.
- **PRE-LOAD WORD.** B (pre `$3C`) against BS (pre `$C6`): the same sequence, one word different.
  - Both read and kept/lost differ: DECIDES.
  - Same: does not decide; a different replacement word is printed.
  - Otherwise: OTHER or NO READING.
- **W1'S PLACE** (BS, cross-checked by R):
  - BS not read: NO READING.
  - BS LM with R RMM or RM: STALE.
  - BS LM with R read otherwise: OTHER (inconsistent). BS LM with R not read: NO READING.
  - BS L3C: W2 FIRST.
  - BS L00: ZERO FIRST.
  - BS K: KEPT WITH PRE `$C6`.
  - Anything else: OTHER.
- **RESET-ONLY** (AA, AAG):
  - L3C: the later write in reset replaces the first (SD:4656).
  - K: the first reset write is kept.
  - Otherwise: as read.
- **VERDICT.**
  - `CAUSE: ORDER x | GAP y | RATE z | HISTORY h | PRE-LOAD WORD p`.
  - If all five are read (each DECIDES or does not decide), it prints `VERDICT: DECIDES: <list> (the
    others do not, in the tested range; ORDER GAP RATE read after a pre-run of arm A, EF-090's state)`.
  - Otherwise it prints `VERDICT: INCOMPLETE - deciding: …; OTHER: …; NOT SEPARABLE: …; not read: …
    (ORDER GAP RATE read after a pre-run of arm A)`.
  - NONE is not a reading: the §12 B1 argument still holds with gBH in place of gBS, so no record can give
    it. The code prints `VERDICT: OTHER` for an all-"does not decide" record, as a guard only.
  - gRate[100] or gEf FALSE gives `NO VERDICT: RIG FAIL`. gAH or gBH FALSE no longer stops the verdict: it
    makes ORDER, GAP and RATE NO READING, so the verdict is INCOMPLETE.

## 7. Hypotheses and predictions (the discriminator)

The table has two parts.
- **Factor columns** (H-ORD, H-GAP, H-RATE) predict the pre-run arms, which carry F2–F4. They also give
  BS, B and R on the assumption that the pre-load behaves like the history.
- **State columns** (H-HIST, H-PRE) predict the pre-load arms: B, BS and R. BH is in B0's state under both,
  so the factor arms read under them, whichever factor hypothesis is true.

In round 1 the H-HIST column gave BS as lost. That was wrong (R2-S2): H-HIST puts B and BS in the same state.

| Arm | H-ORD/stale | H-ORD/W2-first | H-GAP, T ≤ 4 | H-GAP, 4 < T ≤ 34 | H-RATE | H-HIST | H-PRE |
|---|---|---|---|---|---|---|---|
| AH (gate) | kept | kept | kept | kept | kept | kept | kept |
| BH (gate, = B0) | L3C | L3C | L3C | L3C | L3C | L3C | L3C |
| BP / BN | lost | lost | kept | lost | — | per the factor truth | per the factor truth |
| BG1 / BG2 / BG3 | lost | lost | kept | kept | — | per the factor truth | per the factor truth |
| BD | lost | lost | lost | lost | — | per the factor truth | per the factor truth |
| AGP / AGQ | kept | kept | kept | kept | — | per the factor truth | per the factor truth |
| AH@N / BH@N | as N = 100 | as N = 100 | as N = 100 | as N = 100 | some cell flips | per the factor truth | per the factor truth |
| B (pre-load `$3C`) | L3C | L3C | L3C | L3C | — | **kept** | L3C |
| BS (pre-load `$C6`) | LM | L3C | L3C | L3C | — | **kept** | **kept** |
| R | RMM | not predicted | not predicted | not predicted | — | not predicted | not predicted |
| AA / AAG | L3C (SD:4656) | L3C | L3C | L3C | — | — | — |
| **Printed** | ORDER DECIDES | ORDER DECIDES | GAP DECIDES (2→4) | ORDER + GAP DECIDE | RATE DECIDES | HISTORY DECIDES (B kept vs BH lost); PRE-LOAD WORD does not (B, BS both kept); **ORDER, GAP, RATE read** | PRE-LOAD WORD DECIDES (B lost vs BS kept); HISTORY does not (B, BH both lost); **ORDER, GAP, RATE read** |

H-HIST and H-PRE are told apart by HISTORY and PRE-LOAD WORD, and each leaves F2–F4 readable. Read with one
factor hypothesis (for example H-ORD/stale under H-HIST), the record prints `VERDICT: DECIDES: ORDER HISTORY
(…)`. §13 traces this.

The hypotheses:
- **H-ORD/stale**: after release a WYPIN fills only the buffer, the shifter keeps what it held, and a second
  WYPIN overwrites the buffer.
- **H-ORD/W2-first**: after release and before the first edge, writes also reach the shifter, unless a
  reset-time write has loaded it.
- **H-GAP(T)**: a post-release WYPIN moves into an empty shifter T clocks after it is written, unless it is
  overwritten first.
- **H-RATE**: the outcome depends on N.
- **H-HIST** (named in round 3): the outcome depends on whether the pin has had a reset-time WYPIN since it
  last ran (B, BS: kept under H-HIST), or has run since its last reset-time WYPIN (BH, B0: lost). Rounds 1–2
  called this "run since its last reconfiguration". That named nothing that differs, because every arm
  reconfigures TX (R3-S2).
- **H-PRE** (round 1): the earlier word decides. The word the pin held before the reconfiguration
  (`$3C` vs `$C6`) decides whether a post-release W1 is lost: BS is kept and B is lost. In round 1 this
  failed gBS and left F2–F4 unread. In round 2 the factor arms do not use the pre-load, so they read.

A release-latency hypothesis, "writes within k clocks after DIRH act as reset writes", is excluded by EF-090
itself. Arm A's W2, 2 clocks after DIRH, did not replace W1, while arm B's W1, also 2 clocks after DIRH, was
lost. BD (DIRH→W1 4004) still measures the effect of a delay after release.

## 8. Gates (lesson 4: each flag has a TRUE and a FALSE assignment)

| Flag | TRUE / FALSE (program lines) | Condition | On FALSE |
|---|---|---|---|
| gPins | 343 / 341 | `pins_ok()` | nothing runs |
| gRate[k] | 706 / 708 | C1@N and C2@N each read EXACT (5/5, no rig class) | every arm at that N: RIG FAIL |
| gEf | 723 / 699, 725 | gRate[100], A reads K, B0 reads L3C | every arm except the C1/C2 controls, A and B0: RIG FAIL; factors print NO VERDICT |
| gAH | 737 / 700, 739 | AH reads K (gated by gRate + gEf) | the factor arms (all but C1/C2, A, B0, B, BS, R, AH, BH): NO READING; ORDER, GAP, RATE NO READING; VERDICT INCOMPLETE |
| gBH | 749 / 701, 751 | BH reads L3C, LM or L00 (gated by gRate + gEf, not by itself) | ORDER, GAP, RATE NO READING ("no loss to decompose"); **HISTORY NO READING** plus the B0-vs-BH observation line (round 3); PRE-LOAD WORD, W1'S PLACE, RESET-ONLY still print; VERDICT INCOMPLETE |

The line numbers are the round-3 program's (`grep -n` for `gPins :=`, `gRate[k] :=`, `gEf :=`, `gAH :=`,
`gBH :=`). Round 1's gPre and gBS are retired.

Each arm is gated as follows:
- C1/C2: no gate.
- A and B0: gRate.
- B, BS, R, AH and BH: gRate and gEf.
- All other (factor) arms: gRate, gEf and gAH.

Positive and negative per cell:
- B0 (lost) and A (kept) show at N = 100 that the rig sees both outcomes.
- At every N, C1 (`$A5`) and C2 (`$3C`) show that the rig receives each word identity exactly, in the
  word slot it frames. A first word other than `$A5` is therefore visible at that N, and so is its absence.
- TIME proves the clock rate itself.

## 9. Hand-trace of the analysis (§1.5.2 rule 7)

Each trace runs on a constructed record through `rclass`, `arm`, `kl` and the factor code.

**Round-2 reading of these traces.** They were written for round 1. With the substitution below, the code
path is the same:
- AS becomes AH; BS as ladder, BD and RATE base becomes BH; AS@N and BS@N become AH@N and BH@N.
- gPre becomes gAH; gBS becomes gBH. The scope text becomes "read after a pre-run of arm A".

The pre-run factor arms' lost class under H-ORD/stale is L3C, not LM, because the stale word after a pre-run
is `$3C`. Kept/lost, and so every factor value, is unchanged. HISTORY now compares B with BH rather than B0.
BS keeps only its PRE-LOAD WORD and W1'S PLACE roles. The round-2 branches are traced in §13.

- **Repeated identical, H-ORD/stale.**
  - Raw records:
    - C1: `n 1, $A5, x 0, cd 1, t 1450` gives t ∈ [1300, 1664], so EXACT; likewise C2 (`$3C`). gRate[2]
      is TRUE.
    - A: `$A5 $3C`, t 1450/3050 (Δ 1600 ∈ [1468, 1732]), so K.
    - B0: `$3C $3C`, so L3C, and gEf is TRUE.
    - AS: K, so gPre is TRUE. B: L3C.
    - R: `$C6 $C6`, so RMM.
    - BS: `$C6 $3C`, so LM.
    - BP, BN, BG1-3 and BD: LM. AGP and AGQ: K. AA and AAG: L3C.
    - At N = 10: C1 t 150 ∈ [130, 224]; AS@N K; BS@N LM.
  - Factors:
    - ORDER: kl(BP) = 0 and kl(BN) = 0, so DECIDES.
    - Ladder: [0,0,0,0,0], nk = 0, so it does not decide. BD/BS 0/0: does not. AGP and AGQ are 1: does
      not. So GAP does not decide.
    - RATE: va = 1, vb = 0 = kl(BS), and the classes are equal, so it does not decide.
    - gBS: BS LM, so TRUE.
    - HISTORY: kl(B) = 0 and the classes are equal, so it does not decide.
    - PRE-LOAD WORD: B lost, BS lost, so it does not decide; "replacement word differs: L3C vs LM".
    - W1'S PLACE: STALE.
  - Output: `CAUSE: ORDER DECIDES | GAP does not decide | RATE does not decide | HISTORY does not decide |
    PRE-LOAD WORD does not decide` and `VERDICT: DECIDES: ORDER (the others do not, in the tested range;
    ORDER GAP RATE read on pre-loaded pins)`.
- **H-GAP, T ≤ 4.**
  - BS L3C; BN, BP and BG1-3 K; BD L3C.
  - ORDER: vo = 1, vn = 1, so it does not decide.
  - Ladder [0,1,1,1,1]: fk = 1 and monotone, so `DECIDES: lost at 2, kept from 4 clocks`.
  - `VERDICT: DECIDES: GAP`. W1'S PLACE: W2 FIRST.
- **H-GAP, 4 < T ≤ 34.**
  - BP and BN lost (L3C), so ORDER DECIDES.
  - Ladder [0,0,1,1,1], so GAP DECIDES (lost at 4, kept from 34).
  - `VERDICT: DECIDES: ORDER GAP`.
- **Varying record.**
  - BG2 rounds K,K,L3C,K,K: `same` is FALSE, so ST_MIX. The READ line prints `K 4 L3C 1 -> NO READING
    (rounds disagree)`.
  - Ladder [0,0,0,NR,0]: nk = 0, nl = 4, nb = 1, so NO READING.
  - With BP and BN lost: `VERDICT: INCOMPLETE - deciding: ORDER; OTHER: none; NOT SEPARABLE: none; not
    read: GAP (ORDER GAP RATE on pre-loaded pins)`.
- **An unread cell beside a flip.** Ladder [0,0,1,NR(HUNG),1]: nk = 2, nl = 2, nb = 1, so "DECIDES (seen: a
  kept and a lost cell)".
- **The DIRH check.** BP 0 and BN 1 give ORDER NOT SEPARABLE (F_NS). The verdict is INCOMPLETE, with ORDER
  listed under "NOT SEPARABLE:", not under "not read:" (§12 S3).
- **Gate failures.**
  - B0 `$00,$3C` gives L00, so gEf is FALSE. Every gated arm then reads ST_GATE: "RIG FAIL (the EF-090
    gate failed)". `NO VERDICT: RIG FAIL`.
  - Round 2: AH L3C gives gAH FALSE. The factor arms print "NO READING (the pre-run keep gate, AH,
    failed)". ORDER, GAP and RATE print the gAH reason line, and the verdict is INCOMPLETE with them under
    "not read". (Round 1: AS L3C gave gPre FALSE and `NO VERDICT: NO READING`.)
- **Rate.**
  - C1@10 has one round with t1 = 500, so TIME. C1@10 is then ST_RIG and gRate[0] is FALSE. AS@10 and BS@10
    are ST_GATE ("RIG FAIL (the rate gate at its N failed)"), and RATE N=10 prints "not read". If no other
    N flips, RATE reads NO READING.
  - BS@10 K against BS LM gives "FLIPS", so RATE DECIDES.
  - BS@300 L3C against BS LM: "same kept/lost; replacement word differs: L3C vs LM".
- **HISTORY.** B K against B0 L3C gives HISTORY DECIDES. With BS lost, PRE-LOAD WORD (B kept, BS lost) also
  DECIDES, and the verdict is `VERDICT: DECIDES: … HISTORY PRE-LOAD-WORD (…; ORDER GAP RATE read on
  pre-loaded pins)`. The round-0 NOTE line is gone; its scope statement is now on the VERDICT line (§12 S2).
- The round-1 branches (gBS both ways, PRE-LOAD WORD, the ORDER/BN cases) are traced in §12.

These traces were done by hand on the source. The analysis has not been executed.

## 10. Hand-over facts for the run sheet

| Item | Value |
|---|---|
| File | `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pf-sync-tx-first-word.spin2` (load the `.bin`, 23,926 bytes, sha256 `a1e88a2ae4c0f20371334b11686e3acccba4ab457bc4b8aebb878a4ced475e6b`) |
| Build | `pnut-ts -d` v1.55.12 |
| Board | bare P2 Edge, nothing attached to P0–P7 (P4, P5, P6 driven or configured); no power-cycle needed |
| Load | RAM with DEBUG (pnut-term-ts, or PNut "Run with DEBUG") |
| Run time | about 1 s including the output (estimate). The round-2 pre-run adds about 4,000 clocks (20 µs) to each of 105 runs, roughly 2 ms in all. The test itself is under 30 ms of pin activity; printing dominates. |
| Hang limit | 20 ms per run. The longest legitimate run is about 0.6 ms (BG3 with its pre-run). A run in which every wait times out lasts about 16 ms with a pre-run (two full timeout sets), or 8 ms without, and still reports. |
| Done | the `VERDICT:` (or `NO VERDICT:`) line, then `PINS: P4, P5, P6 cleared`, then `=== END ===` |
| Output | about 277 lines (round 1: about 270): 7 legend/title lines; ARM and RAW lines (35 + 175); 8 GATE lines (5 rate, EF-090, PRE-RUN KEEP, PRE-RUN LOSS); 35 READ lines; about 20 factor lines (through CAUSE and VERDICT); PINS; END. Pre-run arms' RAW lines carry the pre-run fields `p n … w … … cd …`, about 170 characters at most, inside the 240-byte line buffer. |

## 11. Open risks for the reviewer

1. **The TIME window rests on derived timing.** It assumes the first transition within about N clocks and
   the 8th rising edge at transition 15. No EF measures t1. If the first transition were falling, t1 would
   move by +N, which is still inside [13N, 16N+64]. A larger error makes every cell RIG FAIL: the failure
   is loud and nothing is misread.
2. **B0's history depends on run order** (A's fifth round, then B0). Between runs the pins get cog 0's
   PINCLEAR (DIRL plus WRPIN #0) and the worker's own reset at step 1 (DIRL, WRPIN #0, OUTL), which matches
   EF-090's `reset_pins`. B0 rounds 2–5 follow B0 itself, as in EF-090. The workers differ from run to run,
   but smart-pin state belongs to the pin, not to the cog. **Round 2:** only B0, the literal EF-090 gate,
   still rests on run order. Every factor arm sets EF-090's state inside its own run (the pre-run) and
   proves it in that round (class PRE), so no factor cell depends on run order.
3. **The pre-load's effect is inferred** from SD:4656 (writes in reset flow to the shifter) and SD:3856
   (state outlives reset). R measures it, and W1'S PLACE reads STALE only when R agrees. Round 2: only B,
   BS and R use the pre-load.
4. **The rate cells compare against AH/BH at N = 100,** not against A/B0. Only N from 10 to 1000 is
   tested. The pre-run is at N = 100 in every rate cell; a pre-run at the cell's own N is not tested.
5. **Only gaps with no clock running are tested.** The streaming case (clock started, then W2) is not.
6. **C1/C2 pass at a rate only on exact reception in every round.** A marginal sampler at N = 10 would make
   that rate RIG FAIL, not misread.
7. **The arm-table and verdict code have not been executed.** Only the compile and the listing (worker
   words, trap fill, addresses) were checked.
8. **Retired in round 2.** In round 1, gBS made the factor readings conditional on BS losing W1, so both
   **H-HIST** (B and BS kept: a pin with a reset-time WYPIN since it last ran keeps W1) and **H-PRE** (BS kept: the earlier word
   decides) left F2–F4 unanswered. The factor arms now start from the pre-run. Their premise gBH (BH lost)
   is in B0's state under both hypotheses, so neither can withhold F2–F4 (§13).
9. **New in round 2: the pre-run must reproduce EF-090's arm A in every round.** A round in which it does
   not send `$A5,$3C` is class PRE, a RIG FAIL for that arm. Because gEf already requires A to read K, a
   PRE round would mean the in-worker pre-run differs from a whole run of A, which is loud.
   - BH reproduces B0's state only if the pin state left by a run in the same worker, followed by a reset,
     equals the state left by a run in a stopped worker followed by PINCLEAR. Both are DIRL plus WRPIN #0
     on the pin. gBH checks kept/lost, and a different lost class is printed on the GATE line.

## 12. Round-1 changes (review `pf-review-1.md`)

Each finding was checked against the round-0 code before anything was changed. The review's S-numbers refer
to the round-0 file. Backups were made with `engineering/tools/backup-file.sh` before editing:
`.backups/…/test-evidence-trust-pf-sync-tx-first-word.spin2.20261112-232633` and
`.backups/…/pf-design.md.20261112-232634`.

### B1 (BLOCKING): accepted

**Checked.** The round-0 code reaches `VERDICT: NONE` only as follows:
- ORDER "does not decide" needs BP kept, with BN not lost (a lost BN gives NOT SEPARABLE).
- GAP "does not decide" with BN kept needs the ladder all kept, so BS is kept.
- HISTORY "does not decide" needs B lost.

So NONE printed exactly when B (pre-load `$3C`) lost W1 and BS (pre-load `$C6`) kept it. That is a
one-factor flip, and the VERDICT line still said "nothing flips". The HISTORY-DECIDES branch with BS kept
also read ORDER, GAP and RATE where there was no loss to decompose. The finding is right.

**Changed:**
- **New premise gBS: BS reads lost** (L3C, LM or L00). BS is now gated by gRate + gEf, like AS, so it does
  not rest on itself (`agate`). The flag is TRUE at line 701 and FALSE at 653 and 703, and a `GATE LOSS`
  line prints it.
- When gBS is FALSE, ORDER, GAP and RATE are NO READING, and one line says "no loss to decompose". HISTORY,
  PRE-LOAD WORD, W1'S PLACE and RESET-ONLY still print.
- **New registered reading, PRE-LOAD WORD** (`pwline`): B against BS. It reads DECIDES when kept/lost
  differ, and VERDICT names it.
- The new hypothesis **H-PRE** is in §7.
- **NONE is no longer a reading.** With gBS TRUE, ORDER "does not decide" needs BN read and kept. The
  ladder then has BS lost and BN kept, so GAP is DECIDES, or OTHER if the ladder is not monotone. So
  "all five read, none decides" cannot occur. The code keeps a `VERDICT: OTHER` guard for that record and
  registers no NONE.

**Hand-trace of the new premise, both ways:**
- **gBS TRUE.**
  - BS rounds are all `$C6 $3C`, so LM. agate(BS) = gRate[2] and gEf = TRUE, so ST_READ LM, and gBS is TRUE.
  - The factors run as in §9 (stale record): `DECIDES: ORDER (…; ORDER GAP RATE read on pre-loaded pins)`.
- **gBS FALSE, the round-0 false-NONE record.**
  - BS is `$A5 $3C` ×5, so K and gBS is FALSE.
  - B `$3C $3C` is L3C and B0 is L3C, so HISTORY: kl(B) = 0, "does not decide".
  - PRE-LOAD WORD: vb = 0 and vs = 1, so DECIDES.
  - The "no loss to decompose" line prints, and ord = g = rt = F_NR. W1'S PLACE: "KEPT WITH PRE $C6".
  - `CAUSE: ORDER NO READING | GAP NO READING | RATE NO READING | HISTORY does not decide | PRE-LOAD WORD
    DECIDES`.
  - `VERDICT: INCOMPLETE - deciding: PRE-LOAD-WORD; OTHER: none; NOT SEPARABLE: none; not read: ORDER GAP
    RATE (ORDER GAP RATE on pre-loaded pins)`. In round 0 this record printed NONE.
- **gBS FALSE, the review's HISTORY branch.**
  - B K, B0 L3C and BS K give gBS FALSE.
  - HISTORY DECIDES. PRE-LOAD WORD: B and BS both kept, so it does not decide.
  - `VERDICT: INCOMPLETE - deciding: HISTORY; …; not read: ORDER GAP RATE`. Round 0 printed "DECIDES:
    HISTORY (the others do not)".
- **gBS FALSE through a non-result.**
  - BS rounds K, K, K, LM, LM give ST_MIX. The READ line shows `K 3 LM 2 -> NO READING (rounds disagree)`.
  - gBS is FALSE. PRE-LOAD WORD: vs = F_NR, so NO READING.
  - `INCOMPLETE - deciding: none; …; not read: ORDER GAP RATE PRE-LOAD-WORD` (plus HISTORY if B is
    unread).

### S1: accepted

**Checked.** In round 0, `vn < 0` (BN MIX, HUNG or OTHER) skipped the NOT SEPARABLE test, and BP alone gave
DECIDES or "does not decide". The finding is right.

**Changed.** ORDER now reads only when BN is read:
- BN OTHER gives NOT SEPARABLE ("BN read OTHER, so the DIRH check cannot pass").
- BN not read gives NO READING ("BN check not read").
- BP and BN both read and differ gives NOT SEPARABLE, as before.

**Traced:**
- BP lost with BN MIX gives "NO READING (BN check not read)". Round 0 gave DECIDES.
- BP kept with BN `$5A $3C` (OTHER) gives NOT SEPARABLE.
- BP lost with BN lost gives DECIDES, unchanged.

### S2: accepted

**Checked.** The round-0 DECIDES line said "the others do not, in the tested range" with no scope, and the
NOTE followed on a separate line, only when HISTORY did not hold. ORDER, GAP and RATE are always measured on
pins pre-loaded with `$C6`, so the scope belongs on the verdict line in every case.

**Changed.**
- The DECIDES line ends "(the others do not, in the tested range; ORDER GAP RATE read on pre-loaded pins)".
- The INCOMPLETE line ends "(ORDER GAP RATE on pre-loaded pins)".
- The separate NOTE line is removed.

### S3: accepted

**Checked.** In round 0, `ord = F_NS` and `g`/`rt = F_OTH` are negative, so they printed under "not read".
The finding is right.

**Changed.** INCOMPLETE now prints `deciding: …; OTHER: …; NOT SEPARABLE: …; not read: …`, each list
written by `vlist(…, want, TRUE)`, with " none" for an empty list. The traces are in §9 (DIRH check) and
above.

### Notes from the review, also acted on

- **W1'S PLACE header** (check 1): the header now registers the two NO READING cases the code prints (BS
  not read; BS LM with R not read) and the final OTHER.
- **JMPREL** (check 7): §4 is corrected. The one computed branch is bounded.
- **Floating P5 during the pre-load** (check 8): the pre-load now starts with `DRVL #PIN_CLK`. P5 is a
  plain driven-low pin while TX is written in reset, and the reset that follows clears DIR, WRPIN and
  OUT. In the listing, `$FD64_0A58` = `DRVL #5` sits at cog `$00D` (hub `$604`), after the `if_z jmp #w_np` skip, so B0
  is unaffected.
- **Not changed** (accepted as notes): the ladder's W1→first-edge co-variation (check 5), the RATE
  d0 scaling (check 5) and the base-period phase (check 5). Each is visible in the raw t1 and needs no
  code change.

**Build after round 1:** `pnut-ts -d` v1.55.12, exit 0; 23,234 bytes, sha256
`b280e70bb868f3a0e526b47786f113688dd9f4cca2d669f23621ce6f1d4b1f23`, the same for the in-place build and the
scratch `-l` build.
- Listing: `w_ent` is at hub `$5D0` (long-aligned), and the image ends at `$1F8` (`W_END` hub `$DB0`).
- The trap fill is `$FD80_0080`, which is `jmp #\$080` = `w_halt`; it moved by one long with the DRVL.
- `if_z jmp` lands on `w_np` (`$013`).
- DEBUG data: 8 bytes.

## 13. Round-2 changes (review `pf-review-2.md`, arbiter decision on R2-S1)

Both findings were checked against the round-1 code and design before anything was changed. Backups were
made with `engineering/tools/backup-file.sh`:
`.backups/…/test-evidence-trust-pf-sync-tx-first-word.spin2.20261112-233910` and
`.backups/…/pf-design.md.20261112-233911`.

### R2-S1: accepted; built as option (b)

**Checked.** In round 1, every factor arm used the `$C6` pre-load.
- Under **H-HIST**, a pin that has had a reset-time WYPIN since it last ran keeps W1 (wording corrected in
  round 3). B and BS are both in that
  state, so both are kept, gBS fails, and ORDER, GAP and RATE print NO READING.
- Under **H-PRE**, BS (`$C6`) is kept, so the same thing happens.

Two of the rig's own named hypotheses therefore left F2–F4 unanswered. The finding is right.

**Choice: (b).** Every factor arm starts from a pre-run. The pre-load is kept only on B (`$3C`), BS and R
(`$C6`).

*Why (b), not (a).* The arbiter's test was that every factor pair differs in exactly one thing.
- Under (b), both arms of every factor pair start from the same pre-run and differ only in their own
  factor:
  - ORDER: BP vs AH, the leading DIRH.
  - Ladder: BH, BN, BG1, BG2, BG3, the W1→W2 interval.
  - BD vs BH, the DIRH→W1 delay.
  - AGP and AGQ vs AH, the primed gap.
  - RATE: AH@N vs AH and BH@N vs BH, the arm's clock run only, since the pre-run is always at N = 100.
- Each state comparison also differs in one thing:
  - HISTORY: B vs BH, pre-load vs pre-run, with the same sequence and the same last word `$3C`.
  - PRE-LOAD WORD: B vs BS, `$3C` vs `$C6`.
- Option (a) puts a pre-run in front of selected deciding cells and leaves their bases pre-loaded. A pair
  such as "pre-run BN vs pre-loaded BS" then differs in two things, the interval and the starting state.
- Making (a) one-factor needs a pre-run base for every deciding cell, which is (b)'s arm set plus redundant
  pre-loaded copies whose readings are still conditional. (b) does it with one fewer arm in total.
- (b) also removes run order from every factor cell (review N1). Only B0, the literal EF-090 gate, still
  follows A.

**Changed in the program:**
- **Worker.** A new pre-run branch (`w_pr`, taken when `pre = PRUN`):
  - clock and RX set up at N = 100 (`w_cr`);
  - TX WRPIN, WXPIN `%0_00111`, then WYPIN `#$A5` in reset, then DIRH, then WYPIN `#$3C`;
  - `w_col`, 32 transitions, 2 words, the same code as the arm's own run;
  - the word count, both words and clock-done copied into four new data longs (`D_PN`, `D_P1`, `D_P2`,
    `D_PCD`; ND 7 → 11);
  - then `w_reset`.

  The clock/RX set-up and the collection loop became the subroutines `w_cr` and `w_col`, called by both the
  pre-run and the arm. From the arm's last TX write to its clock WYPIN, the instructions are the same in
  every arm (JMP, MOV, MOV, CALL, GETCT, WYPIN).
- **Arm table.**
  - AS becomes **AH** (A after the pre-run). **BH** is new (B after the pre-run).
  - BS stays, with pre-load `$C6`, for PRE-LOAD WORD and W1'S PLACE.
  - BP, BN, BG1-3, BD, AGP, AGQ, AA and AAG start from the pre-run.
  - The rate groups are C1, C2, AH and BH.
  - C1/C2 and A now have no pre-load (start "none"), so the pre-load sits only on B, BS and R, as the
    arbiter asked.
  - There are 35 arms (+1).
  - `pins_ok` checks each row's start against its role (`xpre`).
- **New round class PRE** (RIG FAIL): a pre-run arm whose pre-run did not receive exactly `$A5,$3C` with
  its clock run complete.
- **Gates.** gPre and gBS are retired.
  - **gAH**: AH kept. TRUE at line 730; FALSE at 693 and 732.
  - **gBH**: BH lost. TRUE at 742; FALSE at 694 and 744. It is gated by gRate + gEf, not by itself.
  - Either one FALSE makes ORDER, GAP and RATE NO READING with a reason line; it no longer stops the
    verdict.
- **HISTORY** is now B against BH, both in-run. **PRE-LOAD WORD** is unchanged (B vs BS).
- **VERDICT scope** now reads "ORDER GAP RATE read after a pre-run of arm A, EF-090's state".

**What the factor arms read in both states (registered).**
- The factor arms have one starting state, the pre-run. They read the same under H-HIST and under H-PRE:
  whatever the order, gap and rate truth is.
- The pre-load arms carry the state question:
  - H-HIST: B kept, BS kept, so HISTORY DECIDES and PRE-LOAD WORD does not.
  - H-PRE: B lost, BS kept, so PRE-LOAD WORD DECIDES and HISTORY does not.
  - Neither: both do not decide.
- See the round-2 §7 table.

**Hand-trace 1: H-HIST, with H-ORD/stale as the factor truth.**
- Controls:
  - C1, C2 EXACT ×5 at every N, so gRate is TRUE.
  - A K and B0 L3C, so gEf is TRUE.
- Pre-run rounds in every factor arm: `p n 2 w $A5 $3C cd 1`, so the PRE check passes.
- Premises and factor arms:
  - AH K, so gAH is TRUE (line 730). BH `$3C $3C`, so L3C and gBH is TRUE (742).
  - BP, BN, BG1-3 and BD are L3C (stale `$3C` after the pre-run). AGP and AGQ are K.
  - AH@N K; BH@N L3C.
- Pre-load arms (H-HIST): B `$A5 $3C`, so K; BS `$A5 $3C`, so K. R reads anything.
- Factors:
  - `hline`: vb = 1, vh = 0, so HISTORY DECIDES.
  - `pwline`: vb = 1, vs = 1, so PRE-LOAD WORD does not decide.
  - Since gAH and gBH are both TRUE, the factors run:
    - ORDER: vo = 0, vn = 0, so DECIDES.
    - Ladder [0,0,0,0,0]: does not decide. BD/BH 0/0: does not. AGP and AGQ are 1: does not. So GAP does
      not decide.
    - RATE: AH@N 1 = 1, BH@N 0 = 0, so it does not decide.
  - W1'S PLACE: BS K, so "KEPT WITH PRE $C6".
- Output:
  - `CAUSE: ORDER DECIDES | GAP does not decide | RATE does not decide | HISTORY DECIDES | PRE-LOAD WORD does
    not decide`.
  - All five ≥ 0 and two are DECIDES, so `VERDICT: DECIDES: ORDER HISTORY (the others do not, in the tested
    range; ORDER GAP RATE read after a pre-run of arm A, EF-090's state)`.
- In round 1 this record printed `INCOMPLETE … not read: ORDER GAP RATE`.

**Hand-trace 2: H-PRE, with H-GAP T ≤ 4 as the factor truth.**
- Controls and pre-runs as in trace 1.
- Premises and factor arms:
  - AH K, so gAH is TRUE. BH L3C, so gBH is TRUE.
  - BN and BP K; BG1-3 K; BD L3C; AGP and AGQ K. AH@N K; BH@N L3C.
- Pre-load arms (H-PRE): B `$3C $3C`, so L3C (lost, `$3C` held). BS `$A5 $3C`, so K (the `$C6` held keeps
  W1).
- Factors:
  - `hline`: vb = 0, vh = 0 and the classes are equal, so HISTORY does not decide.
  - `pwline`: vb = 0, vs = 1, so PRE-LOAD WORD DECIDES.
  - ORDER: vo = 1 and vn = 1 (read, equal), so it does not decide.
  - Ladder [0,1,1,1,1]: monotone with fk = 1, so `DECIDES: lost at 2, kept from 4 clocks`. GAP DECIDES.
  - RATE does not decide.
  - W1'S PLACE: BS K, so "KEPT WITH PRE $C6".
- Output:
  - `CAUSE: ORDER does not decide | GAP DECIDES | RATE does not decide | HISTORY does not decide | PRE-LOAD
    WORD DECIDES`.
  - `VERDICT: DECIDES: GAP PRE-LOAD-WORD (…; ORDER GAP RATE read after a pre-run of arm A, EF-090's state)`.
- In round 1 this record failed gBS and printed `INCOMPLETE … not read: ORDER GAP RATE`.

**Hand-trace 3: the new PRE class.**
- BG2 round 3 has `p n 1 w $A5 none cd 1`: the pre-run's second word timed out, so `rclass` returns C_PRE.
- BG2 is then ST_RIG, and its READ line shows `K 4 PRE 1 -> RIG FAIL (a round's pre-run, clock, word count
  or word timing was off)`.
- The ladder is [0,1,1,NR,1]: nk = 3 and nl = 1, so "DECIDES (seen …)". The verdict is INCOMPLETE only if
  some factor is unread; here GAP still DECIDES.

**Hand-trace 4: gBH both ways.**
- BH L3C ×5 gives gBH TRUE (742), and the factors run as above.
- BH K ×5 gives gBH FALSE (744). The line "ORDER, GAP, RATE (F2-F4): NO READING - after the pre-run BH did not
  lose W1; no loss to decompose" prints, and ord = g = rt = F_NR.
  - HISTORY (round 2 code): B vs BH, both K, so it "does not decide". That was wrong; the round-3 correction
    is in §14. PRE-LOAD WORD reads normally.
  - VERDICT: `INCOMPLETE - deciding: …; not read: ORDER GAP RATE`.
  - No hypothesis in §7 predicts this, because BH is in B0's state and B0 is L3C by gEf. It would mean the
    in-worker pre-run differs from a run in a stopped worker (risk 9).

**NONE still unreachable.** The §12 argument holds with BH in place of BS:
- ORDER "does not decide" needs BN read and kept.
- gBH means BH is lost.
- The ladder (BH, BN, …) therefore flips, so GAP is DECIDES or OTHER.

The `VERDICT: OTHER` guard is unchanged.

### R2-S2: accepted

**Checked.** Round-1 §7 gave BS under H-HIST as "as H-ORD" (lost) while giving B as kept. H-HIST puts B and BS
in the same state, so BS must be kept too. The finding is right.

**Changed.**
- §7 is rebuilt for round 2. H-HIST gives B and BS **kept**. H-PRE gives B lost and BS kept.
- Both columns give the factor arms "per the factor truth", and AH kept, BH L3C.
- "Printed" for each names the deciding state reading and "ORDER, GAP, RATE read".
- Risk 8 is retired. It now names both hypotheses that reached the old no-answer branch and why neither can
  now. Risk 9 is new (the pre-run must reproduce A).

### Review notes

- **N1** (B0 rests on run order): reduced to B0 alone; risk 2 is updated.
- **N2** (HISTORY and PRE-LOAD WORD both read from the one odd arm, B): this still holds when B is the odd
  arm. For example, B kept with BH and BS lost gives both DECIDES. They are two true one-factor comparisons
  of one observation, and the analysis must report them as one finding: B's pre-load state.
- **N3** (`VERDICT: OTHER` guard unreachable): kept.

### Build after round 2

- `pnut-ts -d` v1.55.12, exit 0; **23,662 bytes** (round 1: 23,234), sha256
  `95565db07768baa62d6abbb81bc1fb970376436d8c77438b869a4daa3ce5566e`. The in-place build and the scratch
  `-l` build are identical.
- Listing:
  - `w_ent` is at hub `$5F8`; the image ends at `$1F8` (`W_END` hub `$DD8`).
  - `if_z jmp` lands on `w_np` `$029` and `w_pr` `$01A`.
  - The pre-run words are `mov w_cn,#100`, `wypin #$A5,#4`, `dirh #4`, `wypin #$3C,#4`, `mov w_trn,#32`,
    `mov w_nexp,#2`, `call #w_col`, then four MOVs into `o_pn..o_pcd` (`$0DB..$0DE`).
  - `w_run` is `mov w_trn,h_tr`, `mov w_nexp,h_exp`, `call #w_col`, `call #w_reset`, `setq #10`, then two
    WRLONGs.
  - The trap fill `$0DF..$1F7` = `$FD80_0075` = `jmp #\$075` = `w_halt`.
  - DEBUG data is 8 bytes. VAR is 8,776 bytes (the record table grew from 7 to 11 longs per run).
- Run time: about +2 ms of pin activity (105 pre-runs of about 20 µs each); still about 1 s overall.
- Output: about +7 lines (one more arm: ARM +1, RAW +5, READ +1), about 277 in all.
- Hang margin: the worst case with every wait timing out in both the pre-run and the arm is about 16.5 ms,
  under the 20 ms limit.

## 14. Round-3 changes (review `pf-review-3.md`)

Both findings were checked against the round-2 code first. Backups: `.backups/…spin2.20261112-235408` and
`.backups/…pf-design.md.20261112-235409`. Only cog 0's `hline`, one comment and the header text changed; the
worker image is identical (`W_ENT` hub `$5F8`, `w_halt` `$075`, `W_END` `$DD8`).

**R3-S1: accepted.**
- **Checked.** `factors` called `hline()` before, and regardless of, the gAH/gBH test, and HISTORY rests on BH
  being in B0's state. With gBH FALSE, BH is shown not to be in that state:
  - B kept read "does not decide";
  - B lost read "DECIDES", with its meaning inverted.
- **Changed.** `hline` now returns F_NR when gBH is FALSE. It prints "NO READING (BH did not reproduce B0;
  GATE PRE-RUN LOSS above)", then a second line, "HISTORY observation: B0 lost, BH <class|not read> - the
  in-worker pre-run differs from a run in a stopped worker". The two lines are separate so that neither
  exceeds the 240-byte buffer. This is registered in the header (HISTORY and gBH), §6 and §8.
- **Hand-trace 4, re-run.** BH K ×5 gives gBH FALSE (line 751), and ORDER, GAP and RATE print the gBH reason
  line.
  - **B K:** HISTORY prints `B kept, BH kept -> NO READING (BH did not reproduce B0 …)` and the observation
    `B0 lost, BH K`. PRE-LOAD WORD reads as B and BS read. `CAUSE: … | HISTORY NO READING | …` and `VERDICT:
    INCOMPLETE - deciding: <PRE-LOAD-WORD or none>; OTHER: none; NOT SEPARABLE: none; not read: ORDER GAP RATE
    HISTORY`. Round 2 printed "HISTORY does not decide".
  - **B lost (L3C):** HISTORY prints `B lost, BH kept -> NO READING …` plus the same observation; it no longer
    reads DECIDES. HISTORY is listed under "not read". Round 2 printed "deciding: HISTORY", with the meaning
    inverted.
  - **BH unread (MIX):** gBH FALSE, the same NO READING, and the observation `BH not read`.
- **Unchanged when gBH is TRUE.** Hand-traces 1 and 2 (§13) give the same HISTORY values, DECIDES and does not
  decide respectively.

**R3-S2: accepted.**
- **Checked.** Every arm runs WRPIN on TX at `w_np` before its sequence, so no arm has "run since its
  reconfiguration". B and BH differ in this: B has had a reset-time WYPIN since the pin last ran; BH, like B0,
  has run since its last reset-time WYPIN.
- **Changed.** That wording is now in:
  - the HISTORY print, with the label "B: reset-time WYPIN since last run; BH: run since last reset-time WYPIN"
    and DECIDES text "a reset-time WYPIN since the pin last ran, vs a run since it, flips the first word";
  - the `hline` comment and the `factors` comment;
  - the header (the PRE-RUN and PRE-LOAD start states, and HISTORY);
  - §6 HISTORY, §7 H-HIST, and the H-HIST sentence in §13.

**Build after round 3:** `pnut-ts -d` v1.55.12, exit 0; **23,926 bytes** (round 2: 23,662), sha256
`a1e88a2ae4c0f20371334b11686e3acccba4ab457bc4b8aebb878a4ced475e6b`. The in-place and scratch `-l` builds are
identical. DEBUG data is 8 bytes. Run time is unchanged. Output adds one line, the observation, only when gBH
is FALSE.
