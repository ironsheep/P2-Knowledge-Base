# P-F rig review 3 (fresh reviewer, round 3)

**Verdict: NOT READY.**
- Both round-2 findings are fixed. The restructure is sound: every factor pair now differs in one thing, the pre-run leaves no state that changes what an arm measures, gAH and gBH are two-sided and non-circular, and PRE fails loudly.
- Nothing is BLOCKING.
- Two SHOULD FIX items remain. Both are in the HISTORY reading in cog 0, and each is a few lines.
- Once they land, a check of the changed lines is enough; a full fourth review is not needed.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pf-sync-tx-first-word.spin2`. `S<n>` means line n of the round-2 file.
- **Design:** `pf-design.md` §7 and §13.
- **Build check:** `pnut-ts -d -l` v1.55.12 on a copy (`r3.spin2`) in
  `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pf/`. Exit 0. The `.bin` is
  23,662 bytes, sha256 `95565db07768baa62d6abbb81bc1fb970376436d8c77438b869a4daa3ce5566e`, the same as §13.
- **Listing check:** I decoded every new and moved worker long from the hub dump (object `$5F8..$DD7`).

**Entry and pre-load:**
- `$620-$62C` are the MOVs `o_pn..o_pcd` (`$0DB..$0DE`) ← `w_none`.
- CALL `w_reset` (`$0AB`).
- `CMP h_pre($0CD),w_none wz`, then `if_z JMP`, which lands on `w_np` (`$029`).
- `CMP h_pre,w_prun($0BA) wz`, then `if_z JMP`, which lands on `w_pr` (`$01A`).
- The pre-load: DRVL #5, WRPIN, WXPIN, WYPIN `h_pre`, WAITX, CALL `w_reset`, then a JMP that lands on `w_np`.

**`w_pr`:**
- `MOV w_cn,#100`, then CALL `w_cr` (`$076`).
- WRPIN `w_cfgtx`, WXPIN #7.
- `WYPIN #$A5,#4` = `$FC2D_4A04`, then DIRH #4, then `WYPIN #$3C,#4` = `$FC2C_7804`.
- `MOV w_trn,#32`, `MOV w_nexp,#2`, then CALL `w_col` (`$07E`).
- Four MOVs: `o_pn..o_pcd` ← `o_n`, `o_w1`, `o_w2` and `o_cd` (`$0D8`).
- CALL `w_reset`.

**`w_np`, `w_run` and the subroutines:**
- `w_np`: `MOV w_cn,h_n($0CC)`, then CALL `w_cr`.
- `w_run`: `MOV w_trn,h_tr($0D1)`, `MOV w_nexp,h_exp($0D2)`, CALL `w_col`, CALL `w_reset`, `SETQ #10`, `WRLONG o_n,w_dp`, `WRLONG w_donev,PTRA`.
- `w_cr`: WXPIN takes `w_cn` (`$0BB`) for P5.
- `w_col`: the WYPIN takes `w_trn` (`$0BC`) for P5. CALL `w_word` lands on `$09E`. `CMP w_nexp,#2 wz`. `.ex` waits `w_cn`×4.
- The trap fill `$0DF..$1F7` is `$FD80_0075` = JMP #\\$075 = `w_halt`.

## Round-2 findings

| Round 2 | Status | Evidence |
|---|---|---|
| R2-S1: the factor arms must read in EF-090's state | **Fixed, option (b)** | Every factor row has `pre = PRUN` (S1541-1552 and the rate groups), and `pins_ok` enforces it through `xpre` (S379, S478-496). The pre-run is arm A at N = 100 (S1604-1618), and its words are checked per round (S571). The pre-load stays only on B, BS and R. |
| R2-S2: the §7 H-HIST column | **Fixed** | §7 now gives B and BS **kept** under H-HIST, and BH = L3C under every hypothesis. Risk 8 is retired and names both hypotheses. |

## The restructure, as a new design

