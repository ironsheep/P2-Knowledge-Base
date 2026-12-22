# BV-31 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-155906.log` (L = log file line), program `CF/tests/test-bv-31-e7-followers.spin2`
(S = program line). Bare board, nothing attached, 200 MHz, N = 1 board, 2026-12-22. Second reader.

**Order kept.** Sections 0 to 6 were written before `CF/analysis/BV-31.md`, the retrospective or the first reader's
scripts were opened; the comparison is the last section.
**Method.** Script `/tmp/claude-1000/s/339677076628/scratchpad/second585/bv31.py` (`python3 -I`): line count, cell
codes per row, and set comparisons of the k = 0 maps.
**Build.** `sha256sum CB/bench/build/test-bv-31-e7-followers.bin` =
`a12d86c2bc7ce68659375972ba72fa144bff8b96eafff55c8b34dc1634a911ab`.

## 0. Log integrity
L19 download completed; L109 `=== END ===`. Lines from the title (L21) to L107 = 87; L108 prints 87. Match.

## 1. Pre-registered outcomes and class rules
S:92-103; rules S:880-964, codes S:588-616. Per follower and k: LOST / LANDED / SPLIT; WRS: SECOND-LAST /
FIRST-LAST / BOTH-LOST / SPLIT; OTHER (any cell `x`); INCONCLUSIVE.

## 2. Legs and controls, from the rows
| Leg | Needed | Log | Result |
|---|---|---|---|
| + RB k=3 | W1 L 64 of 64, every rep | L33: L 64 64 64 64 | holds |
| - NOP k=3 | landed 64, every rep | L34-L35: d 64 per rep, register untouched 256 | holds |
| k=7 | RB N 64, NOP d 64 | L67: N 64 x 4; L69: 64 x 4 | holds |
| k=0 | NOP d 64; RB L or R, one per cell | L52, L50: L 43, R 21 per rep, no other | holds |
| rig | image and canaries unchanged, no cog left | L82 | holds (counts printed, "unchanged" is a label) |

## 3. Verdicts re-derived
| Follower | k=3 | k=0 | k=7 |
|---|---|---|---|
| RDO (RDLONG other long) | LOST 64 (L36) | SPLIT d 21 l 43 (L53) | LANDED (L70) |
| WRS (WRLONG same long) | **OTHER**, x 64 (L38) | **OTHER**, x 43 f 21 (L55) | SECOND-LAST (L72) |
| WRO (WRLONG other long) | LOST 64 (L40) | SPLIT 21 / 43 (L57) | LANDED (L74) |
| RDB (RDBYTE same long) | LOST 64 (L42) | SPLIT 21 / 43 (L59) | LANDED (L76) |
| RFL (RFLONG) | LANDED 64 (L44) | LANDED 64 (L61) | LANDED (L78) |
| BLK (SETQ #7, RDLONG) | LOST 64 (L46) | SPLIT 21 / 43, h 72 (L63-L64) | LANDED (L80) |

All agree with L90-L107. Script: at k = 0 the lost cells of RDO, WRO, RDB and BLK are exactly RB's W1 L cells
(SAME-CELLS-AS-RB); WRS's `x` cells are those same 43 and its `f` cells the other 21.

## 4. The two items singled out
**WRS at k = 3 and k = 0 gives no reading of what the long held.** `x` is one letter for two different things
(S:598, S:528-530): the settled long was none of NEW2, NEW, OLD; or cog 0's own read of a target differed from the
measuring cog's settled read. No value is printed for WRS (S:582, L39, L56). The log cannot say which, nor the value.
It can carry only this: in exactly the cells where the same load released the write, this follower's trial did not
end in any of the three named states read consistently, in all 4 repetitions; in the other cells (and at k = 7)
NEW2 was the settled long. It cannot carry that NEW was lost, that NEW2 was lost, or any "merge" of the two.
The row stays open; a re-run needs both raw reads printed.

**WRO's O2 (the follower's own target still OLD2).** A printed sub-reading, never gated (S:101-103).
- k = 3: O2 256 of 256 (L41), with `l` in all 256 trials, so every trial lost both writes' effect: neither target
  changed. No `x` in the row, so cog 0's own reads of both targets matched the measuring cog's (S:528).
