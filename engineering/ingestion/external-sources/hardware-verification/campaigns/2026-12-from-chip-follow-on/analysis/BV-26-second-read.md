# BV-26 second read (AUTHORITATIVE-SOURCES §1.5.3)

Two programs: the terminal check `CF/tests/test-bv-26-0-nodebug-canary.spin2` (log `CB/bench/logs/headless_261219-132811.log`,
.bin sha256 `7f8fe9aed6c44e50...91391`, 6,408 bytes; "CL" = its log line) and the measurement
`CF/tests/test-bv-26-nodebug.spin2` (log `headless_261219-132813.log`, sha256 `b785a58c0a4f70ed...c8c54`, 13,460 bytes;
L = its log line; S = its program line). Bare board, no wires, 2026-12-19, Rev C, N = 1 board, engines in cogs 1 and 2.
VO-J-184 is answered by the second only. Second reader: every row re-derived from the printed values with the program's
classes (S:98-110) and legs and controls (S:124-137).

**Order kept.** Written before opening any first-read file in `CF/analysis/`. Form from
`CB/analysis/BV-04b-second-read.md`. Method: `/tmp/claude-1000/s/184978638686/scratchpad/second-a/s2_bv26.py`
(`python3 -I <script> <log>`) reads the 36 failing-row, 18 cancelled-row and 18 `+ leg` lines and the pool lines. A "label"
is a leg printed only as `held`; here the failing rows, the cancelled (`- leg`) rows, the `+ leg` rows and the AS FOUND
pool line print raw `C` and `D`, so those have values behind them; the four controls on each arm are printed only as
`held` (the lock record, `C 0 to 1`, state and query values are partly raw elsewhere, see 2).

---

## 0. The canary (terminal check, no VO row)

Its log: download completes at CL18 (13:28:12.435); `.` (the loader's character) CL19; an empty line CL20 at 13.443, 1.008
s later (STARTUP_MS 1000, then CR LF); `=== END ===` CL21 at 13.554, 111 ms after the empty line (GAP_MS 100 plus the
characters; host stamps, not wire time); `End marker "=== END ===" detected` CL22. No other text and no `Cog0` line after
the download: the log holds no line of text from the program but the marker (header S:47-48). Class: **END FOUND**: the
headless terminal at 2,000,000 baud receives plain text from P62 and acts on the marker. The - leg (a program that never
sends the marker is not reported finished) is held elsewhere (the header names `PILOT-RESULT.md:15`, not in this log).
Limit: this shows the report path, not the chip; it gates nothing, and it is not a hardware result.

## 1. Log integrity of the measurement

| Check | Result |
|---|---|
| Closing line L192 | `--- end of report: 171 lines above ---`, whole |
| Lines from `=== BV-26` (L21) to L191 | 171, contiguous: matches N (script) |
| End marker | `=== END ===` L193, then `detected` L194; `* Hi! from FLASH *` L15 |
| Truncation, `RIG FAIL`, `did not answer`, `cog 0 stopped` lines | none; longest line 237 with stamp, LINE_MAX 480 |
| Report is plain serial | no line after the download starts with `Cog0` (script); the report text follows a 1 s idle and an empty line (L20) |

Script counts: 36 failing-row lines (6 arms x 2 cogs x 3 runs), 18 cancelled-row lines, 18 `+ leg` lines. 3 runs, all
read to the end (`--- RUN 3 of 3`, L134; verdicts L185-L191).

## 2. Arms F, O, L0, L6, H15, H6 (VO-J-184)

**Rows.** In every one of the 36 failing rows: WC form, PA and PB, `C 1 D $0000_000F` (L37, L38 and so on); no-WC form,
`D $0000_000F (C 0)`, both presets. Script: no row deviates. Both presets ($5A5A_0B0B and its complement $A5A5_F4F4)
give `$F`, so every bit of D was written, in both cogs, in all 3 runs: **D-F**. The class rule (S:101-102) is met in
every arm; the over-the-arms line L191 (D-F IN EVERY STATE) reproduces. No D-UNCHANGED or D-OTHER row exists.

**Legs (raw).** `- leg` (cancelled LOCKNEW, condition false): D = its preset, `C` = its preset, every cog, form, run
(L39: `0 $5A5A_0B0B ... 1 $A5A5_F4F4`, script: 0 deviations). `+ leg` (lock 9 returned, LOCKNEW): `C 0 D $0000_0009` in both
forms, both cogs (L40, script 0 deviations). So a written D is seen and an unwritten D would be seen. Controls: pool
(`%1111111111111111` printed at the head of every arm, e.g. L36, in all 18); the failing LOCKNEWs read `C 1` (raw in the rows);
state (printed `lock 15 handed to cog`, L36 F: cog 1; L44 O: cog 2 and on); `held` query (L68: H15 lock 15 `C 1 D $2` =
cog 2; L76: H6 lock 6 `C 1`); the pool-as-found line (L35, L85, L135): `LOCKNEW in A gave 0 1 ... 15` then `C 1 D $F`,
nothing missing. That line also shows lock 15 was **free** at program start: a build holding lock 15 for the debugger
would have left A with 0..14 and a 15 in the not-handed-out mask. That is a second, program-side sign of "no debugger",
independent of the arbiter's rebuild.

**States varied (script).** Lock handed out last: 15, 15, 0, 6, 9, 9; lock 15's owner: cog 1 (F) or cog 2 (all others);
lock 15 held by LOCKTRY (H15) or not; lock 6 held (H6). D = `$F` in all.

**Could anything but the failing LOCKNEW have written `$F` to D?** From the engine (S:1133-1173): `e_d` is loaded from
the command's preset (`rdlong e_d, MB_D`) at every command, then written only by `locknew e_d {wc}` (the two `under test`
longs), `cogid e_d` (HELLO and STOP, never in a row), `lockrel e_d wc` (the query, which gives the holder's id, run between
the failing rows and the cancelled rows, never inside a row); `wrc e_c` writes C. The result is rewritten into
`MB_RD` every command before the command word is cleared, so a stale `$F` would show only if the LOCKNEW were
cancelled, and the cancelled rows (after the failing rows, same cog) come back with the preset (L39). The presets are
not `$F`. So the `$F` came from the LOCKNEW that failed (`C 1` in the WC rows). In the no-WC rows C is not written, so
"failed" there rests on the pool being full, which the WC rows of the same cog read just before (not a printed value
beside the no-WC row itself).

