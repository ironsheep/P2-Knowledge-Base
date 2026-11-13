# P-F — second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `debug_261113-102916.log` (L = line; git-ignored), program
`test-evidence-trust-pf-sync-tx-first-word.spin2` (S = line, commit 927c1f54, unmodified in the
working tree). Design `pf-design.md` (D§ = section) and its three reviews. Second reader: re-derived
from the RAW rows, then ruled on the first reader's draft `pf-analysis.md`.

**Order kept.** Part A below was written from the program, the design, EF-090, VO-J-081, the Silicon
Doc lines the rig cites, and the raw log, before I opened `pf-analysis.md`. Part B was written after.

Scripts (in `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pf2/`,
run `python3 -I <script> <log>`; nothing from `pf1/` was used):
- `rederive.py`: parses the ARM and RAW lines only, checks them against the arm table typed from
  S:1553-1587, re-implements the round classes (S:562-611), arm status (S:632-662), gates
  (S:695-760), factors (S:787-920) and verdict independently, then lists the program's printed lines
  beside the result and diffs every READ line against its own class.
- `t1phase.py`: t1 against the clock pin's base-period phase (A5).

SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`.

---

## Part A — re-derived from the raw log

### A0. Gates (before any reading)

| Gate | Check | Result |
|---|---|---|
| Binary identity | L14 `Size: 23926 bytes`; the container `.bin` is 23,926 bytes, `sha256sum` = `a1e88a2a…ed475e6b`, the hash D§14 records for the round-3 build (the arbiter confirmed the rebuild) | pass |
| Run complete | L297 VERDICT, L298 PINS, L299 `=== END ===`, L300 `<END_SESSION>` | pass |
| Row count | `rederive.py`: 35 ARM lines in table order, each matching S:1553-1587 (N, pre, gap, tr, X); 175 RAW lines, 5 per arm | pass |
| No HUNG run | no `HUNG <arm>` line (the only "HUNG" text is the legend at L24) | pass |
| Pre-runs | 100 pre-run rounds (20 arms x 5), every one `p n $02 w $A5 $3C cd $01`; no non-pre-run arm carries `p` fields | pass |
| CLK / RX | `cd $01` and `x $00` in 175/175; `n` = words expected in 175/175 | pass |
| TIME | every t1 inside [13N, 16N+64] and every t2-t1 inside 16N +- (N+32), all five N (table in A5) | pass |
| gRate[N], N = 10, 30, 100, 300, 1000 | C1@N and C2@N EXACT 5/5 each (L27-37, L141-151, L165-175, L189-199, L213-223) | TRUE x 5 (= L236-240) |
| gEf | A `$A5 $3C` 5/5 = K (L39-43); B0 `$3C $3C` 5/5 = L3C (L45-49) | TRUE (= L241) |
| gAH | AH K 5/5 (L69-73) | TRUE (= L242) |
| gBH | BH L3C 5/5 (L75-79) | TRUE (= L243) |

Every round of every arm is identical to the other four rounds of that arm (one distinct `n w x cd t`
tuple per arm). So no arm is MIX, and "5/5" below is every arm's tally.

### A1. Arm readings (own classes)

`rederive.py` gives these, and they match all 35 READ lines (L244-278) with no difference:

| Start state | Arm (sequence) | Words | Class |
|---|---|---|---|
| none | C1, C2 (start-stop), all five N | `$A5` / `$3C` | EXACT |
| none | A (W1 in reset, DIRH, W2) | `$A5 $3C` | K |
| none, after A | B0 (DIRH, W1, W2) | `$3C $3C` | L3C |
| pre-load `$3C` | B (DIRH, W1, W2) | `$3C $3C` | L3C |
| pre-load `$C6` | BS (DIRH, W1, W2) | `$C6 $3C` | LM |
| pre-load `$C6` | R (DIRH, no write) | `$C6 $C6` | RMM |
| pre-run | AH (A's sequence), N = 10, 30, 100, 300, 1000 | `$A5 $3C` | K |
| pre-run | BH (B's sequence), N = 10, 30, 100, 300, 1000 | `$3C $3C` | L3C |
| pre-run | BP, BN, BG1, BG2, BG3, BD | `$3C $3C` | L3C |
| pre-run | AGP, AGQ | `$A5 $3C` | K |
| pre-run | AA, AAG (both words in reset, then DIRH) | `$3C $3C` | L3C |

### A2. Factors and verdict (own)

| Reading | Inputs | Own value | Printed |
|---|---|---|---|
| HISTORY | B lost, BH lost (L3C, L3C) | does not decide | L280, same |
| PRE-LOAD WORD | B lost, BS lost; classes L3C vs LM | does not decide, replacement word differs | L281, same |
| ORDER | BP lost, BN lost (BN read, agrees with BP), AH kept | DECIDES | L282, same |
| GAP ladder | 2 / 4 / 34 / 4004 / 100004 all lost | does not decide | L283, same |
| GAP DIRH->W1 | BD lost vs BH lost | does not decide | L284, same |
| GAP primed | AGP kept, AGQ kept | does not decide (both) | L285, L286, same |
| GAP (F2) | all four parts | does not decide | L287, same |
| RATE (F4) | AH@N kept and BH@N lost at every N, = AH, BH; same classes (K, L3C) | does not decide | L288-292, same |
| W1'S PLACE | BS LM, R RMM | STALE | L293, same |
| RESET-ONLY | AA L3C, AAG L3C | the later write in reset replaces the first | L294, L295, same |
| VERDICT | five read, one decides | `DECIDES: ORDER` | L297, same |

**The pre-registered verdict and my re-derivation agree:** `VERDICT: DECIDES: ORDER (the others do
not, in the tested range; ORDER GAP RATE read after a pre-run of arm A, EF-090's state)`. The §1.5.3
condition for an EF entry is met.

Against the design's hypothesis table (D§7), the record equals the **H-ORD/stale** column cell for
cell: AH kept, BH L3C, BP/BN lost, BG1-3 lost, BD lost, AGP/AGQ kept, every rate as N = 100, B L3C,
BS LM, R RMM, AA/AAG L3C. It excludes the other columns *as the design defined them*:
- H-ORD/W2-first predicted BS L3C; BS is LM.
- H-GAP (T up to 34) predicted BN/BP or BG1 kept. The ladder is lost to 100,004 clocks, so no
  threshold T up to 100,004 exists while no clock runs.
- H-RATE: no cell flips for N from 10 to 1000.
- H-HIST predicted B and BS kept; both lost.
- H-PRE predicted BS kept; it is lost.

### A3. What the ORDER reading establishes, and its scope

- Within the tested domain, **W1 was sent first exactly when it was written while TX was in reset**
  (A, AH at all five N, AGP, AGQ). It was not sent in either word slot whenever it was written after
  the DIRH (B0, B, BS, BH at all five N, BP, BN, BG1-3, BD).
- The domain: TX P4 `%11100` continuous, 8 bits, LSB first, B not inverted. The clock runs only
  after the last TX write; no clock runs during any gap. W1->W2 from 2 to 100,004 clocks, DIRH->W1 2
  or 4,004 clocks, primed gaps 4,006 clocks on either side of the DIRH. N = 10, 30, 100, 300, 1000
  clocks per transition at a 200 MHz system clock. Start states: the pre-run (arm A at N = 100), a
  reset-time pre-load (`$3C`, `$C6`), and B0's state after A.
- BP against BN (both lost) shows that the second DIRH in BP did nothing, so ORDER is BP's leading
  DIRH alone (D§3.4).
- **What "lost" means here.** W1 is in neither of the two slots that the 32-transition run clocks.
  In BS, slot 2 is W2, not W1. A buffer that kept W1 in order would put W1 ahead of W2, so W1 was
  replaced, not queued. A third slot is never clocked: the clock stops at 32 transitions. The
  `extra` check (WAITX 4N, then TESTP RX, S:1761-1765) runs with no clock edges, so it cannot see a
  pending word. The single-stage-buffer replacement (SD:4656) fits the data. It is not shown beyond
  two slots.
- **Not tested.** A single WYPIN after DIRH with no second write (would W1 then go out in slot 2?).
  A gap with the clock running. Start-stop mode with a reset-time write. Other word lengths. MSB-first
  data. Inverted B. Other system clocks. Pre-runs at any N other than 100. Other pins or boards.
  Support is one load, 5 rounds per arm, all identical. Per §1.5.5 that shows stability under one
  condition, not more coverage.

### A4. W1'S PLACE (STALE): over exactly what sequence the held word is shown to survive

The rig's reading at L293 is "the word the pin held before the reconfiguration is sent first, W2
after it". The data behind it are BS `$C6 $3C` and R `$C6 $C6`. The pre-load path, traced from
S:1606-1620, S:1639-1643, S:1664-1666, S:1707 and S:1722-1729, is:

1. `w_reset`: TX, CLK and RX get DIRL, WRPIN #0 and OUTL, then WAITX 100. **TX's DIR goes low here,
   before the marker is written.**
2. DRVL P5 (TX's B input driven low). TX: WRPIN `CFG_TX`, WXPIN `%0_00111`, **WYPIN `$C6` with DIR
   low**, WAITX 100.
3. `w_reset` again: **DIRL on TX, which is already low, so it is not a reset edge**; WRPIN #0 on all
   three (TX's mode is cleared); OUTL; WAITX 100.
4. `w_cr`: CLK and RX are configured and released (no clock edge).
5. TX: WRPIN `CFG_TX` (the same mode again), WXPIN `%0_00111`.
6. DIRH on TX, then WYPIN W1, then WYPIN W2 (BS); or DIRH alone (R).

TX's DIR is low without a break from step 1 to step 6. The `$C6` was therefore written during the
same reset that ends at the arm's DIRH. What the marker is **shown** to survive is:
- `WRPIN #0` on TX (its smart mode cleared to off);
- a second `WRPIN` of the same mode, plus `WXPIN`;
- about 370 clocks (about 1.9 us at 200 MHz). This is my count of the instructions in steps 2-5 at
  2 clocks each, 4 per branch, and 2+D per WAITX. It is an estimate, not a measurement.

The marker is then sent first, ahead of W2, and it is sent in both slots when nothing is written
after DIRH (R).

What the marker is **not shown** to survive:
- **A DIR high-to-low transition after the pin has run.** BH, B0 and B also start with the held word
  in slot 1. In all three that word is `$3C` = W2, so the receiver cannot tell "the held `$3C`
  survived the DIRL" from "W2 was sent first". (B also has no DIR high-to-low after its pre-load; its
  pre-load is reset-only, like BS's.)
- Cog 0's PINCLEAR and a new worker cog between runs (only `$3C`-valued cases cross that).
- A WRPIN of a different mode, or a longer time.

**A variant the record does not exclude.** Writes after release flow into the shifter (start-stop-like)
*only* when the reset before the release followed a run (BH, B0). They do not when it followed a
reset-time write (BS). Under that variant every pre-run arm still reads L3C, so F2-F4 and the ORDER
verdict are unaffected. But the STALE reading cannot be carried from BS to BH or to EF-090's arm B by
the data. To reach that state the rig would need a pre-run whose last word differs from W2 (for
example, one that sends `$A5,$C6`).

So: STALE is shown for a word written in the **same reset** as the arm's release, carried across
WRPIN #0 and reconfiguration of the same mode. In that case the observation is the documented one
(SD:4650, :4660: the word written during reset is sent at release). The new facts are:
- the word is not cleared by WRPIN #0 and a reconfiguration while DIR stays low (cf. SD:3856, "126
  bits of state data");
- a WYPIN after DIRH does not displace it.

### A5. t1 and the base-period phase (BG1)

`t1phase.py`. The model: the `%00101` base period runs freely from the clock pin's DIRH in `w_cr`
(SD:3991). Transitions start at the next base-period boundary after the clock WYPIN (SD:3993). E is
the count of clocks from that DIRH to the clock WYPIN, read off the listing: 140 + the arm's sequence
length S. The first transition then comes d0 = N - (E mod N) after the WYPIN. The 8th sampled edge is
transition 15, at d0 + 14N. The residual, t1 - (2 + d0 + 14N), holds pin and RX latency plus the
quantisation of the 14-clock poll loop (`testp` 2, `if_c jmp` not taken 2, `getct` 2, `sub` 2, `cmp`
2, `if_c jmp` taken 4).

| Arms | N | E mod N | d0 | t1 | residual |
|---|---|---|---|---|---|
| R | 100 | 42 | 58 | 1482 | 22 |
| C1, C2 | 100 | 44 | 56 | 1482 | 24 |
| A, B0, B, BS, AH, BH, AA | 100 | 46 | 54 | 1482 | 26 |
| BP, BN, BG2, BG3, BD, AGP, AGQ, AAG | 100 | 48 | 52 | 1482 | 28 |
| **BG1** | 100 | **78** | **22** | **1454** | 30 |
| C@10 / AH, BH@10 | 10 | 4 / 6 | 6 / 4 | 166 | 18 / 20 |
| C@30 / AH, BH@30 | 30 | 24 / 26 | 6 / 4 | 446 | 18 / 20 |
| C@300 / AH, BH@300 | 300 | 144 / 146 | 156 / 154 | 4380 | 22 / 24 |
| C@1000 / AH, BH@1000 | 1000 | 144 / 146 | 856 / 854 | 14880 | 22 / 24 |

- The residual is 18-30 for all 35 arms at five N from 10 to 1000. That 12-clock spread is less than
  one 14-clock poll period.
- **BG1.** Its WAITX 30 adds 32 clocks, so its E mod 100 is 78 where the other arms sit at 42-48. Its
  first transition therefore comes about 30 clocks sooner after t0. The poll loop catches that as
  -28 (1454 vs 1482).
- **BG2, BG3, BD, AGP, AGQ, AAG.** Their 4,000 and 100,000 extra clocks are whole multiples of 100,
  so they land on BN's phase (48) and read 1482.
- Every t2 - t1 = 16N, give or take 6, BG1 included (1600). The rate is unchanged.
- **BG1's t1 is a phase effect of the free-running base period, not a change in what was sent or
  when the word was framed.** "Consistent with" is the right strength: my instruction counts are
  read off the source, not measured.
- A by-product: the same ~20-clock residual at N = 10 and at N = 1000 shows that the first word is
  framed at transition 15, d0 + 14N, in-run. At 15N the N = 1000 residual would be about +1000. That
  confirms the TIME-window assumption the design listed as its open risk 1 (D§11.1).

### A6. Load conditions

- Load 2 of 5 on 2026-11-13, no power-cycle, after P-E, which used P2-P5. So P4 and P5 had run P-E's
  modes before this load. No reading here depends on that leftover state:
  - The C controls are start-stop, and their word flows through after DIRH (SD:4652).
  - A writes W1 in reset.
  - Every factor arm sets its own state in-run: the pre-run, checked per round by class PRE, or a
    pre-load.
  - B0 follows A.
  - Cog 0 runs PINCLEAR before every run (S:517).
- Whether a P-E word could have survived into C1's first round, as BS's marker survives a WRPIN #0,
  is moot: C1 reads EXACT.

### A7. Verdict of Part A

The program's verdict is correct and re-derived: **ORDER decides; GAP, RATE, HISTORY and PRE-LOAD WORD
do not, in the tested range**. The supportable wordings:

1. **Keep rule (characterization).** In `%11100` continuous mode, W1 is kept exactly when it is
   written in reset, in the tested domain (A3).
2. **Replacement (characterization).** A WYPIN made after DIRH, and followed by a second WYPIN before
   the clock starts, is not sent in either of the two slots. W2 occupies slot 2.
3. **Slot 1 (characterization), narrow.** Slot 1 carries the word written in reset. That includes a
   word written earlier in the same reset and carried across WRPIN #0 and a same-mode
   reconfiguration (BS, R). When the last reset-time write was W2 (AA, AAG), it is W2. Where the pin
   had run and was then reset (BH, B0), slot 1 carried `$3C`. That is the held word or W2, not
   separated.
4. **RESET-ONLY (conformance, agrees with SD:4656).** Of two writes in reset, the later is sent, and
   sent twice when nothing follows.

What none of them may say:
- "survives DIRL";
- "survives a reset" in the sense of a DIR high-to-low after a run;
- anything wider than two word slots for "lost".

---

## Part B — ruling on the first read (`pf-analysis.md`), written after Part A

### B0. Overall

The first read's raw readings agree with Part A cell for cell:
- 35 READ lines, 8 GATE lines, every factor line, CAUSE and VERDICT;
- the TIME table;
- the 100 pre-run rows;
- the hypothesis match (H-ORD/stale in every row).

I found no raw value it misread.

**Verdict: AGREE.** `DECIDES: ORDER` is the pre-registered verdict, and both readers re-derive it.
§1.5.3's condition for writing an EF entry is met.

Where I differ is in what the draft says the STALE arms prove. Three claims follow from that point,
and all three are overstated (B1):
- the "survives DIRL" survival claim;
- the reading of EF-090's arm B as "held `$3C`, then W2";
- the supersession proposal.

The finding candidates carry the same overreach (B5), and the draft misses one served line (B5, item
8).

A sharpening I made after reading the draft, beyond A4. The design's own **H-ORD/W2-first** fits all
35 cells when its proviso "unless a reset-time write has loaded it" is read as *any WYPIN made during
the current DIR-low period*:
- BS and B: the pre-load was written in the same reset, so the stale word goes first. That gives LM
  and L3C.
- R gives RMM.
- AH, AGP and AGQ write in reset, so they read K.
- AA and AAG read L3C.
- BH, B0 and every pre-run B-order arm: nothing is written in the current reset, so W1 and then W2
  flow to the shifter. That gives L3C.

The design (D§7) excluded W2-first only by reading BS's pre-reconfiguration write as not counting.
The draft's §1 bullet "H-ORD/W2-first predicts BS L3C; BS read LM" (and my own A2, which I hedged "as
the design defined them") is true only for that reading. Consequences:
- **ORDER, GAP, RATE: unaffected.** Every variant reads the same on the pre-run arms.
- **"What a post-run reset leaves in the shifter": unanswered.**
- **The discriminator.** A pre-run whose last word is not W2 (A4).

### B1. The STALE reading: is the survival claim shown, and over exactly what sequence?

**Draft §1.2 and §2.5** say the `$C6` "survives DIRL + WRPIN #0 and reconfiguration".

**Ruling: the survival is shown over WRPIN #0 and a same-mode WRPIN/WXPIN, with TX's DIR low without
a break. It is not shown over a DIRL.** The trace is in A4:
- `w_reset` drove TX's DIR low *before* the pre-load (S:1606).
- The pre-load writes `$C6` with DIR low (S:1615-1617).
- The second `w_reset`'s `dirl #PIN_TX` (S:1784) acts on a pin already low, so it is not a reset edge
  on TX.
- Nothing raises TX's DIR until the arm's `dirh` (S:1664, :1707).

So `$C6` was written during the very reset that the arm's DIRH ends. SD:4660 says that word is the one
sent ("the output will reflect the LSB of the output word written by any WYPIN during reset"). The new
facts are two:
- **WRPIN #0 and the re-configuration within that reset do not clear the word.** SD:3856 speaks of
  "126 bits of state data" but says nothing on this.
- **WYPINs after DIRH do not displace it.**

The draft's own §2.5 lists the steps correctly ("`w_reset` (`S:1784-1794`): DIRL, WRPIN #0 and OUTL on
all three pins"). It does not note that the DIRL was a no-op on TX.

Not shown, and needed before any served line says "survives PINCLEAR" or "a word left from the pin's
earlier use":
- a DIR high-to-low after the pin has run, with a held word distinguishable from W2;
- a PINCLEAR on a running transmitter;
- a stop of the cog and a start of a new one between the write and the release.

**"EF-090's `$3C, $3C` is 'held `$3C` (arm A's last word), then W2'"** (draft §1.2, §6). **Disagree:**
not separated. In EF-090's arrangement, and in BH and B0 here, the held word equals W2. The W2-first
variant above gives the same `$3C, $3C`. Correct wording: "EF-090's `$3C, $3C` is reproduced (B0). Its
first `$3C` is either the pin's previous word or W2. This run does not separate them."

**"So the word held before the DIRH survives …; the buffer then holds the last word written"** (§1.2,
§1.3). The second half is a model inference (SD:4656), not an observation. The §1.3 summary ("word 1
= the last word written with WYPIN before the DIRH") does fit all 35 arms, and the draft labels it an
inference, which is correct. The other summary fits all 35 arms as well: "word 1 = the last word
written in the current reset, else W2". I accept §1.3 only with that alternative stated beside it.

**"It is not a race: no tested delay let a post-DIRH word reach the shifter"** (§1.1). Keep the first
half. Reword the second: "no tested delay let a post-DIRH W1 be sent". "Reach the shifter" is
mechanism, and the W2-first variant has post-DIRH writes reaching the shifter.

### B2. The BG1 t1 phase explanation (draft §3.2)

**Agree, with one gap closed.** The sequence lengths (C 4, R 2, A/B/AA 6, BP/BN 8, BG1 38, the long
arms 4,008 / 100,008), the 14-clock poll loop, and the two-step 28-clock move all match my A5.

The draft's step 2 ("BG1's WYPIN lands 30 to 36 clocks later in the base period, so its first
transition comes 30 to 36 clocks sooner") holds only if adding 30 does not wrap past the base-period
boundary. The draft did not check the absolute phase. `t1phase.py` estimates the clock WYPIN at 42-48
clocks into the 100-clock period for the other arms and at 78 for BG1, so there is no wrap. The
model's residual stays within 18-30 clocks across all 35 arms and all five N. That is my count from
the source, not a measurement, so "consistent with" is the right strength (the draft's §7 says the
same).

A minor slip: §3.2's last sentence says the AH@N and BH@N sequences are "both 6 clocks". C1@N and
C2@N (4 clocks) also read the same t1 at each N.

The draft's §2.0 t1/N figures (16.6, 14.87, 14.82, 14.6, 14.88) are right. A5 adds that the residual
is the same at N = 10 and N = 1000, which puts the first sampled word at d0 + 14N. That closes the
design's open risk 1 in-run. Worth one sentence in (a)'s Controls.

### B3. The draft EF records

Common fields:
- **Applicability: correct.** The size, the mtime match and the hash of the container and rebuild are
  right; the arbiter confirmed the rebuild. Add "after P-E (which used P2-P5); no reading depends on
  P-E's leftover state (second read A6)".
- **Support.** For all three, write "repeated (5 rounds per arm, all identical; one load); re-derived
  (second reader, `pf-second-read.md`)" in place of "single-run …; pending". §1.5.4's `single-run` is
  allowed, but EF-090 used `repeated (5 rounds per arm; first run)` for the same shape, and the index
  copies the entry's own words.

**EF-NNN(a) — order.** The data support the claim. The wording oversteps §1.5.5 in two places, and one
Coverage sentence carries the B1 overreach.
- *Heading:* "the order of the first WYPIN and DIRH decides whether the first word is sent" reads as a
  complete condition (§1.5.5). Replace the heading with:
  > In sync serial TX `%11100` continuous mode, with the clock started only after the writes, the first
  > of two words was sent exactly when it was written while DIR was low: written so, it was sent also
  > with 4,000 clocks between it and DIRH or between DIRH and the second write; written after DIRH, it
  > was in neither of the two word slots at W1->W2 intervals from 2 to 100,004 clocks, with 4,004
  > clocks from DIRH to W1, and at 10 to 1,000 clocks per clock transition — `CONFIRMED`
- *Coverage*, the sentence "'Lost' means W1 was not among the two words sent: the first word was the
  word the pin already held (EF-NNN(b)) and the second was W2." Replace it with:
  > "Lost" means W1 was in neither of the two word slots: the first slot carried `$3C` (the pre-run's
  > last word, which is also W2; which of the two is not separated) and the second carried W2.
- *not tested:* add these items:
  - a single WYPIN after DIRH with no second write;
  - a starting state whose last sent word differs from W2. The pre-run ends on W2, so the pre-run arms
    cannot tell the held word from W2.
  - Keep the third-word item; it is right. The `extra` check runs with no clock edges, so it cannot
    see a pending word (A3).
- *Controls:* add "t1 fits d0 + 14N at all five N (residual 18-30 clocks), so the words are framed at
  transition 15 as the TIME window assumes; BG1's 1454 is the clock pin's base-period phase".
- *Relation:* add "extends EF-090: separates the order from the W1->W2 gap and adds the rates 10-1,000;
  closes EF-090's index NMW 'arms differ in two ways'".
- *Verdicts*, conformance: replace with "satisfies SD:4650 and :4660 for the reset-time arms (A, AH,
  AGP, AGQ); not applicable for the post-DIRH arms (documents silent)".
- *KB* line anchors checked against `deliverables/ai/P2/`:
  - `smart-pin-11100-sync-serial-transmit.yaml:155-156`;
  - `wypin.yaml:72-73`;
  - `pinstart.yaml:18-23`;
  - `smart_pins.yaml:495` and `:105`.

  All exist and say what the draft quotes.

**EF-NNN(b) — the held word.** Overstated in the heading, Relation and Coverage (B1). Corrected, it
is a sound record.
- *Heading:* replace with:
  > In sync serial TX `%11100` continuous mode, a word written with WYPIN while DIR is low is the first
  > word sent after DIRH also when `WRPIN #0` and a new `WRPIN` and `WXPIN` of the mode come between the
  > write and the DIRH, DIR staying low throughout: a pin given `$C6` that way sent `$C6` and then the
  > last word written after DIRH (`$3C`), or `$C6` twice when nothing was written after DIRH; of two
  > words written while DIR is low, the later is sent first and again — `CONFIRMED`
- *Relation*, the "Agrees" bullet: replace with "agrees with SD:4660 (the word written by WYPIN during
  reset is sent at release; `$C6` was written during the reset the arm's DIRH ends) and SD:4656 (AA,
  AAG)". Replace the "Silent" bullet with "silent on whether a `WRPIN #0` and a re-configuration within
  that reset clear the word (SD:3854-3862, :4640-4660 searched)". Replace the "Contradicts" bullet with:
  > contradicts EF-090's heading clause "sends the second twice" as a general statement: BS enabled
  > first and wrote two words, and sent `$C6, $3C`. In EF-090's own arrangement, `$3C, $3C` is
  > reproduced (B0); whether its first `$3C` is the pin's previous word or W2 is not separated.
  > Partly supersedes EF-090 (that clause).
- *Coverage:* after "then DIRL, WRPIN #0 and OUTL on P4-P6", add "(TX's DIR was already low, so the
  DIRL is not a reset edge on TX; TX's DIR is low from before the `$C6` write to the arm's DIRH)".
  Replace "Every pre-run arm in the B order sent the pre-run's last word `$3C` first (EF-NNN(a))" with:
  > Every pre-run arm in the B order sent `$3C` first. That is the pre-run's last word and also W2, so
  > those arms do not show the held word surviving a DIR high-to-low.
- *not tested:* add these items:
  - **a DIR high-to-low after the pin has run, with a held word other than W2.** The design's
    H-ORD/W2-first, read with "a reset-time write" as any WYPIN in the current DIR-low period, fits
    all 35 cells.
  - Spin2 `PINCLEAR` on a running transmitter.

  The existing items stand.
- *Kind:* "characterization · conformance (AA, AAG: SD:4656; BS, R: SD:4660)".
- *Verdicts*, conformance: "satisfies SD:4656 (AA, AAG) and SD:4660 (BS, R); documents silent on
  WRPIN #0 within the reset".
- *KB* line anchors exist and match:
  - `smart-pin-11100…:155`, `:159`;
  - `smart_pins.yaml:495`;
  - `pinclear.yaml:18`, `:31-32`;
  - `wypin.yaml:72`.

  `pinclear.yaml` is fed only in the narrow form: a PINCLEAR on a pin already in reset (B5, item 3).

**EF-NNN(c) — start-stop.** Supported (conformance, SD:4652).
- *KB:* `:62-64` is the `spin2_complete` example. It writes Y = 0 with DIR low through `PINSTART`, then
  WYPINs after enable. That is start-stop *with a reset-time write*, which C1/C2 did not do; they wrote
  nothing in reset. Cite `:147-150` (`spin2_inline`: DIRL, WRPIN, WXPIN, DIRH, WYPIN) and `:157`.
  Drop `:62-64`, or cite it with "the reset-time Y = 0 is not tested".
- *Coverage:* add which rounds discriminate against "the held word is sent". A round is
  discriminating only where the pin's previous run ended on a different word:
  - C2 round 1 at each of the five N (after C1's `$A5`);
  - C1 round 1 at N = 10, 30, 300 and 1000 (after `$3C`);
  - C1 round 1 at N = 100 follows P-E, so its held word is unknown.

  That is 9 of 50, plus that one. Against "zero" or any other word, all 50 discriminate.
- Separate record or folded into (a): either is acceptable. I prefer separate. It is a different
  documented claim (SD:4652) and has its own served line (`:157`). Folded into (a), a later correction
  of either would supersede both.

### B4. EF-090: superseded or kept accepted — what the established convention requires

**The rules.**
- AUTHORITATIVE-SOURCES §1.5.6: an accepted entry is frozen and corrected only by a new entry that
  supersedes it; "the old entry's status names the new one".
- The Status legend has three values: `accepted` · `superseded → EF-NNN` · `retracted` (§1.5.4;
  `EF-INDEX.md:35`).
- README: the changed status goes in the `EF-INDEX.md` row, not the entry (`README.md:69-70`, :96-97).
  Every citer is told to read that row before citing (`README.md:65`).
- `EF-INDEX.md:8-10`: "Where an entry is wrong, partly superseded, renumbered, edited after
  acceptance … this index says so: in the row's Notes, in the id notes, or in the record defects."
  `partly superseded →` is a defined Notes lead word (`EF-INDEX.md:38`).

**The precedents** (ledger grep for "supersed", plus the index):
- **Partial correction: EF-027 / EF-041.** EF-041's Grounds say it "supersedes EF-027's unit
  conclusion", while EF-027's ranges stand. EF-027 **stays `accepted`**. Its Notes carry `partly
  superseded → EF-041 (unit conclusion)`. Record defect **RD-4** states that the legend cannot express
  a partial supersession (`EF-INDEX.md:269`, :280).
- **Extended, not contradicted:** EF-034 (by EF-144), EF-057 (EF-187/188), EF-069 (EF-190/192), EF-099
  (EF-124/125), EF-107 (EF-136/137). Each stays `accepted`, with a Notes "later note (2026-11-12):
  extended by EF-NNN …; not superseded".
- **Not entry supersessions:** EF-016's test and EF-024's formula (`EF-INDEX.md:270`).
- **Full supersession:** no entry in the ledger has been fully superseded while its own observations
  were reproduced.

**Applied to EF-090.** Everything in EF-090 except one clause is reproduced or extended:
- its observations (A `$A5, $3C`; B0 `$3C, $3C`, 5/5 each);
- its reset-time priming rule, which pinstart and smart-pin-11100 `:156` cite;
- its "loses the first".

Only the clause "sends the second twice", read as a general statement, is contradicted, by (b)'s BS.
Even in EF-090's own arrangement that clause is not shown wrong, only not separated (B1).

So the convention requires **partial supersession, the EF-027 form**:
- EF-090 stays `accepted`.
- Its `EF-INDEX.md` Notes gain:
  > partly superseded → EF-NNN(b) (the clause "sends the second twice" as a general statement: with a
  > different word written earlier in the same reset, the first word sent is that word, not W2;
  > EF-090's `$3C, $3C` is reproduced and in its own arrangement the held word and W2 are not
  > separated); later note (2026-11-13): extended by EF-NNN(a) (order separated from the W1->W2 gap;
  > rates 10-1,000); closes the NMW "arms differ in two ways"
- A record-defect row is added on the RD-4 pattern ("the Status legend cannot express a partial
  supersession; EF-090 Status is `accepted`").
- (b)'s Relation says "partly supersedes EF-090 (that clause)", as EF-041's Grounds do.

**The draft's recommendation goes against the convention.** It proposes `superseded → EF-NNN(b)`
(§6). That status would tell every citer that EF-090 as a whole is corrected, including the
reset-priming result P-F reproduces and that two served files cite. The draft's argument, that the
legend "has no partly superseded status", is true; RD-4 is the established answer to it. Its worry,
that "a frozen ledger headline … a reader would quote wrongly", is met by the index row, which README
makes the mandatory read before citing.

### B4a. Agreement table, draft §6

| Row | Ruling |
|---|---|
| EF-090 observations reproduced | agree |
| EF-090 "sends the second twice" | agree that it is contradicted as general (BS). **Disagree** with "a coincidence of that arrangement": not shown (B1). |
| EF-090 Grounds, Limits | agree; the start-stop-with-reset-write limit stands (B3, (c)) |
| EF-019 scope note | agree, nothing to supersede. "Proof (b)'s prime-after-enable stream would have sent a held word first" is an inference; say "would have sent a word other than its first write first". |
| EF-011 | agree, no conflict |
| EF-012 | agree that it is not a supersession. EF-012 measured activity stopping (`running=200, after=0`, ledger EF-012), not the data word. But the served lines built on it say more than EF-012 does (B5, item 8). |

### B5. Finding candidates (draft §5): each served line quoted, checked under `deliverables/ai/P2/`

1. **`smart-pin-11100-sync-serial-transmit.yaml:155`**: the quote is exact.
   - **Agree**: "the second is sent twice" is wrong as a general statement (BS).
   - **Agree**: no wait fixes it, in the tested domain.
   - **Disagree with** "It survives `PINCLEAR` / `WRPIN #0` and reconfiguration, so it may be a word
     left from the pin's earlier use". Shown is: a word written in the same reset survives WRPIN #0 and
     a re-configuration. Neither PINCLEAR on a running pin nor "earlier use" (a run, then a reset) is
     shown.
   - "Or a stale word goes out" becomes "or a word written earlier in the same reset goes out first".
   - The code advice (write the first word, or an idle word, while DIR is low) is right under every
     reading.
2. **`smart_pins.yaml:495`**: the quote is exact. **Narrow the proposed addition.** Drop "kept
   through DIRL" and "re-enabled with no word written in reset, the pin sends the word it last held".
   In R a word *was* written in that reset; a word from a previous run is not shown. Supportable:
   "a word written with WYPIN during reset is kept through `WRPIN #0` and a re-configuration of the
   mode while DIR stays low (EF-NNN(b))".
3. **`pinclear.yaml:18`, `:31`, `:32`, `:36-37`**: the quotes are exact.
   - **Valid only narrowly.** A PINCLEAR (DIRL + WRPIN #0) on a `%11100` pin *already in reset* does
     not clear a word written in that reset.
   - The draft's caveat (Spin2 PINCLEAR not run) is right but misses the larger one: on TX the DIRL was
     a no-op.
   - PINCLEAR on a running transmitter, the case `:18` "default state" invites, is not shown.
   - `:32` "Clears all smart pin configuration" is not contradicted. The Y data word is not the WRPIN
     configuration. `:18` and `:31` over-read only for the narrow case.
4. **`wypin.yaml:72`**: the quote is exact; "true in the tested domain", agree. The addition "the pin
   sends the word it held instead" is too wide (B1). Use: "and a word written earlier while DIR was
   low, if any, goes out first".
5. **`pinstart.yaml:18-20`**: the quote is exact. **Agree**: supported for continuous mode, start-stop
   not bench-tested, and the source line `:23` already scopes the bench support to continuous mode. No
   change forced.
6. **`smart-pin-11100…:157`, `:62-64`, `:147-150`**: the lines exist. **Disagree in part**: `:62-64`
   is start-stop with a reset-time Y = 0 (through PINSTART), which C1/C2 did not do (B3, (c)). `:157`
   and `:147-150` are supported.
7. **VO-J-081 → DONE**: agree. **Disagree** with "the lost first word is replaced by the held word,
   which in EF-090's arrangement is `$3C`". Not separated there (B1).
8. **Missed by the draft.** `wrpin.yaml:74` and `:82`, and `smart_pins.yaml:37-38` and `:110`, say
   "WRPIN #0 … resets a running smart pin", sourced to EF-012. BS shows that `WRPIN #0`, issued in
   reset, leaves a `%11100` transmit word in place. "Resets" is EF-012's activity reading, and the
   served lines do not say what state is kept. A scope candidate, not a contradiction: EF-012's case
   was a running pin, BS's a pin in reset.

### B6. Other items of the draft

- **Draft §7, derivation order.** The draft discloses that its derivation was not blind (the log was
  read whole, and the judging code was read before the script). **The same holds for this second
  read** (D below). My script re-implements the rules from the design and the program, so the two
  derivations share any misreading of the design they both made. They differ in code (`pf1/` was not
  used).
- **Draft §3.3 "Nothing in this log is unexplained."** Agree for the raw values. The STALE mechanism
  for a post-run reset is not "unexplained", it is unseparated (B0, B1). It belongs in (b)'s not-tested
  list, not in a findings register.
- **Draft §2.0 "That retires risk 9 for this run."** Agree, at the level the draft states (kept/lost
  and lost class).
- **Next id `EF-219`**: matches `P2-EMPIRICAL-FINDINGS.md:21`.

### B7. Rulings per draft record

| Record | Ruling | Changes (exact texts in B3) |
|---|---|---|
| **EF-NNN(a)** order | **ACCEPT WITH CHANGES** | Heading to the §1.5.5 "exactly when" form. Coverage "Lost" sentence: held word vs W2 not separated. not tested: + a single post-DIRH write; + a start state whose last word is not W2. Controls: + the t1 = d0 + 14N fit. Relation: + extends EF-090, closes its NMW. Conformance verdict split. Support filled. |
| **EF-NNN(b)** held word | **ACCEPT WITH CHANGES** | Heading: "also when `WRPIN #0` and a new `WRPIN` and `WXPIN` of the mode come between the write and the DIRH, DIR staying low throughout", not "before a DIRL". Relation: agrees SD:4660 (same reset); silent only on WRPIN #0 within the reset; contradicts EF-090's clause as general, partly supersedes it. Coverage: the DIRL no-op note; the pre-run `$3C` sentence rewritten. not tested: + a DIR high-to-low after a run with a held word other than W2; + PINCLEAR on a running pin. Kind and Verdicts per B3. Support filled. |
| **EF-NNN(c)** start-stop | **ACCEPT WITH CHANGES** | KB: drop `:62-64` or caveat its reset-time Y = 0. Coverage: name the 9 discriminating rounds. Support filled. Keep it separate from (a). |
| EF-090 status | **Keep `accepted`; partly superseded → EF-NNN(b), on the EF-027/RD-4 pattern** | Index Notes, RD row and (b) Relation as in B4. Not `superseded →`. |

---

## C. What I could not check

- That the downloaded bytes hash to `a1e88a2a…`. The log has the size only (L14); the arbiter's
  rebuild and the container hash are the tie.
- The board, crystal, bare-board, no-jumper and no-power-cycle conditions (operator statements).
- The absolute cycle counts behind A4 (about 370 clocks) and A5 (E = 140 + S). They are read off the
  source with 2 clocks per instruction, 4 per taken branch, CALL, RET or JMPREL, and 2+D per WAITX. I
  did not make a listing.
- The 14-clock poll-loop quantisation as the cause of t1's 18-30 residual spread. It fits, but the
  pin and RX latency were not separately measured.
- EF-011, EF-012, EF-019, EF-027/EF-041 and the "extended, not superseded" rows were taken from the
  ledger and index text, not re-derived.

## D. Deviations

- **Not blind.** In Part A I read the log in one view, GATE/READ/VERDICT lines included, and read the
  program's judging code (S:562-1236) before writing `rederive.py`. My script is a separate
  implementation (`pf1/` was not opened). It is not independent of the design's rules, which both
  readers took from the same source.
- Part B's B0 sharpening (W2-first read as "any WYPIN in the current reset" fits all 35 cells) was
  made after opening the draft. It extends A4's variant, which was written before.
- No project gate was run, nothing was compiled, and nothing outside this file and the `pf2/`
  scratch scripts was written.
