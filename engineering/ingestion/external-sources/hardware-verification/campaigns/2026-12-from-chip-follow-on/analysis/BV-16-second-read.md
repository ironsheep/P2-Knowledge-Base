# BV-16 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261219-132715.log` (L = log file line), program `CF/tests/test-bv-16-cog-core-2.spin2`
(S = program line; SD = silicon-doc-text.txt). Bare board, nothing attached, Rev C, N = 1 board, 2026-12-19.
Second reader: every verdict re-derived from the raw log lines with the program's pre-registered classes
(arm S code S:758-783, arm L S:946-1221, arm E S:1226-1372, arm T S:1377-1586; engines S:1605-2461).

**Order kept.** Written before opening `CF/analysis/BV-16.md`; the comparison is the last section.
**Method.** Script `/tmp/claude-1000/s/184978638686/scratchpad/second-b/bv16.py` (`python3 -I`) parses the printed
raw values, recomputes each class, and tests every candidate rule for arm E and arm L. "Label" = the program
printed `held` without the raw values behind it.
**Build.** `sha256sum CB/bench/build/test-bv-16-cog-core-2.bin` = `274b24e8be02edc63a362ffcc4c587c76d07519b3a5890b7ec3d2d982f7ce9b5`.

## 0. Log integrity
- `* Hi! from FLASH *` L15 (plan §3 met); download completed L19; `=== END ===` L183.
- Report lines from the `=== BV-16` title (L21) to L181 = 161 (script); closing line L182 prints 161. Match.
  No LOG TAIL LOST. Run time 13:27:16 to 13:27:49 (arm T: three waits of about 10.8 s, L154-L171).

