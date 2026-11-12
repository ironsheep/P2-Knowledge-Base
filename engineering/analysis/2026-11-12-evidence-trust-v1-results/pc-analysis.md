# P-C E7 map: analysis of debug_261112-134501.log

Source: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pc-e7-map.spin2`
Log: `.../tests/logs/debug_261112-134501.log` (cited below as `L<n>`). Run 2026-11-12, bin 37222 bytes, sha256 of the .bin now in tests/: `c5eb9b6bbff0e2e2505a828f7f44b9005363727fb4e7638fd3093159c0c2d019` (not checked against the log's downloaded file).

## Summary

**The whole run is gated by one rig defect, and it is a reporting defect, not a silicon result.** `gCan` (the "canaries and image unchanged" flag) is never set TRUE. Spin2 zero-fills VAR, so `gCan` is FALSE from the first instruction, `end_checks` ANDs it with itself, and the gate prints RIG FAIL whatever the hub holds. Every other gate passed on its own evidence. The raw rows above the gate are internally consistent and mostly match every pre-registered prediction, so a one-line fix and a re-run should produce verdicts.

No EF record is drafted: nothing is accepted while the gate fails. What a fixed re-run must confirm is listed at the end of each question.

| Question | Printed verdict | Hand-derived from the raw rows (not accepted) | Status |
|---|---|---|---|
| Rulers (arm R) | `GATE rulers RIG OK` (L1452) | 19 of 19 runs read the expected interval (L37..L140, L145) | gate stands, independent |
| EF-084 controls 0A, 0B | `RIG OK` both (L1452) | reproduced, see trace 1 | gate stands, independent |
| Canaries and image | `RIG FAIL` (L1453) | no reading at all; the flag was never TRUE | RIG FAIL, rig defect |
| Cog, lock, line-cut gates | OK (L1454, L1455) | cogs 0 left, pool $7FFF = start $7FFF, 0 lines cut | stand |
| D filler premise | `holds` at g4..g16 (L1456) | holds, trace 2 | gated |
| D odd gaps 5, 7 | NO VERDICT | BETWEEN (58, 63 of 64) | RIG FAIL (gated) |
| D odd gaps 9, 11, 13, 15 | NO VERDICT | MIDWAY (56, 40, 24, 8) | RIG FAIL (gated) |
| D boundary | NO VERDICT | g15 releases 8, g16 releases 0: SAFE FROM 16 | RIG FAIL (gated) |
| Phase read, write, NOP shim | NO VERDICT | ROTATED BY 3 (read, write); ROTATED BY 2 (2-clock shim) | RIG FAIL (gated) |
| Write window W1 k0..k6 | NO VERDICT | SAME CELLS AS THE READ at every k | RIG FAIL (gated) |
| W1 k7, k8 | NO VERDICT | ALL LANDED (256 N each) | RIG FAIL (gated) |
| W2 k0..k8 | NO VERDICT | ALL LAND (256 D at each k) | RIG FAIL (gated) |
| Followers, all 7, F1 and F2, waiting form | NO VERDICT (28 lines) | every control as expected, every cell `.` | RIG FAIL (gated) |
| Followers, all 7, no-wait, g = 2, 4..16 | NO VERDICT | every trial `.` (16 per gap) | RIG FAIL (gated) |
| SETQ block d = 4, 6..16 | NO VERDICT | released set equals the single read from d = 9; wider at d = 4, 6, 7 | RIG FAIL (gated) |
| SETQ-first controls | NO VERDICT | all three read `q`: Q did not survive | RIG FAIL (gated) |
| SETQ-first d = 2, 4, 5 | NO VERDICT | NOT A BLOCK READ (single reads) | RIG FAIL (gated) |
| SETQ2 block, waiting form | NO VERDICT | clean | RIG FAIL (gated) |
| SETQ2 block d = 4, 6..16 | NO VERDICT | X in every released cell, LUT changed outside the destination; unexplained | RIG FAIL (gated) |

The one positive-control gate that printed on its own, `SETQ BLOCK POSITIVE CONTROL d4 ... 4 of 4 - RIG OK` (L1516), stands.

## RIG FAIL diagnosis

**The only gate that fired: `GATE canaries and image RIG FAIL | checksum steady over arm R yes` (L1453).** `END: canaries and image CHANGED` (L1450).

- What the rig assumed: `gCan` starts TRUE and is cleared by the first detected change.
- What the source does: line 438 declares `gCan` in VAR. `grep gCan` finds only two assignments, `rig_check` line 911 (`gCan := FALSE`) and `end_checks` line 927 (`gCan := gCan and canok() and imgsum() == sum0`). No line sets it TRUE. Every sibling gate flag is initialised: `gR := TRUE` (1919), `g0a := TRUE` (1954), `g0b := TRUE` (1981), `gPool0 := TRUE` (849).
- Why it was silent: `rig_check` (906-911) prints its "canary or program image changed" line only `if gCan`, so with `gCan` already FALSE it printed nothing. The log has no such line, and none of `canary`, `first change` or a changed-hub-data line appears.
- What the log can and cannot say about the image and canaries: `gSum` (checksum steady over arm R) is `yes` (L1453), so the image was unchanged through arm R. The log cannot show that the canaries and image were intact afterwards, because the check that would have said so was disabled by the defect. The re-run settles that.
- Defect is in the rig, not the premise.

**Minimal fix (do not touch comments):** in `main()`, insert `gCan := TRUE` after `gMark := 0` (line 456), before `prep(pStack)` on line 458. The `prep()` call sets the canaries, then `sum0 := imgsum()` on line 463 follows, so the initial value is correct at the point `rig_check` first runs. Nothing else needs to change for the gate. With the fix `rig_check` will also start printing on a real change, which it could not do before.

Verdicts gated by it: all 78. Independent results that stand: the rulers, 0A and 0B reproduction gates, cogs, locks, line-cut count, `gSum`, the d4 positive control, and the raw maps themselves.

## Per-question hand-trace

### 1. Controls (0A, 0B; L147-L268)

- 0A one cog, 16 reps: C1 NOP-for-RDFAST all `S` (L150); PS all `.` (L155); T1 k0 `P 688 S 336` = 43 P per rep (L160-L161); T1 k7 all `S` (L165); C3 and C4 all `N` (L170, L175); T3 `L 688 R 336` (L180); T4 all `D` (L185).
- 0B fresh cog, 4 reps: C1, PS, C2 clean (L191, L196, L201). T1 k = 0..8 released per rep 43, 54, 61, 64, 48, 32, 16, 0, 0 (L207, L212, L217, L222, L227, L232, L237, L242, L247) = EF-084's 43, 54, 61, 64, 48, 32, 16, 0, 0. C3 and C4 `N` (L251, L256); T3 k0 = T1 k0 map with P to L and S to R (L261 vs L206); T4 all `D` (L266).
- All consistent with the gate lines `arm 0A RIG OK`, `arm 0B RIG OK`.

### 2. Arm D (L269-L335)

- Filler premise: every even gap's map equals T1 at k = (g-2)/2, string for string: g4 L272 = k1 L211; g6 L280 = k2 L216; g8 L288 = k3 L221; g10 L296 = k4 L226; g12 L304 = k5 L231; g14 L312 = k6 L236; g16 L320 = k7 L241 (all `S`). Holds.
- Released cells g4..g16: 54, 58, 61, 63, 64, 56, 48, 40, 32, 24, 16, 8, 0 (L1457-L1469; same as the tallies L273..L317, 4 reps agreeing in every run, no mixed cells).
- Odd gaps by the S-sets (S = not released). S(g4) is {row0 cols 5-7; row1 cols 0, 5-7; row6 col 5; row7 cols 5-6}. S(g5) is {row0 6-7; row1 0, 6-7; row7 6}, a subset of S(g4). S(g6) is {row0 7; row1 0, 7}, a subset of S(g5). S(g7) is {row1 col 0}, a subset of S(g6). g8 has none. So g5 and g7 are nested between their neighbours. g5 = 58 is strictly between 54 and 61 (sum 115 is odd, MIDWAY unreachable): BETWEEN. g7 = 63 is strictly between 61 and 64: BETWEEN. From g8, whole af rows leave: g9 S = row 2 (L292), g10 rows 2-3, g11 rows 2-4, g12 rows 2-5, g13 rows 2-6, g14 rows 2-7, g15 only row 0 S and row 1 P... see L316 `SSSSSSSS PPPPPPPP SSSS...` (P in row 1 only), g16 none. Counts 56, 40, 24, 8 are the means of their neighbours (64/48, 48/32, 32/16, 16/0) with nested sets: MIDWAY at 9, 11, 13, 15 as pre-registered.
- Boundary: g15 releases 8, g16 releases 0 and is the control: SAFE FROM 16.
- NOP-shim singles at g = 2, 4, 5 (L326, L330, L334): 43, 54, 58. Note these equal the unshifted counts 43 (k0), 54 (k1), 58 (g5), but the maps are rotated (see 3), not equal.

### 3. Arm P: second start phase (L336-L349)

- P1C (NOP for RDFAST) all `S` (L339).
- P1R (L344) against T1 k0 (L206): rotating the reference by r = 3, `map(af, ar) = ref((af-3)&7, (ar-3)&7)`, reproduces every row. Example: ref row5 S at cols 3, 4 goes to row0 cols 6, 7 (L344 row0 `PPPPPPSS`); ref row0 S at 3..7 goes to row3 cols 6, 7, 0, 1, 2 (L344 row3 `SSSPPPSS`); ref row4 S at col 3 goes to row7 col 6 (L344 row7 `PPPPPPSP`). Whole map checked. ROTATED BY 3, the prediction.
- P1W (L348) is the same map with P to L and S to R. ROTATED BY 3.
- NOP shim, 2 clocks (L326): ref rotated by 2 reproduces every row (ref row0 S 3..7 goes to row 2 cols 5, 6, 7, 0, 1 = `SSPPPSSS`; ref row4 col 3 goes to row 6 col 5 = `PPPPPSPP`). ROTATED BY 2.
- Note the shim runs (L326) are "NOP between primer and head, gap 2"; the NOP-rotation check is in arm D, not P.

### 4. Arm W (L350-L422)

- W1 k = 0..8 maps (L353, L357, L361, L365, L369, L373, L377, L381, L385): replacing L by P and R/N by S gives exactly 0B's T1 map at the same k for k = 0..6. So the write is lost in the same cells where the read is released (SAME CELLS AS THE READ, EF-086's k0 result extended to k = 6). k = 7 and 8 all `N` (256 each): ALL LANDED. Released per rep matches D: 43, 54, 61, 64, 48, 32, 16, 0, 0.
- At k = 4, 5, 6 the cells with `N` are the ones where the read returned the sentinel (rows 2-3 at k4, rows 2-5 at k5, rows 2-7 at k6): new written normally, read-back right.
- W2 k = 0..8 (L389..L421): `D` 256 each = ALL LAND. A landed write here cannot tell escaped from released-then-landed (NOT SEPARABLE), as the design states; W1 separates them.
- The loss therefore needs a read-back hub instruction right after the write in every k measured; with a NOP after it the write never fails to land in 2304 W2 trials (9 k x 256).

### 5. Arm F: followers (L423-L1268)

- Every control (NOP for RDFAST), every waiting RDFAST, and every no-wait run at g = 2, 4..16 reads `.` in all 16 trials (2 reps x 8 af cells), for WRFAST (runs 80..95), LOCKNEW, LOCKRET, LOCKTRY, LOCKREL, COGINIT, COGSTOP, each as F1 and F2. 0 not finished, 0 premise failures, 0 cogs left in all of them.
- Per pre-registered rule this reads NONE RELEASED per follower and variant over 112 cells each, at gaps 2 and 4..16 where arm D shows the RDLONG released in the same af cells at gaps up to 15. Positive control: arm 0 in the same run showed the release.
- Caveat on cell choice: arm F uses ar = 0 only (8 cells), so it samples 8 of 64 alignments per gap. At g = 2 the RDLONG released at 7 of those 8 af cells with ar = 0; at larger gaps fewer. A NONE RELEASED here says nothing about alignments with ar != 0 for the followers.
- Unexplained, not gating: every WRFAST run (80..95) prints `data changed 16` (e.g. L427, L432) with all cells `.` and no "first WRFAST trial that changed hub data" line. The only increments of that counter are `do_run` (once per run, line 1153), `trial` (not for SH_WRF), and `cls_wrf` (needs `wfOth > 0`, which contradicts `.`). The end-of-run `hub data changed 0` (L1450) stands. This is a printing or counting question for the rig author to look at; I could not explain it from the source.

### 6. Arm B: SETQ block (L1269-L1369)

- Controls clean: NOP-for-RDFAST, waiting, and 6 NOPs (d = 16) all `.` with nothing changed (L1272-L1284).
- d = 4, 6..15 released trials either complete as `P` (long 0 the primer, longs 1..7 the seed) or `H` (no DONE within 1 ms), with cells where `ar ≡ af (mod 4)` giving P and the others H (e.g. L1294 rows `PHHHPHHH HPHHHPHH ...`). That agrees with EF-087 (af0/ar0 and af0/ar4 P; af2/ar0, af1/ar3 hang). Positive control `4 of 4 - RIG OK` (L1516).
- Released-cell totals (P + H + X, per rep): d4 64 (46 H + 15 P + 3 X), d6 64, d7 64, d8 64, d9 56, d10 48, d11 40, d12 32, d13 24, d14 16, d15 8, d16 0 (L1289-L1344). From d = 9 they equal the single-read counts at the same gap (56, 48, 40, 32, 24, 16, 8, 0) and the same af rows are clean (d9 L1309 row 2 `........`). At d = 4, 6, 7 the block read releases more cells than the single read (64 against 54 for k1, 61, 63). At d = 8 equal (64).
- Every P and X trial changed two cog registers (`registers changed 2, first $000 was $FB9D_D485 now $0000_0060`, L1287 and every run to d15; counts 36, 32, 32, 32, 28, 24, 20, 16, 12, 8, 4 equal the P+X trial counts). No H trial has a copy, and `no copy` is 0 (the copy is taken by the rig at the end, so H trials simply have none counted). The first X trial (L1290, cell 5) has block `$5A5A_0105 $5A5A_0106 $5A5A_0107 $5A5A_0107` then seeds: more than one long written, not one.
- SETQ-first controls (L1345-L1357): `setq / nop / rdlong` q in 128 of 128 (L1348); `setq / nop / waitx #1 / rdlong` q 128 (L1352); `setq / no-wait rdfast / waitx #12 / rdlong` q 128 (L1356). So in this measuring cog, Q set before a NOP, a WAITX or a no-wait RDFAST did not turn the following RDLONG into a block read. This disagrees with `silicon-doc-text.txt:1181` ("The value written to the Q register by SETQ/SETQ2 will persist until any of these events occur"); see finding candidates.
- SETQ-first cells d = 2, 4, 5 (L1358-L1369): P 86 q 42; P 108 q 20; P 116 q 12; released counts 43, 54, 58 (L1361, L1365, L1369). Per the arm's rule these are released single reads, NOT A BLOCK READ. They equal arm D's NOP-shim reads at g2, 4, 5 (43, 54, 58, L327, L331, L335).

