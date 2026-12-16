# BV-05 multi-cog-hub, re-run 3: second read

Second, independent reader. I did not open any `*-rerun3.md` file. Source `tests/test-bv-05-multi-cog-hub.spin2` at HEAD 61058d90. Log `bench/logs/headless_261215-213802.log`. Verdicts re-derived from the raw printed values by `check05.py` (scratchpad, `python3 -I`).

## 1. Log integrity

| Check | Result |
|---|---|
| `--- end of report: N` against my count (title `=== BV-05` to the line before the end line) | 580 counted, 580 claimed: match |
| `=== END ===` present | yes (reached in about 40 s, hang limit 180 s) |
| `[CUT]` | none |
| FAILED lines | 2, both the `- leg` of the erratum-control variants RF and RFP (expected, see 3); 29 lines end `-- held` |
| Build size | `bench/build/test-bv-05-multi-cog-hub.bin` 34,491 bytes; `run-summary.md:403` says 34,491 |
| Pins | none used; no pin at P32 or above |

## 2. Errata and ledger check (timed instructions)

E7 (P2 Errata; EF-084, EF-086, EF-088, EF-208, EF-077): a hub instruction started fewer than 16 clocks after a no-wait RDFAST can complete early (a read returns the previous hub read's long; a write is lost if a hub instruction follows; the waiting RDFAST releases nothing). Arm A2 is the arm this governs:

| Variant | RDFAST | Gap to the access | Against the window |
|---|---|---|---|
| WF, RF, RFP | no-wait | 2 clocks (4 from the stamp) | inside the window: erratum controls, not VO-J-063 |
| RFB, WFB | blocking | 12..19 from the stamp | outside (the waiting form releases nothing) |
| RFG, WFG | no-wait + WAITX #24 | about 28 clocks | outside (16 or more) |

Arms A, W, R and T run no RDFAST. E3 is not engaged (no GETCT WC). CT targets are exact (EF-081). WRLONG, WRWORD, WRBYTE, RDLONG, RDWORD and SETQ blocks are otherwise unaffected by any listed erratum; EF-186 (+1 clock for a crossing access) and EF-144 (one clock per long for block moves) are the ledger entries the legs lean on, and arms W and R reproduce EF-144's one clock per long (8 clocks for a long 8 further on in the same slice).

## 3. Arms

Normalization first: dcmd = reader offset less writer offset in clocks from one shared CT target; `dmeas = s_R - s_W` was measured and equals dcmd in every trial (`dmeas less dcmd 0..0`, lateness 6..6 for both cogs, 0 trials outside 0..16). MIXED counts are over 392 trials per pair (arm A: 49 offsets x 8 CT phases) or 904 (A2: 113 x 8), run 1, seven cog pairs.

### A, VO-J-063 (a long or word crossing a hub long, read by another cog)

- Cases: XL (crossing RDLONG) at X+1, X+2, X+3; XW (crossing RDWORD) at X+3; RB (SETQ #1 RDLONG of L0, L1) at X+1, X+2, X+3 and the word at X+3. All eight: MIXED 0 in all seven pairs, both runs agree, OLD at -24 and NEW at +24 in every pair, phase and run.
- + legs (bytes one by one): MIXED in every pair (XL 172..220, XW 171..192, RB 188..236). - legs (aligned): 0 MIXED, straddled.
- Reference (two plain WRLONGs): 64 MIXED in every pair for all five reference rows. 64 = 8 CT phases x 8 dcmd values, so the window is 8 clocks wide and the parts are 8 + 1 = 9 clocks apart. That is the printed spacing G = 9..9, and I get it from the counts alone.
- My class per case and form: NOT-SEEN-GAP-9+, same as printed. Each form that saw the reference split (MIXED in every pair) read the crossing write whole.
- What it excludes: a split whose parts are 9 or more clocks apart, as designed. A split on adjacent clocks, or 2..8 apart, is not excluded (the reads take L0 and L1 on consecutive clocks). The header says so.

### A2, VO-J-063 under a FIFO load (derived per variant)

For each variant I took the case rows (4), the + leg, the two - legs and the stretch line (loaded crossing access less loaded aligned access, pair (1,2), per s mod 8).

| Variant | MIXED in the 4 cases (run 1, all pairs) | - leg | Stretch lo (greatest; stretched >= 9 anywhere) | My class |
|---|---|---|---|---|
| WF (no-wait, 2 clocks) | 1008 each (144 per pair) | held (0, straddled) | 7 at six s mod 8 values, 0 at two; none >= 9 | SEEN-SPLIT, erratum window: control |
| RF (no-wait, 2 clocks) | 3192, 3184, 3184, 3184 | FAILED (2 MIXED: trial 0 of pairs (1,2) and (2,1), both runs) | 1 | NO VERDICT |
| RFP (no-wait, patterned buffer at F2) | same as RF | FAILED (same) | 1 | NO VERDICT |
| RFB (blocking RDFAST) | 0 | held | 1 | INCONCLUSIVE |
| RFG (no-wait + 26-clock gap) | 0 | held | 1 | INCONCLUSIVE |
| WFB (blocking RDFAST) | 0 | held | 1 | INCONCLUSIVE |
| WFG (no-wait + 26-clock gap) | 0 | held | 1 | INCONCLUSIVE |

My sums reproduce the discriminator table line for line (for example RF: + leg 3220, cases 3192, 3184, 3184, 3184; WF: cases 1008 each; RFB, RFG, WFB, WFG: cases 0).

- RF signature, checked against the pre-registered H_doc: the RF - leg's MIXED reads are at trial 0 only, on pairs (1,2) and (2,1) only, value `$0000_F784` = F (the FIFO start address, the last long of the engine's parameter block, i.e. the previous hub read's long); RFP gives `$0000_F804` = F2, so the value follows the FIFO address as E7's "previous hub read" predicts. RFB and RFG, the two forms outside the window, show nothing in any column but the construction (+ leg). H_doc is met on every point and H_rig (a defect that returns F whatever the timing) is excluded by RFB and RFG, as the header pre-registered.
- Write side: WF reads MIXED, with L0 new and L1 old (for example `$C396_E100 $0000_0000`), in 144 trials per pair; MIXED per CT phase is 0, 24, 168 x 5, 144. The same writes unloaded (arm A's RB rows) read 0. WFB and WFG read 0. By the header's pre-registered rule that is H_doc for WF. What the ledger does and does not give: EF-084 describes a released write as lost if a hub instruction follows and landing if none does, not as split. So "WF's split is the erratum" rests on WFB and WFG being absent (and on the 7-clock stretch arising only in the window), not on a ledger entry that describes a split. I record this as an inference, not a measurement.
- The valid forms (RFB, RFG, WFB, WFG) never stretched a crossing access (lo 1 = the unloaded +1 of EF-186), so the FIFO never pushed a part of the access apart outside the erratum window. By the program's own D2 rule that is INCONCLUSIVE, "never read as atomic". VO-J-063 under a FIFO load stays open.

### W, g4-17 (a SETQ #63 WRLONG block read by single RDLONGs of one slice)

Arm edges at CT phase 0, m = 0..7: 10 18 26 34 42 50 58 66, D = edge(m) - edge(0) = 0 8 16 24 32 40 48 56 = 8m. + leg (WAITX 8m): edges 2 10 ... 58, D = 8m. - leg: edges 2 x 8, D = 0. Missing edges 0. Class STAGGERED, same as printed. Normalized against the m = 0 edge at the same CT phase. "D the same at every phase" is the program's (only phase 0 is printed).

### R, g4-19 (a SETQ #63 RDLONG block while one long is written)

Arm edges at phase 0: -1 -9 -17 -25 -33 -41 -49 -57, D = 0 -8 ... -56 = -8m. + leg D = -8m, - leg D = 0. Class STAGGERED, same as printed. Edge normalized against m = 0 at the same phase.

### T, g4-18 (two cogs write one long)

Seven pairs, 136 trials x 2 runs each (A stayed + B stayed = 272 every pair). Discriminating 42 32 26 24 26 32 42 (sum 224): the later e stayed in all 224, the later s in 0. Equal s 112: the earlier e stayed in 0. Equal e 0, neither value whole 0, "later in both did not stay" 0. The cog that stays is not a fixed cog: cog 1 stays 184 of 272 in pair (1,2) and 184 of 272 as B in (2,1), cog 2 the other 88, so it is not a cog-id preference (that would give 272). Class SLOT-ORDER, same as printed. The premise (not excluded by any leg): the order of e is the order the writes reached the hub; "the later e stays" is then close to last-write-wins, and what the data adds is that the later start does not win.

## 4. Unexplained observations (recorded, not chased)

1. Arm W: the block's m = 0 edge is 10, a single write of the same long is 2 (a difference of +8 for a long that is the fourth of the block). Arm R: -1 against 2 (-3). The differences between m are exact; the offset to the single access is not explained.
2. Arm A2, WF: the stretch is 7 clocks at s mod 8 = 0..5 and 0 at 6 and 7; MIXED reads per CT phase are 0, 24, 168, 168, 168, 168, 168, 144. A phase dependence like E7's alignment dependence (43 of 64 at gap 2, EF-208) in kind, not compared quantitatively.
3. Arm A2, RF + leg: a MIXED read at trial 1 (`$0000_00F7`), after the trial-0 reads.
4. Host stamps: the 100 ms before `=== END ===` reads 96 ms (see BV-03).

## 5. Results

| Arm | Verdict (mine) | VOID |
|---|---|---|
| A, VO-J-063 (WRLONG X+1, X+2, X+3 and WRWORD X+3; forms XL, XW, RB) | NOT-SEEN-GAP-9+ (a split with parts 9 or more clocks apart excluded; adjacent-clock and 2..8-clock splits not) | no |
| A2 WF (no-wait, 2 clocks) | SEEN-SPLIT, inside the E7 window; control only, not a VO-J-063 reading | yes, for VO-J-063 (in window); legs held |
| A2 RF | NO VERDICT (- leg failed; E7 trial-0 reads of F) | yes |
| A2 RFP | NO VERDICT (- leg failed; E7 trial-0 reads of F2) | yes |
| A2 RFB | INCONCLUSIVE (no MIXED, never stretched) | no |
| A2 RFG | INCONCLUSIVE (no MIXED, never stretched) | no |
| A2 WFB | INCONCLUSIVE (no MIXED, never stretched) | no |
| A2 WFG | INCONCLUSIVE (no MIXED, never stretched) | no |
| W, g4-17 | STAGGERED (D = 8m) | no |
| R, g4-19 | STAGGERED (D = -8m) | no |
| T, g4-18 | SLOT-ORDER (later e stays, 224 of 224 and 112 of 112) | no |

## 6. VOID list

- A2 RF and RFP: a leg failed (`- leg` read MIXED at trial 0). They are the erratum controls and read NO VERDICT in the program too.
- A2 WF: legs held, but the access follows a no-wait RDFAST by 2 clocks (inside E7's window); its SEEN-SPLIT is not a VO-J-063 reading.

## 7. Points I could not reproduce

- Only run 1's MIXED counts per pair are printed; run 2's counts exist only as `runs agree: yes`. I did not reproduce the two-run agreement. The "OLD at -24 / NEW at +24 in every pair, phase and run" flags are the program's, as no per-trial values are printed.
- The stretch (loaded crossing less aligned) is printed for pair (1,2) only, per s mod 8; the "per pair" vector of stretched cells (0 in all) is printed for all pairs and I read it, but not the other pairs' lo..hi.
- Arms W and R print edges at CT phase 0 only; "D the same at every phase" is the program's.
- Arm T prints counts per pair, not per trial; I verified sums and the cog-id argument, not the per-trial ordering.
- The ledger describes E7's released write as lost (EF-084); I could not reproduce a ledger entry that describes it as a split (see 3).

## 8. Re-running my script

```
python3 -I /tmp/claude-1000/s/525132025012/scratchpad/sr3/check05.py \
  /workspaces/P2-Knowledge-Base/engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-213802.log
```
