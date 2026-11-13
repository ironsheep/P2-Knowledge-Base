# P-F rig review 2 (fresh reviewer, round 2)

**Verdict: NOT READY.**
- All four round-1 findings are fixed.
- I found no new defect in the code.
- One SHOULD FIX remains, and my ruling on risk 8 is that it should land before hand-over.
- One SHOULD FIX is in the design note.
- Nothing is BLOCKING: no outcome the code can reach now prints a false verdict.

- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pf-sync-tx-first-word.spin2`. `S<n>` means line n of the round-1 file. Round-1 line numbers are marked R1.
- **Design:** `pf-design.md` §12 (round-1 changes), §7, §8 and §11 risk 8.
- **Build check:** `pnut-ts -d -l` v1.55.12 on a copy (`r2.spin2`) in
  `/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/pf/`. Exit 0. The `.bin` is
  23,234 bytes, sha256 `b280e70bb868f3a0e526b47786f113688dd9f4cca2d669f23621ce6f1d4b1f23`, the same as §12.
- **Listing check:** from the hub dump, object `$5D0..$DAF`, cog `$000..$1F7`:
  - The whole image moved up one long, uniformly. Relative branch offsets are byte-identical to round 0, and register operands moved by +1.
  - The `$000` TJNZ lands on `w_halt` (`$080`).
  - `CMP h_pre,w_none wz` is at cog `$00B` (hub `$5FC`), with `$0AC`/`$09C` as its operands.
  - `if_z JMP` at `$00C` (hub `$600`, offset 6) lands on `w_np` (`$013`, hub `$61C`).
  - **`DRVL #5` = `$FD64_0A58` sits at cog `$00D`, hub `$604`, inside the skipped block.** It is followed by the pre-load's WRPIN, WXPIN, WYPIN `h_pre`, WAITX and CALL `w_reset` (`$08E`).
  - `$0BA..$1F7` = `$FD80_0080` (JMP #\\$080). The image ends at `$1F8` (`W_END` hub `$DB0`).

## Round-1 findings

| Round 1 | Status | Evidence |
|---|---|---|
| B1 one-sided premise / false NONE | **Fixed** | gBS: TRUE S701, FALSE S653/S703; BS gated by gRate+gEf (S579), not by itself; `not gBS` → ORDER/GAP/RATE = F_NR with a reason line (S754-758); PRE-LOAD WORD `pwline` (S908-937) is registered (S176-179) and in VERDICT (S849-850, S901-904) |
| S1 ORDER without BN | **Fixed** | S768-788: BN OTHER → NOT SEPARABLE, BN unread → NO READING, ahead of any BP-only reading |
| S2 scope on verdict | **Fixed** | S856 and S869 carry "ORDER GAP RATE … on pre-loaded pins"; the separate NOTE is gone |
| S3 INCOMPLETE labels | **Fixed** | S861-869: four lists by value through `vlist(…, want, TRUE)`. Every non-read value (F_OTH, F_NS, F_NR) falls in exactly one list, because `lower`, `primed`, `pairf` and `comb2` return only F_DEC, F_NOT, F_OTH or F_NR, and F_NS comes only from ORDER |
| Notes: W1'S PLACE header, JMPREL, floating P5 | **Fixed** | header S164-169; design §4; S1528 |

**NONE unreachable with gBS TRUE: re-derived, and the claim holds.** The DECIDES/OTHER branch (S852) needs all five values
in {F_DEC, F_NOT}. Suppose all five are F_NOT:
- ORDER F_NOT (S777) means BN is read, not OTHER and not unread (S771-776), and does not differ from BP (S768), which is kept. So **BN is kept**.
- gBS TRUE means BS is ST_READ with a lost class. `kl(A_BS)` uses the same `arm()` and gating, so **BS = 0**.
- In the ladder, BS 0 and BN 1 give nk ≥ 1 and nl ≥ 1. Neither F_NOT branch (S1005-1010) can fire, so `ladder` returns F_DEC (monotone) or F_OTH. `comb4` then makes GAP F_DEC or F_OTH, never F_NOT.

So an all-F_NOT record cannot occur with gBS TRUE. With gBS FALSE, ORDER, GAP and RATE are F_NR, so the branch is never
entered. The `VERDICT: OTHER` guard (S859) is dead code, and it is labelled as a guard. That is acceptable.

**DRVL P5 cannot change what B0 or the factor arms measure: confirmed.**
- **B0:** `h_pre = NONE` takes the `if_z JMP` at `$00C` straight to `w_np`, so DRVL never runs.
  - B0's history is A's fifth round. A's own pre-load does include the DRVL, but A then writes W1 in reset and runs 32 transitions.
  - Its end state is therefore set by its own run. gEf checks it is K. It is not set by how P5 sat during A's pre-load.
- **Factor arms:** DRVL comes before the pre-load's TX WRPIN. The `w_reset` that follows (`DIRL #5`, `WRPIN #0,#5`, `OUTL #5`) returns P5 to the state round 0 had: normal mode, and DIR and OUT low in the worker.
  - Everything from `w_np` to the record write is the same instruction stream as round 0.
  - That stream includes CLK DIRH → clock WYPIN, so the base-period phase is unchanged.
- **The only intended difference:** the pre-load now runs with TX's B steady low instead of floating.
- No other cog drives P5, and cog 0's PINCLEAR runs only with the worker stopped.

**New defects from the changes:** none found in the code.
- The gate order still has each flag set before it is read: gRate, then gEf, then gPre, then gBS (S654-710).
- gPre FALSE still returns before any factor (S745-747), so BS's lighter gate cannot leak into a reading.
- The rate cells BS@N keep gPre (S582). That is asymmetric with BS@100, but has no effect for the same reason.
- The longest new lines are the INCOMPLETE line (~160 chars) and the PRE-LOAD WORD line (~140). Both fit the 240-byte `lbuf`.
- When B is kept and both B0 and BS lose, HISTORY and PRE-LOAD WORD both read DECIDES from the one odd arm (B). Both are true one-factor comparisons. This is a NOTE: the analysis should read them as one observation.

## Findings

### R2-S1: SHOULD FIX (ruling on risk 8): add factor cells that start from EF-090's state; do not hand over with the conditional no-answer

The design's §7 names **H-HIST** ("the outcome depends on whether the pin has run since its last reconfiguration").
- B and BS are both pins whose last act was a reset-only pre-load. So under H-HIST, if B keeps W1, BS keeps it too.
- gBS then fails, and ORDER, GAP and RATE print NO READING (S754-758).
- **H-PRE** reaches the same branch.

So under two of the rig's own named alternatives, the run's main question (F2–F4) goes unanswered, whatever the order,
gap and rate really do on a pin that has run (§1.5.2 rule 1). Answering it would then cost a second bench visit.

The output is loud and honest, and a no-answer is not a wrong answer, so this is not BLOCKING. But the gap is avoidable in this
run. The factor arms use only kept/lost (`kl`); they never need the pre-load's word identity. The pre-load matters only
to W1'S PLACE (BS, R) and to HISTORY and PRE-LOAD WORD (B, BS).

**Recommended change.** The builder chooses one:
- **(a) A per-arm "pre-run"** in the worker, in place of the pre-load: arm A's own sequence (W1 in reset, DIRH, W2, 32
  transitions), then `w_reset`. This is exactly B0's history, set inside every round. Run the deciding cells this way, for example:
  - B (2);
  - BN (4) and BP;
  - BG1 or BG2;
  - BD;
  - B at two other rates.
  
  Record the pre-run's two received words and require `$A5,$3C` in every round, so the history is proven in the run. The same
  step makes B0 independent of run order (risk 2).