**Factor pairs differ in one thing: confirmed.**
- **The common path.** Every pre-run arm runs the same path: entry, `w_reset`, `w_pr` (always `w_cn = 100`), `w_reset`, `w_np` (`w_cn = h_n`), `w_cr`, TX WRPIN/WXPIN, JMPREL.
- **The common tail.** From the arm's last TX write to its clock WYPIN, every arm runs the same instructions: JMP, MOV, MOV, CALL `w_col`, GETCT, WYPIN.
- **The pairs:**
  - ORDER BP vs AH: only the leading DIRH. BN checks the redundant DIRH.
  - The ladder BH/BN/BG1–3: only the W1→W2 interval.
  - BD vs BH: only the DIRH→W1 WAITX.
  - AGP and AGQ vs AH: only the primed WAITX.
  - RATE AH@N/BH@N vs AH/BH: only `h_n`, which reaches the arm's `w_cr` and `.ex` alone. The pre-run is always at 100 (`$660` `MOV w_cn,#100`), and `_clkfreq` is unchanged.
- **The state comparisons:**
  - HISTORY B vs BH: a reset-only `$3C` write vs a run ending in `$3C` (but see R3-S2 on how it is labelled).
  - PRE-LOAD WORD B vs BS: only the word. Both follow a run, B0 and B respectively.