- k = 0: N2 84, O2 172 (L58). The counts equal 21 x 4 and 43 x 4, but the log does **not** pair a trial's O2 with its
  cell. "The second write failed in the released cells" is an inference from equal counts, not a reading.
- The path can read a landed second write: N2 256 at k = 7 (L75) and 84 at k = 0. No pre-registered leg gates it.
- It does not say why the second write did not land, or whether it went to another address: the damage check covers
  the stream, table, block source and primer only (S:365-381).

## 5. Attack, and what is not shown
- *The loss comes from the program's tail or the COGSTOP, not the follower.* The NOP row has the same tail and lands
  64 of 64 (L34). Finished trials settle and read before they stop.
- *Cells happen to lose whatever follows.* Excluded by NOP, RFL and the k = 7 row.
- *The write went to a wrong address.* Not excluded for addresses outside the checked regions; "lost" means the target
  kept OLD.
- *`h` trials (72, BLK k = 0).* Coded from cog 0's reads; a lost write there is not told from one the `COGSTOP`
  dropped. The log does not print which cells they are, so it does not say how many of BLK's 43 `l` cells rest on
  `h` trials. The set still equals RB's, and RB finished in every trial.
- *RFL "released then landed".* Rests on the premise that release is fixed before the follower runs, read from RB's
  row in the same load (S:74-76). It is inference, as for NOP; the program states it so.
- *BLK.* The block `RDLONG` is the second instruction after the write. Its LOST at k = 3 shows a hub read one
  instruction later still costs the write. The log cannot separate a cost by the `SETQ` from a cost by the read.
- *Printed sub-readings* (what the follower read: RDO sentinel at k = 3, primer 84 at k = 0; RFL stream long 172 and
  other 84 at k = 0) are aggregate counts; no cell pairing.

**Does not show:** k = 1, 2, 4, 5, 6; byte, word or FIFO writes as followers; a second follower; hub execution;
another primer phase.

**EFs.** EF-207 (W1 and W2 at k = 0, 3, 7: reproduced; its "a follower other than same-long read or NOP" gap is filled
for five followers, not for a same-long write). EF-084, EF-086 (reproduced; EF-084's "lost if another hub instruction
follows" now read: true for `RDLONG` and `WRLONG` of other longs, `RDBYTE` of the same long and a `SETQ` block read;
`RFLONG` did not cost it). EF-211 (its "a follower after a released write" was not tested: now tested). EF-087,
EF-210 (BLK's unfinished cogs are consistent; not a re-measurement, the block read here follows a released write).
`silicon_errata.yaml:121` "a write is lost if another hub instruction follows": `RFLONG` is the one tested case where
a FIFO instruction following did not lose it.

## 6. Claim sentence
"After a no-wait `RDFAST`, a `WRLONG` released at gap k = 3 (and in the 43 released cells at k = 0) was lost when
followed at once by an `RDLONG` of another long, a `WRLONG` to another long, an `RDBYTE` of the same long, or
`SETQ #7` + `RDLONG`; it landed when followed by `RFLONG`, as with `NOP`. What a second `WRLONG` to the same long
leaves is not established."

NOT CHECKED: recompile; the rig review; the template timing against the CSV; other boards.

## 7. Comparison with the first read (`CF/analysis/BV-31.md`, opened after sections 0 to 6)
| Follower | First read | Mine | |
|---|---|---|---|
| RDO, WRO, RDB, BLK | LOST (k=3), SPLIT (k=0), LANDED (k=7) | same | AGREE |
| RFL | LANDED at every k | same | AGREE |
| WRS | void, no value read | same | AGREE |

Same recomputed cell sets. Their three meanings of `x` are my two with "cog 0 differs" split by target; no
disagreement. On their question whether the WRS map is recorded: it may be noted as a location only ("the `x` cells are
the released cells; what the long held is not established"), not as a finding about the long.
WRO O2: AGREE (recordable as a printed-only sub-reading beside the verdict; the k = 0 counts are unpaired).

**Draft wording that claims more than the log shows.**
- "a released `WRLONG` is lost when the next instruction is ..." states a rule with no scope. Accept: "at k = 3, and in
  the 43 released cells at k = 0, on one board, the `WRLONG` was lost when ...; at k = 0 the `SETQ` form left 72
  trials unfinished, so a loss there is not told from a write dropped by the `COGSTOP`".
- "an `RFLONG` next does not lose it": accept "did not lose it".
