# BV-31-2 second read: the two WRLONG followers (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-164129.log` (L = log file line), program `CF/tests/test-bv-31-e7-followers-2.spin2`
(S = program line). Register VO-J-200, the WRS and WRO rows. Bare board, no pins, 200 MHz, one board, 2026-12-22.

**Order kept.** Sections 0 to 3 were derived, and the verdicts recorded in the reader's scratch, before `BV-31.md` was
opened; the comparison is section 4.
**Method.** Scripts in `/tmp/claude-1000/s/339677076628/scratchpad/sr589/` (`python3 -I`): `bv31.py` (line count, the 24
row maps, the value tables cell by cell against RB's W1 map), `cmp31.py` (row maps against the first run's log).
**Build.** `bench/build/test-bv-31-e7-followers-2.bin`, 21,207 bytes, md5 `1a4bac23bd5e90be15b917dd5d487c3b`.

## 0. Log integrity and legs
127 report lines counted, 127 stated (L148); `=== END ===` L149. + leg, NOP - leg, rig control and the k = 7 and k = 0
controls held (L118-L122). No trial changed read-only hub data; no third read changed. The 24 row-map lines are
identical to those of the first run (`headless_261222-155906.log`).

## 1. WRS: a second WRLONG to the same long

| k | cells | target after | cog 0 | verdict |
|---|---|---|---|---|
| 3 | 64 (all released) | `$8778_6996` 256 of 256 | same | OTHER-VALUE |
| 0 | the 43 in which RB lost its write | `$8778_6996` 172 | same | SPLIT |
| 0 | the other 21 | `$335C_99A7` (NEW2) 84 | same | (with the row above) |
| 7 | 64 (none released) | `$335C_99A7` 256 | same | NEW2 |

`$8778_6996` is OLD2. **Writes to the target and the other target in one trial, in order:**
1. cog 0: `$EEEE_EEEE` to the target (S:537), before it starts the measuring cog.
2. measuring cog: OLD `$0F1E_2D04` to the target (S:1487).
3. measuring cog: OLD2 `$8778_6996` to the other target, `HUB_W2 + 4ar` (S:1488); then at least 200 clocks.
4. the slot: primer `RDLONG`, no-wait `RDFAST`, k `NOP`s, `WRLONG` NEW `$F0E1_D2C5` to the target, `WRLONG` NEW2 to the
   target (S:1432-1439). Neither write is given OLD2.
5. after the pair the measuring cog writes only the record (S:1496-1500); cog 0 only reads the two targets.

**Rig paths looked for, none found.**
- Settled read: the measuring cog's read, cog 0's read and a read 20 us later agree, so the long in hub holds OLD2.
- Cog 0 set-up: it writes OLD2 only to `HUB_W2`, once, at the start (S:394; no region was refilled, W 0).
- Address slip in step 2 or 3 (OLD2 landing on the target before the slot): the RB rows use the same image and address
  arithmetic and read OLD in the same cells.
- Wrong template, or a changed `c_new2v` or `c_pw`: at k = 0 the same slot, in the same load, stores NEW2 in 21 cells;
  at k = 7 in all 64. The slot differs between gaps only in the number of `NOP`s.

So the value comes from the pair itself: in the released cells one of the two writes, or their interaction, put into the
target a value that neither instruction named. OLD2 is at once the data of the cog's last `WRLONG` before the pair, the
content of register `c_old2v`, and the content of the other long (same slice). The run cannot separate these.

**May be claimed:** on this board and build, k = 3 (64 cells) and the 43 released cells of k = 0, the long held neither
NEW, NEW2 nor OLD, but `$8778_6996`, the value of the cog's last `WRLONG` before the pair; 4 of 4 trials in every cell.
**May not:** which instruction stored it; that NEW never reached hub; "both writes lost" (something was written); that
the stored value is "the previous write's data" as a rule (one value tried); any other follower, width, gap or data.

## 2. WRO: a second WRLONG to another long
Tables: BOTH-LOST 256 at k = 3; BOTH-LOST 172 and BOTH-LANDED 84 at k = 0 (the same 43 and 21 cells); BOTH-LANDED 256 at
k = 7. The first write's reading stands: the target reads OLD, so NEW was not there and nothing else was stored there.
**The second write's does not.** The other long already held OLD2 (step 3), which is also the data of the last write
before the pair. "Never happened" and "stored OLD2" read the same, and section 1 makes the second a live possibility.
The class names SECOND-LOST and BOTH-LOST name a value found, not an event.

**EF-415.** Its printed-only sentence ("that second long kept its old value too") is true as a reading and needs a
companion note: "This does not show that the second write did not happen. The long's old value was also the value of the
cog's last write before the pair, which the same-long follower's re-run found stored in the target; a second write
storing it would read the same." Its "**not shown:** what a second `WRLONG` to the same long leaves" is now answered by
the re-run and should point to the new entry.

## 3. Not shown
k = 1, 2, 4, 5, 6; `WRBYTE`, `WRWORD`, `WFLONG` or `WMLONG` in either place; a third write; a different earlier value,
or none; hub execution; other boards.

## 4. Comparison with `BV-31.md` section 6
Verdicts and counts agree, including "row maps equal the first run's". WRO caveat agrees.

Corrections:
1. "`tests/test-bv-31-e7-followers-2.spin2` (21,207 bytes, md5 ...)": size and md5 are those of the **.bin** in
   `bench/build/`; the source is 63,909 bytes.
2. "the target never held it before (OLD ...)": add "within the trial".
3. "**Consistent with** the follower's write reaching its own address with the data of the last completed write": it
   names the follower, which the next bullet says is not shown. Replace with: "**Consistent with** one of the two writes
   storing the data of the cog's last completed write; other sources of the same value (register `c_old2v`, the other
   long) are not excluded, and which write stored it is not shown."
4. The draft sentence drops the gaps and the old value, and "where a `WRLONG` is released" covers more than was run.
   Replace with: "After a no-wait `RDFAST`, where a `WRLONG` was released (k = 3 in all 64 cells, k = 0 in 43), a
   `WRLONG` followed at once by a second `WRLONG` to the same long left that long holding neither written value nor its
   old value: it held the value of the cog's last `WRLONG` before the two, which had gone to another long. Which of the
   two stored it is not shown; one earlier value was tried (one board, cog execution)."
5. Add the rig-path exclusion of section 1; section 6 does not state it.

Section 4's draft (first run, outside the two rows) still carries the WRO sub-reading: it needs the note of section 2.