**State the pre-run or the shared subroutines could leave: none that changes the arm.**
- **RX P6:**
  - Both pre-run words are taken with RDPIN, which acknowledges them.
  - The pre-run delivers exactly 16 rising edges, so even a bit counter that outlived reset would sit at a word boundary.
  - `w_reset` (DIRL, WRPIN #0), then the arm's WRPIN/WXPIN in reset, which acknowledge, then DIRH. Z is read only after IN.
- **CLK P5:**
  - The pre-run's completion IN is never acknowledged by an AKPIN.
  - It is held low by `w_reset`'s DIRL (SD:3997), and the arm's WRPIN, WXPIN and clock WYPIN acknowledge it.
  - Y is zero in reset (SD:3997). After 32 transitions the output is low. The base period restarts at the arm's DIRH.
- **TX P4:** the pre-run's shifter and buffer are the intended state. TX IN is never read.
  - The pin-level steps between the pre-run and the arm are B0's (DIRL, WRPIN #0, OUTL).
  - The difference is time and the cog restart, which risk 9 names and gBH tests.
- **Registers:**
  - The arm's `w_col` rewrites every `o_*` data long: `o_n` … `o_t2` at the start, `o_cd` on both paths, `o_ex` by WRC.
  - So no pre-run value reaches the arm's fields. The pre-run's values reach only `o_pn..o_pcd`, by explicit MOV.
  - C and Z are set fresh by each `w_word` and CMP.

**gAH and gBH: two-sided and non-circular: confirmed.**

| Flag | TRUE | FALSE |
|---|---|---|
| gAH | S730 | S693, S732 |
| gBH | S742 | S694, S744 |

- AH and BH are gated by gRate + gEf only (S620). The other factor arms, including the rate groups AH@N and BH@N through the S622-623 branch, also rest on gAH.
- AH kept and BH lost are the positive and negative halves of one state: a W1 written in reset survives the pre-run, and the B order loses W1 after it, as B0 does.
- The gate order is gRate, then gEf, then gAH, then gBH (S695-753), so each flag is set before it is read.

**PRE: reachable and loud: confirmed.**
- `o_pn..o_pcd` start as NONE (S1583-1586) and are set only on the `w_pr` path.
- For `pre = PRUN`, any of: count ≠ 2, `$A5`/`$3C` not received, or the clock not done, gives C_PRE (S571). This is checked right after HUNG.
- C_PRE makes the round count as a rig round (S640), so the arm is ST_RIG, which prints "RIG FAIL (a round's pre-run …)". The RAW line prints the four pre-run fields (S1399-1407).
- One PRE round in AH or BH fails its gate, and ORDER, GAP and RATE print NO READING with a reason line (S797-800).

**The two hand-traced verdicts: re-derived against the code, and both hold.**
- **H-HIST + stale.**
  - Classes: B K, BS K, BH L3C, AH K, BP/BN/BG1–3/BD L3C, AGP/AGQ K, AH@N K, BH@N L3C.
  - Readings:
    - `hline` (S997-1000): 1 vs 0, so HISTORY DECIDES.
    - `pwline`: 1 vs 1, with K = K so no "differs" text, so PRE-LOAD WORD does not decide.
    - ORDER (S810-824): 0 and 0, so DECIDES.
    - The ladder is all lost, so it does not decide. `pairf` BD/BH 0/0 does not, and `primed` 1/1 does not, so GAP does not decide.
    - RATE: every cell is the same, so it does not decide.
  - All five are ≥ 0 and `vlist` counts 2, so `VERDICT: DECIDES: ORDER HISTORY (…)` (S894-898).
- **H-PRE + H-GAP T ≤ 4.**
  - Classes: B L3C, BS K, BH L3C, BN/BP/BG K, BD L3C.
  - Readings:
    - HISTORY: 0 vs 0, L3C = L3C, so it does not decide.
    - PRE-LOAD WORD: 0 vs 1, so DECIDES.
    - ORDER: 1 and 1, so it does not decide.
    - The ladder is [0,1,1,1,1]: fk = 1, monotone, so GAP DECIDES ("lost at 2, kept from 4").
    - RATE does not decide.
  - Result: `VERDICT: DECIDES: GAP PRE-LOAD-WORD (…)`.
- **NONE is still unreachable.** ORDER F_NOT needs BN read and kept (S810-821). gBH needs `kl(A_BH)` = 0. So the ladder holds both values, and `ladder` returns F_DEC or F_OTH, never F_NOT. The S901 guard is dead code, as it should be.

## Findings

### R3-S1: SHOULD FIX: HISTORY still reads when gBH fails, but its reference BH is then shown not to be in B0's state

**Where:** `factors` S789 calls `hline()` before, and regardless of, the gAH/gBH test (S793). `hline` S981-1012 compares B with BH.

gBH FALSE means that after the pre-run, BH did not lose W1, while B0 (EF-090's state) did. HISTORY's registered
meaning rests on BH being "EF-090's state" (S186-190, §13). In that branch it is demonstrably not. The design's own
hand-trace 4 shows the outcome: B K and BH K give "HISTORY does not decide", although B0, a pin that has run, lost W1.
With B lost, the code prints `HISTORY DECIDES` with its meaning inverted, and `VERDICT: INCOMPLETE - deciding: HISTORY`.

This branch is risk 9, which the builder names. No hypothesis in §7 predicts it, but it is reachable and it labels a
finding wrongly.

**Fix:**
- In `hline`, return F_NR with "NO READING (BH did not reproduce B0; GATE PRE-RUN LOSS above)" when gBH is FALSE.
- Optionally, print B0 vs BH as the observation: the in-worker pre-run differs from a run in a stopped worker.
- Register both in the header (S186-190) and in design §6/§8, and add them to hand-trace 4.

### R3-S2: SHOULD FIX: the HISTORY factor is named as something every arm shares

**Where:** S1000 "whether the pin has run since its reconfiguration flips the first word". Header S187-189. Design §7
H-HIST ("since its last reconfiguration"). The `hline` comment S982-984.

Every arm reconfigures TX (WRPIN at `w_np`, S1622) after any pre-run or pre-load. So at DIRH, no arm's pin has "run since
its reconfiguration", B0 and BH included. The thing B and BH actually differ in is this:
- whether, since the pin last ran, a WYPIN was written in reset with no release (B's pre-load);
- or whether the pin ran after its last reset-time WYPIN (BH's pre-run, and B0's history).

The printed HISTORY text is what the KB will quote, so it must name the factor that was measured. **Fix:** reword
S1000, S187-189 and §7 H-HIST, for example: "a reset-time WYPIN since the pin last ran (B) vs a run since its last
reset-time WYPIN (BH)".

## Notes

- **N1.** C1, C2 and A now start from whatever the previous run left. C1 round 1 starts from the post-boot state
  (§1.5.2 rule 5, "never left to start-up defaults"). A start-stop write overwrites that state, and a deviant round shows as
  MIX, then gRate FALSE, which is loud. Accepted.
- **N2.** The pre-run's timing (t1/t2) and its extra-word check are measured but not recorded or checked. The PRE check is count, words
  and clock-done. C1/C2 at N = 100 cover the clock. Accepted.
- **N3.** The worst case with every wait timing out is ~3.3 M clocks = 16.5 ms, against the 20 ms step limit (`STEP_CLK` 4 M). The margin is enough.
- **N4.** The double count from one odd arm B (HISTORY and PRE-LOAD WORD both DECIDES) still holds. §13 says to report it as one
  finding. Accepted.
- **N5.** Every new printed line fits the 240-byte buffer. The longest, the DECIDES line with all five factors, is ~155 characters.

## Round 4 (fix check)

**Verdict: READY.** Both round-3 findings are fixed, nothing else in the judging logic changed, and the worker image is
byte-identical to round 2's.

- **Build:** `pnut-ts -d -l` v1.55.12 on a copy (`r4.spin2`) in
  `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pf/`. Exit 0. The `.bin` is
  23,926 bytes, sha256 `a1e88a2ae4c0f20371334b11686e3acccba4ab457bc4b8aebb878a4ced475e6b`, the same as design §14.
- **Worker image identical:** the worker's first two longs (`$FB9D_8274`, `$F605_8201`) sit at `.bin` offset 10754
  in both the r3 and the r4 build. `cmp -n 2016 -i 10754:10754 r3.bin r4.bin` reports no difference over the
  `$1F8`-long image. In both listings `W_ENT` is at hub `$5F8` and the image ends at `$DD8`.
- **Nothing else changed:** `diff r3.spin2 r4.spin2` shows changes only in:
  - header text (S67-73, S151-155, S188-197);
  - the `factors` comment (S795-796);
  - the `hline` comment (S990-993);
  - `hline`'s label string (S1001);
  - the new `if not gBH` branch (S1006-1015);
  - the DECIDES string (S1019).

  No other procedure, table, constant or worker line differs.
- **R3-S1: fixed.**
  - `hline` returns F_NR when gBH is FALSE (S1006-1007), before any B-vs-BH comparison. It prints "NO READING (BH did not reproduce B0 …)" and then the observation line.
  - gBH is set in `gates()` (S701, S749, S751), which `judge` runs before `factors` (S797). So the flag is current when `hline` reads it.
  - The observation's "B0 lost" is guaranteed true, because `factors` returns before `hline` unless gEf, which needs B0 L3C.
  - With hist = F_NR, VERDICT goes to INCOMPLETE and lists HISTORY under "not read". So no inverted HISTORY DECIDES can print.
  - With gBH TRUE, the comparison code is unchanged from round 2, so hand-traces 1 and 2 stand.
- **R3-S2: fixed.**
  - The label (S1001) now reads "B: reset-time WYPIN since last run; BH: run since last reset-time WYPIN".
  - The DECIDES text (S1019) reads "a reset-time WYPIN since the pin last ran, vs a run since it, flips the first word".
  - The header HISTORY entry and design §7 H-HIST (pf-design.md:340) use the same factor.
  - No "since its (last) reconfiguration" remains in the program.
- **Line lengths** (`expr length` on the longest composed line of each branch, against the 239 characters `lbuf` holds):

  | Branch | Characters |
  |---|---|
  | HISTORY DECIDES | 193 |
  | NO READING (both unread) | 171 |
  | does not decide with "replacement word differs" | 159 |
  | Observation (BH not read) | 104 |

  All of them fit.

**Left:** one wording residue, in a note only. Retired risk 8 (`pf-design.md:487`) still describes H-HIST as "a pin
that has not run keeps W1". It is in a retired risk, and no code or registered reading uses it. Align it with §7
the next time the note is touched.