**Is "the failure value is `$F`" separable from "the highest lock number"? No.** LOCKNEW fails only with all 16 locks
allocated, so the highest allocated lock is always 15 = `$F`; this is also COGINIT's failure value (S:23-25, :148-150
state it). This program separates `$F` from the last lock handed out, from who owns lock 15, from lock 15 or lock 6
being held; it cannot separate `$F` from "15, the highest number", from "number of locks minus one", or from a constant.

Verdicts: F, O, L0, L6, H15, H6 each **D-F** (3 of 3 runs, both cogs, both presets); over the arms **D-F IN EVERY STATE**;
no-WC sub-reading D-F with its legs held. VOID: none.

**Narrowest claim.** On Rev C silicon (N = 1), in an image with no debugger (lock 15 was free at start), when all 16
locks are allocated to the program, a failing `LOCKNEW D WC` writes `D = $0000_000F` over two complementary presets and
sets C = 1, in two different cogs, in six pool states (last lock handed out 15, 0, 6 or 9; lock 15 owned by cog 1 or 2;
held or not), 3 of 3 runs; the form without WC also writes `$F` (C unwritten). **Limits:** the value cannot be told from
"the highest lock number" or from a constant; one clock rate, cog execution only; one board; no state with fewer than 16
locks allocated (a LOCKNEW fails only then).

## 3. Summary

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| Canary | END FOUND | yes (no printed class; terminal line CL22) | no |
| F, O, L0, L6, H15, H6 | D-F, each | yes (L185-L190) | no |
| Over the arms (WC form) | D-F IN EVERY STATE | yes (L191) | no |

## 4. NOT CHECKED

- The exit code of the two loads (the run record, not the log); the canary's - leg in this campaign's run.
- A different pool (a run in which A is not handed every lock), other clock rates, hub phase.
- Any run beyond N = 1 board; identical repeats show stability, not coverage (§1.5.5).

## 5. Compared with the first read

Opened only after sections 0 to 4 were final (`CF/analysis/BV-26.md`). My verdicts were not changed.

- **Per arm: agree.** Canary END FOUND; F, O, L0, L6, H15, H6 each D-F (3 of 3, both cogs, both presets); over the arms
  D-F IN EVERY STATE; no-WC sub-reading D-F; none VOID. The same counts (36 failing rows, 18 groups, 171 report lines).
- Same on separability: `$F` is not separable from "the highest lock number" (all 16 are allocated whenever LOCKNEW fails);
  it is separable from the last lock handed out, the owner of lock 15 and a held lock 15 or 6. Same stale-value
  exclusion by complementary presets and the - leg. Same on "no debugger": the lock-15-free `AS FOUND` line (L35) is a
  sign, the compiler flag and the rebuild are the proof (they say "shown only in part"; I say "a second, program-side
  sign", the same).
- **Statements of theirs my derivation does not support**
  - Section 2: the marker "111 ms later (the program's 100 ms gap plus the CR LF and marker at 2 Mbaud)". Thirteen
    characters at 2,000,000 baud, 10 bits each, take 65 microseconds, so the program's own timing is about 100.1 ms; the
    log's 111 ms (CL20 13.443, CL21 13.554) is 11 ms longer. I attribute the difference to host stamps and do not
    explain it either; the result does not depend on it.
  - Section 7 "Agrees: EF-298 ... here D = $F with all 16 the program's and no debugger": it states a likeness, which
    I also see (same value), but I use no ledger number as agreement in my claim; the two readings differ in whether
    lock 15 belonged to a debugger, which this arm exists to change.
- Exit codes (`run-summary.md:583, :585`): neither of us derived them (mine NOT CHECKED).
- Their section 4 (the query's D for an unheld lock `$0` in run 1, `$2` in runs 2 and 3) is true of the printed values
  (L36 against L86); I did not examine it and it is not a gate in the program.
- **Was I wrong anywhere?** No difference of verdict, count or value found.