### 7. Arm Q: SETQ2 block (L1370-L1449)

- Controls clean: NOP-for-RDFAST all `.` (L1373, tallies L1374), waiting form all `.` (L1378).
- No-wait at gap 4, 6, 7, 8: every cell X, 128 of 128 trials (L1383, L1389, L1395, L1401); gaps 9..15: `.` then X for 112, 96, 80, 64, 48, 32, 16 trials; gap 16 all `.` (L1448). Released per rep 64, 64, 64, 64, 56, 48, 40, 32, 24, 16, 8, 0 (L1384 .. L1449), the same totals as arm B and arm D at gaps >= 9.
- In every X trial the 8 destination longs held the seed (L1385: `$C3C3_0003` x 8), no hang (not finished 0), and the LUT outside the destination changed: `LUT changed in 128` at d4, 6, 7, 8 with `longs changed 4, first $000 was $0000_0000 now $5A5A_0106` (L1382), later `was $5A5A_010D now $5A5A_0106` (L1388). The printed `$000` is the first changed LUT address (a LUT address, from `integ` lines 1640-1669), and the new values are block-source longs. So a released SETQ2 block read, in this rig, wrote block-source data into LUT addresses other than the destination. Which four addresses, and why `$000`, is unexplained: only the first address is printed. The X class itself means either the destination was not right or a guard changed; I cannot tell from the printed line which.
- This is a raw observation only; the verdict (readings as arm B, vs single read) is gated.