## 1. Arm S, VO-J-185 (ALTR, ALTD, ALTS, ALTI before a skipped slot)
**Printed raw:** all 16 cases x 3 runs (tg, a, c, b) L36-L39, L46-L49, L56-L59. **Label only:** the + and - leg
of each form (L40-L43, ...), the two controls as pass/fail (L44-L45, ...); their values are not in the log.
Controls are re-derivable from case rows 0 and 2 of ALTR: SKIPF %010 `tg $22 a S2 b S2` (carries on), SKIP %010
`tg S1 a S2 b $22` (used up). Both as EF-283 / EF-110.
**Re-derivation (script).** Sentinels `$5A5A_0001` target, `$5A5A_0002` slots. For ALTR, ALTD, ALTI: SKIPF
%010 and %0110 end `tg $22`, the slot's own register `$5A5A_0002`, skipped slots untouched = CARRIES-ON; SKIP
%010 and %0110 end `tg $5A5A_0001`, executed slot `$22` = USED-UP. ALTS: SKIPF end `b $33` (the register ALTS
points at) = CARRIES-ON; SKIP end `b $22` = USED-UP. Three runs print identical raw values for every case (script).
**Attack.** (a) ALTS and ALTI could fail the + leg (S:86-90 admits ALTI's was unknown); their legs are labels, but
a form whose leg failed prints "not read" and none does (L66-L69). The raw rows also show each ALT acting on the
executed slot in the SKIPF cases, which is the + leg's effect, so the leg result is consistent. (b) Pattern bit
meaning: %010 skips the slot after the ALT, %0110 two (a, c stay at sentinel in every row), as intended.
(c) SKIP's USED-UP cannot tell a consumed ALT from a dropped one (S:93).
Verdicts: ALTR, ALTD, ALTS, ALTI each: SKIPF %010 and %0110 **CARRIES-ON**; SKIP %010 and %0110 **USED-UP**.
Agrees with L66-L69. VOID: no.

## 2. Arm L, VO-J-187 (SE1 after a LUT write at $1FF)
**Printed raw:** P, V, R masks for 11 rows x 3 runs (L71-L81). **Label only:** "LUT copy as the action writes"
(the copy is not printed) and the controls' pass/fail.
**Re-derivation (script).** Row 0 `V %1111` FIRST; row 1 `V 0 R %1111` (+5 by construction); row 2 `V %1110 R
%0001` SECOND; rows 3, 4 all zero NONE; rows 5-9 SECOND (+2); row 10 `V %1111` FIRST (+1). Three runs identical.
Legs and controls hold from the printed masks (P = 0 everywhere). Reading R0 = R1 = R2 = R4 = +2: **BLOCK** by the
rule; position R4 (+2) above R5 (+1): **LAST-LATER**.
**Which explanation survives all rows** (script, rule test over rows 2, 5-10):

| Rule | Result |
|---|---|
| ADDRESS ($1FF later than $1FE or $1FC) | refuted: rows 2 ($1FC), 5 ($1FE), 6 ($1FF) all +2 |
| Single write +2, block +1 | refuted: rows 7, 9 (8-long blocks) +2; row 8 (one-long block) +2 |
| "Block" as a cause / number of longs | refuted: 1 long (rows 2, 5, 6, 8) and 8 longs (rows 7, 9) +2, 8 longs (row 10) +1 |
| Configured long is the last one the action writes: +2; three more longs follow it: +1 | fits all 7 rows |

The lag tracks the position of the configured long inside the action, not the address and not the block as such.
Row 2 shows an ordinary single WRLUT at $1FC is already seen at +2, so EF-308's "late event" is not special to
$1FF. The pre-registered word BLOCK says only "address does not change the lag"; it names no mechanism (S:127-129).
What is not decided: lags for one or two longs after the configured long (only 0 and 3 were run); clocks
(the lag is counted in instructions, a block takes longer than WRLUT); SE2..SE4; the companion cog's LUT.
Verdicts: reading **BLOCK** (+2, +2, +2, +2), position **LAST-LATER**, per-row as L88-L93. Agrees. VOID: no.

## 3. Arm E, VO-J-183 (explicit COGINIT with WC)
**Printed raw:** C, D after, probe cog for both legs and all 10 cases in 3 runs (L97-L141). **Label only:** the
control (cogs 1..7 free before each case, parkers ran, all stopped) L142.
**Was every busy cog running at the COGINIT, and is C read from it?** Parkers are started by cog 0 at explicit
ids (S:542), `park()` checks `cogchk` on each after 200 us (S:543-547), nothing releases them until `parkGo`
is set after the case (S:555); they spin on `rdlong` (S:2271). The launcher (cog 1) runs `coginit qc_d, qc_s wc`
then `wrc qc_c` as its next instruction (S:2296-2297), so C is the COGINIT's own. D after is printed raw.
D is a register with WC (CSV:258 "D if reg and WC"). The + leg (all busy, C 1, D $F, no probe, L99) and - leg
(C 0, D = probe's cog, L101) hold from the raw lines.
**Raw:** C = 0 in cases 0-7 and 9, C = 1 in case 8 only; D after = n and the probe ran in cog n, in all 10
cases and 3 runs (script asserts identical). So case 8 starts the cog, C = 1, D = 3, not `$F`.
**Candidate rules for C** (script; busy set = cogs 0, 1 plus the case's parkers; n is free):

| Rule | Refuted by case(s) |
|---|---|
| PAIR-FREE-ANY (no wholly free pair, n's pair counted) | 3 |
| PAIR-FREE-OTHER | 3, 4, 9 |
| PARTNER-BUSY | 1, 3, 6 |
| ANY-OTHER-BUSY | 1, 2, 3, 4, 6, 7, 9 |
| ALWAYS-0 | 8 |
| no free cog other than n | 3 |
| n odd and partner busy | 6 |
| n odd and any cog besides 0, 1, n busy | 6, 7, 9 |
| n odd, whatever the busy set | 5, 6, 7, 9 |
| **D0-SEARCH** (n even: any free cog; n odd: a wholly free pair, n counted free) | survives |
| **n odd and no other free cog** | survives |

Case 9 (n = 3, pair 2/3 wholly free, 4 and 6 busy) reads C 0: the pair search counts n's own pair, which kills
PAIR-FREE-OTHER. The two surviving rules differ only for n = 3 with a free single cog but no free pair, a set not
run. Also n = 2 and n = 3 differ in D[0] and in identity, so "D[0]" and "n = 3" are not told apart.
Verdicts: cases 0-7, 9 **STARTED-C0**, case 8 **STARTED-C1**, D after COG-ID throughout; pattern **D0-SEARCH**
(`%0100000000`, L153). Agrees. VOID: no. Not decided: other n, other busy sets, D[5] = 1, a busy target.

## 4. Arm T, VO-J-178 (does POLLCT1 / GETBRK D WC clear the CT1 flag)
**Printed raw:** every read bit and every CT - T stamp for all 3 runs (L155-L156 etc.). The raw GETBRK long is not
printed, only its D[01]. Stamps (script, signed): p1 218, p3 2^31 + 16,777,874; s1 2^31 - 39,992, s3 2^31 + 40,022;
g1 210, g3 2^31 + 16,777,436. Controls hold: MSB 0 at p1, s1, g1; MSB 1 at p3, s3, g3.
**Rows:** `p 1110 u 10 ; q 1100 ; s 1110 ; g 1111 ; POLLCT1 after 10`, identical in 3 runs. + legs q1 = q2 = 1,
g1 = 1; - legs q3 = q4 = 0, pre 0: from the raw bits.
**What the rows show, by state** (SD:2055-2065, SD:2130-2140):
- Target in the past, CT - CT1 top bit 0 (p1, p2, s1, s2, g1, g2): the flag read 1 and read 1 again. This fits both
  "a read does not clear" and "a read clears and the sensor sets it again" (SD:2061 "unless it's being set again").
  The rows cannot separate them; neither can any row of this arm.
- Top bit 1, flag held from before (p3, u1, s3, h1): a POLLCT read returns 1 and the next returns 0 (p4, u2,
  s4, h2). Nothing re-sets the flag there, so that read cleared it. Two GETBRK reads in the same state (g3, g4)
  both read 1 and the POLLCT1 after them (h1) still read 1, then h2 = 0: GETBRK does not clear, and the 1 -> 0
  step is tied to the POLLCT1 read, not to time (it sat unchanged across g3, g4, h1 in both engines).
- ADDCT3 to a target already passed (MSB 0): s1 = s2 = 1, so it is set at once, not NEVER-SET.
**Classes (rule S:1390-1401):** `1110` with `10` = **LEVEL-HELD**; sub-reading `1110` LEVEL-HELD; GETBRK `1111`
with h1 = 1 = **KEEPS**. Agrees with L179-L181. VOID: no.
**Wording.** LEVEL-HELD's "set again on every clock while MSB is 0" is the reading's explanation; the rows show
only the held flag after the crossing and the clear-on-read at top bit 1.

## 5. Claim sentence per arm (what an accepted entry may state) and the limits that travel with it
- **S:** "On this Rev C board in cog execution, ALTR, ALTD, ALTS and ALTI placed directly before an instruction
  that SKIPF steps over (patterns %010 and %0110) are applied to the next executed instruction; before an
  instruction that SKIP cancels, they are not." Limits: cog execution only (hub execution reverts SKIPF to
  SKIP); MOV slots; ALTI with the D field only; immediate-base ALTs with D = 0; USED-UP does not say consumed or
  dropped; the legs are labels; one board.
- **L:** "A SETSE1 write event on LUT $1FC, $1FE or $1FF is first seen by the second instruction after a single
  WRLUT, and after an 8-long SETQ2 RDLONG whose last long is the configured address, at all three addresses; and
  by the first instruction after an 8-long block whose configured long is followed by three more." Limits: SE1
  only, own LUT, instructions not clocks, 42-clock settle, lag only for 0 and 3 following longs, the LUT copy is a label.
- **E:** "COGINIT with an explicit target free cog (D[4] = 0) and WC started the cog in ten of ten cases; C was 1 only
  for n = 3 with every other cog busy, and D after was the cog id, so C = 1 there does not mean the start failed."
  Limits: n = 2 and 3 only, the five busy sets, a free target; D[0] and the identity of n not separated; the
  two surviving rules not separated.
- **T:** "POLLCT1 and POLLCT3 read with the target 2^31 or more past and the flag still set return 1 and clear it;
  GETBRK D WC reads in that state do not; with the target in the past and CT - CT1 top bit 0, repeated reads
  returned 1 every time." Limits: CT1 (and CT3, CT2 in legs); a read's effect with top bit 0 not decided; WAITCT1,
  JCT1, JNCT1 not run; one read point (2^31 + 2^24 + 658 clocks).

## 6. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| S VO-J-185 | CARRIES-ON under SKIPF, USED-UP under SKIP, all four forms | yes | no |
| L VO-J-187 | BLOCK, LAST-LATER (lag set by the configured long's place) | yes | no |
| E VO-J-183 | STARTED, C 1 at case 8 only: D0-SEARCH (with one equal rival) | yes | no |
| T VO-J-178 | POLLCT1 LEVEL-HELD (clear shown at top bit 1 only), GETBRK KEEPS | yes | no |

Unexplained: why a block whose configured long has three longs after it is seen one instruction earlier is
not explained by the log (only that it is). Row 1's "+5" is a construction (V is never polled), not a measurement.
NOT CHECKED: the .bin recompile (arbiter did it); another board; the runs' agreement is stated from printed raw
values only, which are identical in all three runs; exit code and loader lines were taken from the log.
EF-297's lines and the served pages (coginit, getbrk) were not read by me.

## 7. Compared with the first read (`BV-16.md`, opened only after sections 0-6 were final)

| Arm | First read | Mine | Agree? |
|---|---|---|---|
| S | CARRIES-ON under SKIPF, USED-UP under SKIP, four forms alike | same | agree |
| L | rows 5-9 SECOND, row 10 FIRST; BLOCK; LAST-LATER; address refuted, position of the configured long fits | same, plus the rule table | agree |
| E | cases 0-7, 9 STARTED-C0, case 8 STARTED-C1, D0-SEARCH; parity or identity not separated | same; adds the rival "n odd and no other free cog" and the refutation list | agree |
| T | LEVEL-HELD, KEEPS, sub-reading LEVEL-HELD; clear not isolated at MSB 0 | same; adds why a time-based clear is excluded | agree |

No verdict differs, and no VOID. My verdicts were not changed after reading it; the comparison shows no error of mine.
Statements of theirs my derivation does not support:
- Section 5: "a stale flag from the cog's start ... is ruled out by p1 = 1 only after the event and q3 q4 = 0 0".
  p1 = 1 cannot exclude a stale 1 (a stale flag also reads 1 at p1). What excludes it is ADDCT1 clearing the
  flag at S:2321 and the CT2 - leg showing a cleared, unpassed flag reads 0; p1 = 1 only shows the flag is set.
- Section 3: "gives +1, as the RDLUT does (row 0)". Row 0 is a read event (cfg `%0_0000`, SD:2246), a different
  event from the configured write in row 10; the +1 of the two is not evidence for one position rule.
- Section 5 says the rows "show the read clears". Only the top-bit-1 rows (p3 p4, u1 u2, s3 s4, h1 h2) show it; the
  section's own later sentence limits MSB 0 correctly, so this is a wording gap, not an error of verdict.
Not checked by me, so neither supported nor contradicted: their EF-297 comparison, the `getbrk.yaml` D[03]/D[01]
note, the served-page readings, and the F-750/F-752 statements.
