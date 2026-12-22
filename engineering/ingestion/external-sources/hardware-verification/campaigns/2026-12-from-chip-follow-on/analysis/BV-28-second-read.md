# BV-28 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-155849.log` (L = log file line), program `CF/tests/test-bv-28-cog-start.spin2`
(S = program line). Bare board, nothing attached, N = 1 board, 2026-12-22. Second reader.

**Order kept.** Sections 0 to 7 were written before `CF/analysis/BV-28.md`, the retrospective or the first reader's
scripts were opened; the comparison is the last section.
**Method.** Script `/tmp/claude-1000/s/339677076628/scratchpad/second585/bv28.py` (`python3 -I`) counts the report
lines and recomputes arm C from the 42 case lines. Arms G, A, W are read by eye from the raw lines. "Label" = the
program printed `held` without the raw values behind it.
**Build.** `sha256sum CB/bench/build/test-bv-28-cog-start.bin` =
`f30d440b171e711b7e27bfd512076b5e25154e4f6a826da252d8a85e51be7ecb` (the `CF/tests` copy is the same).

## 0. Log integrity
L15 `* Hi! from FLASH *`; L18 download completed; L253 `=== END ===`. Report lines from the `=== BV-28` title (L21)
to L251 = 231; the closing line L252 prints 231 (script). Match.

## 1. Arm C: VO-J-197, VO-J-201 (S:1157-1499)
**Pre-registered** (S:74-107): PASM2 per case STARTED-C0 / STARTED-C1 / NOT-STARTED-C1 / OTHER; Spin2 per case and
form COGNUM / COGNUM-BIT31 / NEGATIVE-NO-START / OTHER; per form BIT31-IS-C / ALWAYS-COGNUM / NOT-SEPARATED /
NEITHER.

**Legs, raw.** + (all cogs busy): C 1, D `$F`, no probe; both Spin2 forms `$8000_000F`, no probe (L132, L153, L174).
- (cogs 1..7 free): C 0, D 1 = probe 1; both forms `$0000_0001`, cog 1 reports (L135, L156, L177). **Control**
(rig flag): label, L194.

**Cases, raw** (L138-L151, L159-L172, L180-L193; 42 lines, script: no mismatch):
- In all 42 the probe reports from cog n after each of the three calls, and PASM2 D after = n.
- PASM2 C = 1 exactly in ALLBUSY n = 1, 3, 5, 7; C = 0 in the other 10 cases; 3 runs alike.
- Both Spin2 results equal `n | (C << 31)` in every case.
- So `$8000_0001`, `$8000_0003`, `$8000_0005`, `$8000_0007` were returned for cogs that started: 4 cases x 2 forms x
  3 runs = 24 results (script).

**Verdict by the class rules** (S:1383-1454, S:1456-1499): VO-J-201 FREE 1..7 STARTED-C0; ALLBUSY odd STARTED-C1,
even STARTED-C0; D COG-ID; ALLBUSY pattern `%1010101` = D0-SEARCH (S:1759), FREE ALWAYS-0. VO-J-197 COGINIT() and
COGSPIN() both **BIT31-IS-C**.

**Attack: a negative result for a named, stopped cog that started.**
- *Was the target stopped before each call?* Before the case, `wait_free()` reads `COGCHK` false on cogs 1..7
  (S:1262); `park()` then starts only the ids in the mask, which excludes n (S:1267, S:1167-1169). Between the calls,
  `probe_of` waits until `COGCHK(n)` is false (S:1224-1225, S:473-475); a failure sets `rigFail`, and the control
  held (L194). Only cog 0 issues starts (parkers, S:1763-1766, start nothing). Stopped before all three: yes.
- *Could a cog already running have made the report?* The probe block is zeroed before each call (S:1240-1246).
  Only `epr` and `sp_probe` write it; each stops itself and was confirmed stopped before the next zeroing. Parkers
  write nothing. A late report from an earlier call is excluded because every earlier target call did report.
- *Is the report from the program just started?* The writer writes `COGID` (S:1772-1773, S:1213) into the block
  whose address that call's `SETQ`/parameter carried. It reads n, the named cog, after a zeroing and with cog n
  confirmed stopped, so cog n was started after the zeroing by the one call made since.
- *Interpreter.* v55 `:1103-1105` runs `setq w` / `coginit x,y wc` / `_ret_ bitc x,#31` for the expression form;
  `:2007-2015` (COGSPIN) sets `x` to `cog | %10_0000` and falls into the same path. PASM2 D after reads n with bit 31
  clear (L145), so the bit 31 in the Spin2 result is the interpreter's `BITC` of C.
- *Not excluded by the log:* the interpreter that ran is the one in the `pnut-ts -d` build; the log does not name the
  compiler or interpreter version, and I did not compare it with the v55 file. The Spin2 call's own C is not read; it
  is inferred from the PASM2 C of the preceding start in the same busy set.