- **(b) Move the existing factor arms to the pre-run**, and keep the `$C6` pre-load only on R and BS (and their rate copies), for
  W1'S PLACE and PRE-LOAD WORD. Under (b), gBS gates only W1'S PLACE, not F2–F4.

Either way, F2–F4 are read on EF-090's state under every hypothesis in §7, and pre-registered as such in the header and design §6/§8.
Hand-trace the new branch, then send it for a round-3 review.

### R2-S2: SHOULD FIX (design note): the §7 table's H-HIST column contradicts H-HIST and hides that it reaches the no-answer branch

`pf-design.md` §7 lists BS under H-HIST as "as H-ORD" (lost) and B as "kept". By H-HIST's own definition, BS and B are in the same state (pre-load in reset, no run since), so BS must be kept too. Then:
- gBS FAIL;
- "Printed" must read "HISTORY DECIDES; gBS FAIL, ORDER/GAP/RATE NO READING".

Risk 8 (§11) should name both hypotheses that reach it. If R2-S1 is adopted, the column changes again, so fix it together with that change.

## Notes

- **N1.** B0 still rests on run order (pins_ok S368); risk 2 stands as accepted in round 1. R2-S1 (a) removes it.
- **N2.** The HISTORY / PRE-LOAD WORD double count from one arm (above): one observation, two true comparisons.
- **N3.** The `VERDICT: OTHER` guard (S859) is unreachable; keep it.
