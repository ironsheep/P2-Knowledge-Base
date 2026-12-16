# BV-02b second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160426.log` (L = log file line), program `tests/test-bv-02b-lut-end.spin2`
(S = program line). Bare board, no wires, 2026-12-15, Rev C, N = 1 board, one arm (H, g4-9, what a cog executes
after LUT $3FF). Second reader: the verdict re-derived from the raw log lines with the program's rules (class
S:477-509, arm and verdict S:511-583, engine S:589-686).

**Order kept.** The analysis folder held only the BV-15 files when I listed it at the start; I did not open
`BV-01.md`, `BV-02.md` or `BV-02b.md`. I read `BV-15-second-read.md` as the form only.

**Method.** Source first, then log, then
`/tmp/claude-1000/s/525132025012/scratchpad/s1/recompute-bv01-02-02b.py` (run as `python3 -I`); its BV-02b
section printed PASS for every check and no DIFF. The cog address of `vh_cloop` ($32 = 50) was counted by hand from
S:611-662 (the 50th instruction from `elut`), and agrees with the printed IRET1 $0000_0032 of the cog-loop leg.
Files written: the script and this file.

---

## 0. Log integrity (this program may run into hub execution)

| Check | Result |
|---|---|
| Closing line (L73) | `--- end of report: 52 lines above ---`, whole, on one line |
| Report lines from the `=== BV-02-b` title (L21) to the line before L73 | L21..L72 = 52 lines, no gap, no foreign line between |
| N against count | 52 = 52: **matches** |
| `Cog0  ` lines in the whole log (`grep -c`) | 59 = 5 loader and boot lines (L13-15, L19-20) + 52 + L73 + L74 |
| Truncated lines | `grep -c -F "[CUT]"` = 0 |
| End marker | `=== END ===` L74 at 16:04:27.994, 0.16 s after the title line; no hang, no "(an engine cog did not report done...)" line |
| Hub or cog 0 disturbed | no: the report path lived, every one of the 21 engine runs reported (`reported 1`), so cog 0's printing, the block and the hub mark were intact |

LOG TAIL LOST does not apply, and neither does the program-side meaning of a missing end line (the arm did not
take cog 0 or the hub with it).

---

## 1. Controls and legs, from raw values

Kind numbers follow S:174, `#1, KH_LAND000, KH_LAND200, KH_NORMAL, KH_ISR, KH_TRAP`: 1 LAND000, 2 LAND200,
3 NORMAL, 4 ISR, 5 TRAP. Kinds 1 to 4 are cross-checked by the legs below (each leg's printed kind is the one its
name needs); kind 5 is not produced by any leg.

| Leg (rule) | Raw, runs 1, 2, 3 identical | Result |
|---|---|---|
| + JMP $000: path (reported, reach 1, mark 1), kind 1, PB $001 | reported 1 kind 1 reach 1 PB $0000_0001 mark 1 (L30, L44, L58) | held |
| + JMP $200: kind 2, PB $201 | kind 2 reach 1 PB $0000_0201 mark 1 (L32, L46, L60) | held |
| + fill's self-jump at $3FF: kind 4, IRET1 $3FF | kind 4 IRET1 $0000_03FF reach 1 (L34, L48, L62) | held |
| + JMP to a cog self-loop: kind 4, IRET1 = `vh_cloop` | kind 4 IRET1 $0000_0032 = 50 = `vh_cloop` (L36, L50, L64) | held |
| + JMP to a hub self-loop: kind 4, IRET1 >= $400 | kind 4 IRET1 $0000_18EC reach 1 (L38, L52, L66) | held |
| - JMP to a cog routine, INT1 off: kind 3, PB 0 | kind 3 IRET1 0 PB $0000_0000 reach 1 mark 1 (L40, L54, L68) | held |
| control: the arm reported or its mark landed | reported 1, mark 1 (L42, L56, L70) | held |

All seven held in all three runs: reproduced (the held lines L31, L33 ... L71 agree). The legs show the rig can
see a landing at cog $000, at LUT $200, in the filled LUT, in a cog loop and in a hub loop, and that with INT1 off
the catcher stays silent.

---

## 2. The arm, from the raw lines

Arm rows (L42, L56, L70), identical in all three runs: `reported 1 kind 5 IRET1 $0000_0000 reach 3 PB $0000_0000
mark 1`.

- reach 3: the arm's `$3FF` MOV (`mov vh_reach,#3`) ran; `vh_reach` is 0 at start and the legs read 1, so 3 is not
  a stale or leg value.