**Answer: yes.** A named, stopped cog can be started by Spin2 `COGINIT(n, ...)` / `COGSPIN(n, ...)` and the
expression still returns a negative value. Seen for n = 1, 3, 5, 7 with every other cog running.
The manual's "-1 = no cog free" (`spin2-v55-text.txt:516-517`) does not cover it: the value is not -1, a cog was
free and it started. A `< 0` test on a named start reads it as failure.

**Does not show:** C for busy sets other than "only cog 0" and "every other cog" (cog 2 and 3 in other sets:
EF-386, EF-297); cog 0 as the target; a named cog already running; PASM2 D[5] = 1 (COGSPIN uses D[5] = 1 and
agrees, in hub execution only); a caller other than cog 0. "C is what a new-cog search by D[0] would give" is a
description that fits the cases, not a mechanism shown.

**EFs.** EF-120 (new-cog form returns `$8000_000F`: reproduced; its "a named cog ... not measured" is now measured).
EF-386 (cog 3 C = 1: reproduced; its open point, D[0] not told from "cog 3", closes, since 1, 5, 7 read alike and
2, 4, 6 do not). EF-297 (cog 3 with 2, 4, 6 running, C 1: consistent with the same description).

## 2. Arm G: VO-J-202 (S:557-753)
**Pre-registered** (S:123-139): CARRIED / NOT-SEPARATED / BUFFER-START / ZERO / IMAGE-END / AS-FRESH / OTHER.
**Legs, raw.** + never-used cogs 7, 6, 5 report, first GETPTR 0 in each (L32, L34, L36). - GETPTR after `WRFAST`
less B = 0 on every one of 18 case lines. Control: label (L62).
**Raw** (L39-L44, L47-L52, L55-L60): B = `$55F4` (L31). Q = P = `$55F5` (N 1), `$55F8` (N 4), `$59DC` (N 1000),
AT-ONCE and SETTLED, 3 runs; second GETPTR equal to P; N bytes in hub, next byte untouched.
**Verdict** (S:647-662): Q is none of B, 0, `@eh+$7E0` = `$21C4`, or the never-used value 0, and P = Q:
**CARRIED**, 6 cases; P - B = N in every run (printed only).
**Attack.** A pointer the image did not carry but the rig supplied: `eh` executes no FIFO instruction before its
first `GETPTR` (S:1813), its block is zeroed per case (S:611), and Q differs across the three N, so no fixed value
fits. A COGINIT that did not restart would leave no report from `eh`. A debug interrupt before `eh`: excluded by
`DEBUG_COGS` = cog 0 (S:287). Not excluded: that `GB_ID` = 1 is checked in code but not printed per case.
**Does not show:** whether the FIFO is still in write mode or would accept another `WFBYTE`; a restart by another
cog; D[5] = 1; `WFWORD`/`WFLONG`; block wrap; `RDFAST` before the restart.
**EFs.** EF-374 (`GETPTR` - B after `WRFAST` = 0 and = bytes written: reproduced, and now read after a self
`COGINIT`). EF-146 (LUT long kept: used and consistent).

## 3. Arm A: VO-J-203 (S:755-1152)
**Pre-registered** (S:187-193): per cell ALTERED / NOT-ALTERED / PHASE-DEPENDENT / OTHER / INCONCLUSIVE / NO VERDICT.
**Legs, raw.** + ALTD fall-through: a_mk `$5A5A_0003`, a_tz `$1A5`, CT - T0 906 (L77, L93, L109). - NOP
fall-through `$1A5`/0 (L79, L95, L111); never-used cogs 4, 3, 2 NOT-ALTERED (L71, L73, L75); NOP restart per cell
and run NOT-ALTERED with L - T0 204, end marker 0 (L81-L119).
**Question trials** (L89-L92, L105-L108, L121-L124): 4 cells x 8 phases x 3 runs = 96, all printed `N`; P1..P4 8 of 8;
L - T0 204; L2 - T0 takes 8 residues. The a_mk, a_m2, a_tz of these 96 trials are **not printed**: the letter is the
program's class of them (S:960, S:1090-1091).
**Verdict** (S:1114-1146): four cells **NOT-ALTERED**, no trial without a reading.
**Attack.** The restart might fall where no ALT is pending: P3 (end marker unwritten), P2 and L2 - T0 (218..233,
against a 900-clock chain that starts at T0) put the `COGINIT` well inside the chain. The detector might be unable
to see an alteration: the fall-through + leg shows an ALTD changing that very `MOV`'s D. Not excluded: no control
can show an ALT surviving a restart (none is known to), so the reading rests on the + leg within one program; the
target-side restart clock is not stamped, so "first and second clock of an ALTD both hit" is inferred from the
launcher's L2 residues.
**Does not show:** `ALTS`, `ALTR`, `ALTB`, `ALTI`; a cog restarting itself; a start address other than `$000`;
a cog stopped twice; cogs other than 6.
**EFs.** EF-145 and EF-214 (both list pending ALT as not tested: now read for ALTD, RUN and STOP, D[5] = 0 and 1).
EF-384 (ALT reaches the next instruction: reproduced by the + leg). EF-217 (start timing; L2 pattern consistent,
not a re-measurement).