## Draft EF records

None. No question has an accepted reading while the gate fails.

What a fixed re-run needs to confirm before any of these is recorded (each as its own EF, claim as wide as the cases measured):

1. D: the filler premise, MIDWAY at gaps 9, 11, 13, 15 (BETWEEN at 5 and 7), SAFE FROM 16 for the single RDLONG after a no-wait RDFAST, from the full-map D rows.
2. P: ROTATED BY 3 for waitx #1 and ROTATED BY 2 for the NOP shim, read and write.
3. W: W1 lost cells equal the T1 released cells at k = 0..6, ALL LANDED k = 7, 8, W2 ALL LAND at k = 0..8 (the 2304-trial W2 total).
4. F: NONE RELEASED per follower, with the ar = 0 limitation stated; the unexplained `data changed 16` on the WRFAST runs examined first.
5. B: the d-by-d comparison with the single read (superset at d = 4, 6, 7, equal from 9), including H counts.
6. B SETQ-first: Q does not survive a NOP, WAITX or no-wait RDFAST before the RDLONG (single-long read).
7. Q: the SETQ2 release and where the 4 LUT longs outside the destination land (needs the changed addresses printed).

## Finding candidates

(a) Served YAML contradicted, only if the re-run confirms:

- `deliverables/ai/P2/architecture/silicon_errata.yaml:121`, E7 `effect`: *"a write is lost if another hub instruction follows"* (F-653). This run does not settle F-653 even after the fix: W1 follows the write with a RDLONG and W2 with a NOP only; arm F tests followers of the RDFAST, not followers of a released write. A WRLONG, WRFAST, LOCK* or COGINIT after the released write is not measured. A W3 arm with each follower after the write is needed. What the raw rows do show is the loss needs a read-back in every k from 0 to 6 where measured and never occurs with a NOP after (W2), which is EF-086 extended in k.
- Same line: *"a SETQ block read writes one wrong long and can overwrite cog registers, or the cog does not finish"*: the arm B rows agree (2 cog registers changed in each P and X trial, H in the rest). The first X trial writes more than one wrong long (L1290: three of the destination longs show block-source data). A re-run would decide whether "one wrong long" is right.
- `silicon_errata.yaml:121` *"a waiting RDFAST does not wait and the next RFLONG returns $0000_0000"*: not touched by this rig except the follower arm, where every waiting RDFAST run is clean.
- `silicon-doc-text.txt:1181-1187` (source, not served YAML): Q persists. Controls at L1348, L1352, L1356 read `q` (one long), i.e. Q did not survive a NOP, `waitx #1` or a no-wait RDFAST. Check any served YAML that repeats the persistence claim (a `grep -rn -i "persist"` under `deliverables/ai/P2/` for SETQ/Q); I did not run that search, so no served statement is identified yet. This would be a source-versus-silicon conflict and needs its own re-run control (the SETQ-first d = 2 control reproduces it in every cell).

(b) New unplanned discoveries for `feedback_skill_evolution_candidates.md` (planning gap): a gate flag with no TRUE initialiser reported FAIL for 78 verdicts and printed nothing; no source review step checks that every gate flag has an initialiser and that its failure path prints.

## Supersession and agreement notes

- Agrees with EF-084 (map 43, 54, 61, 64, 48, 32, 16, 0, 0 for k = 0..8; reproduced trial for trial in 0A and 0B; k = 0 write-lost map), EF-086 (loss only with a read-back following; k = 0), EF-087 (af0/ar0 and af0/ar4 P; af2/ar0 and af1/ar3 hang; d = 16 right block), EF-088 (g = 16 clean for read and write; the WAITX filler).
- Extends, if accepted: EF-084/EF-086 in k (to k = 6, ALL LANDED from k = 7); EF-087 to every distance 4..16.
- Would supersede nothing in the ledger. It would add to F-653 (read-back versus NOP) but cannot close it, as above.
