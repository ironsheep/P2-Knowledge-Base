# BV-04b second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160307.log` (L = log file line), program `tests/test-bv-04b-hub-exec.spin2`
(S = program line). Group A, bare board, no wires, 2026-12-15, Rev C, N = 1 board. Second reader: every verdict
re-derived from the raw log lines with the program's own pre-registered classes (verdict code S:871-903 G,
S:998-1015 and S:1056-1063 Q, S:1193-1238 S; engines S:1240-1424).

**Order kept.** Written without opening `CF/analysis/BV-03.md`, `BV-04a.md` or `BV-04b.md` (none existed in the
`analysis/` listing when I started; I read no other reader's script). The form came from `BV-15-second-read.md`.
Standards read: AUTHORITATIVE-SOURCES §1.5.2 to §1.5.5.

**Method.** Script `/tmp/claude-1000/s/525132025012/scratchpad/s2/s2_bv04b.py` (run with `python3 -I <script> <log>`)
parses the printed raw values and recomputes classes. A "label" means the program printed a leg as `held`
without printing the raw values behind it.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line (L81) | `--- end of report: 60 lines above ---`, whole, one line |
| Report lines from the `=== BV-04b` title (L21) to the line before L81 | L21..L80 = 60, contiguous, all `Cog0` (script) |
| N against count | 60 = 60: **matches** |
| `Cog0  ` lines in the log | 67 = 5 loader + 60 report + L81 + L82 (script) |
| Truncation | no `[CUT]`; longest report line 246 characters against LINE_MAX 400 |
| End marker | `=== END ===` L82, then the runner's shutdown lines |

LOG TAIL LOST does not apply. Only run 1 is printed for the G1, G2, Q and S cells; runs 2 and 3 are labels.

---

## 1. Arm G, g4-15 getptr-hub-code

**Raw lines:** L32-33 (buffer, control), L34-36 (legs, sub-reading), L37-40 (G1), L41-48 (G2), L49-52 (legs and
controls), L53, L54.

**Controls and legs (script)**

- Buffer `$0000_45C0` >= `$400` and 32-byte aligned; B = 17772 = `$456C`, long aligned. Held.
- + leg: raw GETPTR `$0000_4578` - B = 12. Held. Reads of longs 0, 1, 2 are a label.
- - leg: v0, v1 = `$3C00_0000`, `$3C00_0001`; the G2 template longs are the code longs `$F544_66xx` and no B long
  (top byte `$3C`) matches them at any placement (script; the program's own match, S:791-793). Held.
- Sub-reading (not a gate): raw GETPTR before any read `$0000_456C` and eight NOPs later `$0000_456C`, both
  equal to B, so 0 and 0: EQUAL. Matches arm P's "before any read 0" in BV-04a (L36-41 there).
- Controls "G1 reached the MOV", "G2 returned through the RET at C + 4 (marker 0)": labels.

**Re-derivation (script).**

- G1: d = GETPTR - A is 4 in all 32 printed cells (4 entries x 8 placements), run 1. FIXED-OFFSET, d = 4.
  The cog's own GETPTR after the return is 16 in all 32 cells.
- G2: at all eight placements v0 = `$F544_6601`, v1 = `$F544_6602` (S field 1 and 2, the template's `OR vr_m,#1`
  and `OR vr_m,#2` longs), i = 2, GETPTR - C before 8 and after 16. i = 2 is C + 8, C + 12: the two longs after
  the CALL (C) and the RET (C + 4). The pointer moved by 8 bytes, the two longs. HUB-LONGS-AT-C, i = 2.
- **Reproduced** (L53, L54).

**Self-consistency of the two readings.** In G1 the GETPTR in hub code reads its own address + 4 (the next
long), and after the RET back to cog (at A + 8) the cog's GETPTR reads A + 16 = the RET's address + 8. In G2 the
GETPTR in the cog routine, entered by the CALL at C, reads C + 8 = the CALL's address + 8. Leaving hub code by
a CALL or a RET leaves the pointer eight bytes past the instruction in both. G1 and G2 leave hub code by
different instructions, so this cross-checks the values, not the cause.

**Alternative paths.** G1's d being the same at four entries (0..3 NOPs) and eight slices excludes a value that
tracks FIFO fill state. Only run 1 is printed (runs 2, 3 label). B and the template tags are one pattern each
(header). G2 has no reading of absence: the - leg shows the longs read in G2 are the code stream, because B's
longs are absent from the template.

Verdicts: G1 **FIXED-OFFSET** (GETPTR in hub code = its own address + 4); G2 **HUB-LONGS-AT-C**, i = 2. VOID: no.

---

## 2. Arm Q, g2-1 ret-slow-into-hub

**Raw lines:** L56-58, L59-60 (+ leg), L61-65 (RDLONG), L66-70 (WRLONG).

**Controls and legs (script)**

- Copy of hq_e at `$0000_4840`, `$400` or above, long-aligned (mod 32 = 0). Held.
- + leg: P(w) = `18 17 16 15 14 13 12 11`, eight distinct values, range 11..18 (L59). Held. Note: P + 4 + w =
  22 at every w, so t1 - a is the same 22 clocks whatever w: the return lands at one fixed slice time and P
  varies only because the WAITX length does. The leg (two or more values) therefore holds by construction of
  that lock, as well as by the CSV range 11..18 it quotes.
- - leg: X_sep = 22 at every k for RDLONG (X_sep - 2 = 20) and 20 for WRLONG (18); the band is 13..20. Held, but
  RDLONG's 20 sits on the upper edge of the band (no margin).
- D2: R' takes 8 values over k for each access (RDLONG `16 15 14 13 12 11 18 17`, WRLONG `10 9 8 7 6 5 12 11`).
  Held.

**Re-derivation.** add(k) = 14 at all eight k (RDLONG) and 12 at all eight (WRLONG). Lowest P is 11: add is not
below it (no OVERLAP); add is one value and <= 18: NO-OVERLAP, for both. **Reproduced** (L65, L70).

**What the raw values add.** X_sep - add = **8** exactly for both accesses (22 - 14, 20 - 12). The return inside
the access (`_RET_`) completes 8 clocks (one hub rotation) sooner than the separate `GETCT b` + `RET`, whose
two extra GETCT clocks push the return past its slice. The program's rule compares add(k) with P's whole 11..18
range, which is itself the span of one rotation, so any add from 11 to 18 reads NO-OVERLAP. The verdict text says
exactly that ("one hidden in the wait for a hub slice (up to 7 clocks) is not resolved"). The raw values show
that the return here is slice-locked, and that the `_RET_` lands earlier than the separate return by a full
rotation; whether the earlier landing is overlap with the access or only the two-clock shift of the start phase
is not decided by this arm.

**Alternative paths.** (1) The 8-clock shift above. (2) A return that depends on the access type: RDLONG 14, WRLONG
12; the same 2 clocks separate their X_sep (22, 20), so it is the access's end phase, not the return. (3) One
scratch address and the hub phase fixed by `rdlong` + WAITX k; run 1 printed, runs 2 and 3 are labels.

Verdicts: RDLONG **NO-OVERLAP** (add 14); WRLONG **NO-OVERLAP** (add 12), each as "no overlap that shortens the
return that this arm can resolve". VOID: no.

---

## 3. Arm S, g4-23 self-modifying-hub

**Raw lines:** L71-73 (buffer, control), L74-75 (+ and - leg values), L76 (run 1 row string), L77-79, L80.

**Controls and legs.**

- Buffer `$0000_4700`, mod 4 = 0, mod 32 = 0, `$400` or above. Held.
- + leg (N = 64, NEW at every k): last trial's marker 2 (NEW). Only the last trial is printed; the all-k, all-run
  claim is a label.
- - leg (cog MOV patching the very next instruction: OLD runs): marker 1. Held.
- Control (every trial reported, patch landed): label.

**Re-derivation (script).** The run-1 row string for N = 1..40 is `OOOOOOOOOOOOOOOOOOOONNNNNNNNNNNNNNNNNNNN`: 20 O
then 20 N, no M or X. No "run 1, N .., k = 0..7" line is printed, which the program prints only for an M or X
row (S:1186-1192), so none occurred. Smallest N not O = 21, largest N not N = 20: highOld 20 < lowNew 21 with
no mixed row: STEP, old for N <= 20, new from N = 21. **Reproduced** (L80).

**Alternative paths.** One buffer address and alignment (printed). Only NOPs fill the gap and the WRLONG is the
only write (header). The boundary (21) is two longs beyond the `cogs + 11` = 19 of SD:3015 quoted by the header;
the arm is not pre-registered against 19, so it does not contradict it, and the log does not say why 21.

Verdict: **STEP (old for N <= 20, new from N = 21, at every hub phase)**, at this buffer. VOID: no.

---

## 4. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| G g4-15 G1 | FIXED-OFFSET, d = 4 | yes | no |
| G g4-15 G2 | HUB-LONGS-AT-C, i = 2 | yes | no |
| Q g2-1 RDLONG | NO-OVERLAP (add 14, within 11..18; unresolved overlap in the slice wait) | yes | no |
| Q g2-1 WRLONG | NO-OVERLAP (add 12, within 11..18; same caveat) | yes | no |
| S g4-23 | STEP, N 20 -> 21 | yes | no |

**VOID list:** none.

**Points where I could not reproduce a printed value:** none. Printed only as labels, so not re-derivable: the
+ leg's longs 0, 1, 2 and the G controls; arm Q's runs 2 and 3; arm S's + leg for every k and run and its landing
control; the cell-for-cell agreement of runs 2 and 3 in G1, G2 and S.

## 5. NOT CHECKED

- Recompile and the built binary's size and hash (not in the log). That the source at HEAD is the version built
  was taken from the task statement.
- That the log came from the intended build and load (operator statement).
- Whether the 8-clock difference between `_RET_` and the separate return (section 2) is overlap: no leg varies
  the start phase of the separate return.
- Another buffer address or alignment for arm S and arm G; a hub-exec fault was not observed, and nothing in this
  log says a fault could not occur elsewhere.
- Any run beyond N = 1 board; repeated identical runs show stability, not coverage (§1.5.5).