## 4. Arm W: VO-J-213 (S:1502-1607)
**Pre-registered:** AT-ONCE / WAITS-ASKED / OTHER. **Control** clkfreq 200000000 (L23).
**Raw** (L242, L245, L248, 3 runs alike): `WAITMS(0)` E 328, ms 0; `WAITMS(5_000)` E 1000000152, ms 5000, asked
1000000000; `WAITMS(15_000)` E 328, ms 0, asked 3000000000.
**Legs** re-derived: + `WAITMS(0)` AT-ONCE; - `WAITMS(5_000)` within 2,000,000 clocks and 11 ms: WAITS-ASKED.
**Verdict** (S:1538-1543): **AT-ONCE**.
**Attack.** A wait of 2^32 + 328 clocks would read E 328: excluded by `GETMS()` = 0 ms (S:1520). The argument not
reaching the call: the printed "asked 3000000000" and the same `w_time` path waiting 5000 ms argue against it. The
interpreter source agrees with the mechanism (`:1140-1143` loops on the MSB of CT - target).
**Does not show:** where the limit lies (only 5_000 waits and 15_000 returns); `WAITUS`; other clocks; a request
whose product passes 2^32.
**EFs.** EF-082 (within the bound: reproduced by the - leg). EF-383 and EF-078 are neighbours; neither changes.

## 5. Claim sentences
- **C:** "With every other cog running, a named start of stopped cog 1, 3, 5 or 7 started that cog while PASM2
  `COGINIT WC` read C = 1, and Spin2 `COGINIT()` and `COGSPIN()` used as expressions returned `$8000_000n`; for cogs
  2, 4, 6, and for every cog with only cog 0 running, C was 0 and the result was n."
- **G:** "After `WRFAST #0` and N `WFBYTE`s (N = 1, 4, 1000) a cog's self `COGINIT` with a load left `GETPTR`
  reading the same value in the new program's first instruction as before it (B + N)."
- **A:** "No alteration of the new program's first or second instruction was seen after a restart of a cog running a
  chain of `ALTD`s (RUN and STOP then COGINIT, D[5] = 0 and 1, 8 phases, 3 runs)."
- **W:** "`WAITMS(15_000)` at 200 MHz returned in the time of `WAITMS(0)`."

## 6. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| C VO-J-201 | D0-SEARCH (ALLBUSY), ALWAYS-0 (FREE), D COG-ID | yes | no |
| C VO-J-197 | BIT31-IS-C, both forms | yes | no |
| G VO-J-202 | CARRIED, 6 cases | yes | no |
| A VO-J-203 | NOT-ALTERED, 4 cells | yes (from class letters) | no |
| W VO-J-213 | AT-ONCE | yes | no |

## 7. NOT CHECKED
Recompile of the source; the interpreter binary against v55; the rig review; other boards, clocks or compilers; the
served YAML lines; SD and CSV line citations in the program header other than SD:376-404.

## 8. Comparison with the first read (`CF/analysis/BV-28.md`, opened after sections 0 to 7)
| Arm | First read | Mine | |
|---|---|---|---|
| G VO-J-202 | CARRIED, six cases | same | AGREE |
| A VO-J-203 | NOT-ALTERED, four cells, from the program's codes | same | AGREE |
| C VO-J-201, VO-J-197 | D0-SEARCH, ALWAYS-0; BIT31-IS-C both forms | same | AGREE |
| W VO-J-213 | AT-ONCE | same | AGREE |

Theirs adds a check I did not make and that holds: the host stamps of each run's control and leg lines are 4.99 s
apart (L241/L242, L244/L245, L247/L248), no room for a 15 s wait. The binary's size and md5 as they state them are
correct (24,127; `1a7a845e...`). Its limit on "some cog free" (§4) is the same as mine.

**Draft wording that claims more than the log shows.**
- C: "return n with bit 31 equal to the `COGINIT WC` carry". The Spin2 call's own C is never read, and only two busy
  sets were run. Accept: the claim sentence C of section 5 (the PASM2 C of the start just before, in the same busy
  set).
- A: "never altered ... in 96 of 96 trials". Accept: "no alteration was seen in 96 trials, by the program's per-trial
  class letters (raw values not printed); that an `ALT` was pending rests on the construction and the fall-through
  + leg".
- G and W: nothing. (G's evidence is from cog 1 restarting itself; a finding should name it.)