- mark 1: the hub mark from LUT $3FE landed (the block is cleared before every run, S:257-260, so it is not a
  leftover).
- reported 1, kind 5: the engine reported through `vh_trap`, the routine only a RET-class long run without a CALL
  (or a stray jump to its address) reaches; IRET1 = 0 (no interrupt entry) and PB = 0 (no CALLD trace).
- Class by the rule S:490-509: the engine reported; reach = 3 and the mark are present; kind 5 is none of
  LAND000 with PB $001, LAND200 with PB $201, or ISR; so it falls to the last branch, **OTHER** (class 6). Three
  runs the same, so kCls = 6 (not mixed, not 9).
- Printed verdict: `OTHER - INCONCLUSIVE (raw above)` (L72): reproduced.

Reading the evidence, within what the log shows:

- **Excluded for this board and program:** a wrap to cog $000 or to LUT $200 (either would have run the CALLD that
  leaves PB $001 or $201, and then landed with kind 1 or 2; PB is 0); a landing that loops in place anywhere (a
  loop is caught by INT1 at the CT1 target, 100 clocks after the stamp: kind 4, not seen); a landing that falls
  through into hub code that loops.
- **Not shown:** where the cog went. The log does not say which long, at which address, ran the RET-class
  instruction, how many instructions ran first, or whether hub RAM was fetched at all. The kind is a class of
  endpoint, not a trace.
- STALLI kept INT1 out once `vh_trap` was reached; reaching it before the CT1 target (100 clocks after the stamp,
  of which the path to `$3FF` is about 34 by the header) means the unknown path ended within about 66 clocks.

---

## 3. Alternative paths the controls do not exclude

1. **The TRAP path has no positive leg.** No leg runs a RET-class long without a CALL and reads kind 5, so "kind 5
   = a RET popped the pre-stuffed stack" rests on the program's code (`push #vh_trap` x 8, S:640-641, and
   `vh_trap` the only writer of KH_TRAP), not on a leg that shows the rig reports it. Since the pre-registered
   outcome for kind 5 is OTHER either way, the verdict does not depend on it.
2. **A path into cog $000 or LUT $200 that reaches STALLI inside 100 clocks** would read as the wrap; none did, and
   this is the header's own "not excluded" (S:116-120).
3. **Hub-exec garbage overwriting cog registers** (S:120-121) cannot be told from a clean fall-through by this
   log; the legs and the report path were intact, which is all it shows.
4. **Repeats.** Three identical runs on one board show stability under one condition and cannot remove a shared
   interpretation error (§1.5.5). The arm ran from one fill (LUT $201..$3FB self-jumps, $200 a CALLD) and one
   $3FF value; a different fill or $3FF content could change what the cog reaches.

The result supports: "on this board and this program, after the arm's `$3FF` MOV the cog reached a RET-class
instruction without a CALL, did not pass cog $000 or LUT $200, and was not held in a loop". It does not support
"execution wraps to ..." or "continues into hub", and the program does not claim either.

Verdict: **OTHER, INCONCLUSIVE** (the arm's pre-registered unclassified outcome, kind 5 = TRAP), printed verdict
reproduced. VOID: no (legs and control held; the arm completed, reported and printed its raw values; the result is
a measured outcome outside the named readings, not a rig failure).

---

## 4. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| Log integrity (N 52, END, no cut, no hang) | intact | yes | no |
| + JMP $000 leg | held | yes | no |
| + JMP $200 leg | held | yes | no |
| + fill self-jump leg | held | yes | no |
| + cog-loop leg | held | yes | no |
| + hub-loop leg | held | yes | no |
| - JMP cog routine leg | held | yes | no |
| control (arm reported or mark landed) | held | yes | no |
| H g4-9 lut-end | OTHER (kind 5 TRAP), INCONCLUSIVE; 3 of 3 runs the same | yes | no |

**VOID list:** none.

**Points where I could not reproduce a printed value:** none. The class, the kind numbers, the cog-loop address,
the report count and the hub-loop IRET1 range recompute.

## 5. NOT CHECKED

- A recompile and the built binary's hash (no hash in the log).
- That the log came from the intended build and load.
- What the cog executed after `$3FF`: the log has no trace of it (section 2).
- The hub address $18EC of `hx_loop` (printed IRET1 of the hub-loop leg) against the image's layout; the leg only
  requires >= $400.
- A positive leg for kind 5 (none exists).
- The Silicon Doc line numbers the program cites (:339-341, :351, :360).
