# Re-run C — older rigs moved to cleared pins — rig review

Manifest: `bench/manifest-rerun-c.txt`. Pending independent review. Written 2026-12-15.

Why: the bench board breaks out P0–P31 only; P4–P31 are cleared (nothing attached), P0–P3 carry a bare P0–P2 wire. A result taken on a
pin of unknown attachment is void by the operator's rule, so the accepted ledger entries below were taken on P32 and up and are void until re-run.
Each rig's own header or campaign note carries the pin-by-pin detail (listed in the last column). Nothing else in any rig's logic changed.

| Voided | Rig | Pins moved | End lines | Build (`pnut-ts -d`) | Campaign note |
|---|---|---|---|---|---|
| EF-011 | test60..63 (2026-06 smart-pins) | P32 → P4 | added, N = 2 | 9,815 / 9,812 / 9,824 / 9,828 B; 409 / 406 / 418 / 422 B DEBUG data | 2026-06 README |
| EF-012..014 | iosp-titus-verification-batch1 (RA-06, RA-12, RA-17) | P32 → P4 | added, N = 5 | 10,382 B; 746 B DEBUG data | 2026-06 README |
| EF-015 | test50-eventtiming-rdpin-restart | P32/P33 → P4/P5 | added, N = 3 | 9,830 B; 466 B DEBUG data | 2026-06 README |
| EF-019 | tests/test72-nco-phaselock (copied from the git-ignored IOSP audit folder) | P40–P43 → P4–P7 | added, N = 5 | 10,083 B; 453 B DEBUG data | this file |
| EF-019 | tests/test73-syncserial-gapless (same) | P40/P41 → P4/P5 | added, N = 6 (4 on the stall path) | 10,238 B; 706 B DEBUG data | this file |
| EF-095 | test-vo-j-005r (2026-10 close-out) | P32–P47 (group %100) → P16–P31 (group %010) | `finish()` on every path | 22,982 B; 24 B DEBUG data | 2026-10 README |
| EF-105 | test-f361-f564-subpin-cogstop (2026-11 kb-findings) | P32–P47 → P16–P31; P0–P2 → P4–P6 | counter, added | 13,415 B; 2,189 B DEBUG data | 2026-11 kb-findings RUN-SHEET |
| EF-225..227, EF-244..247 | test-evidence-trust-pn-filter-lag-wrap-order (2026-11 evidence trust) | P32–P35 → P4–P7; CERT P0–P7 + P32–P47 → P4–P15 | counter, added | 28,438 B; 8 B DEBUG data | 2026-11 evidence-trust README |

test72 / test73 (EF-019), moved here from the IOSP audit workspace so they are versioned; the copies were edited, file names unchanged:
- test72: `NCO_A` 40 → 4, `NCO_B` 41 → 5, `PH_CELL` 42 → 6, `PD_CELL` 43 → 7. The routing is relative and unchanged: the phase cell takes A from −2 (P4) and B from −1 (P5); the period cell takes A and B from −3 (P4). Comments and the METHOD text follow.
- test73: `TX_PIN` 40 → 4, `CLK_PIN` 41 → 5; the clock is still the +1 neighbour (`P_PLUS1_B`).
- Both claims (a reordered init starts the NCO pair phase-locked; the sync-serial double buffer stays gapless) name no pin. No INB/DIRB/OUTB use in either.
- Both are DEBUG text only. A failing check in test72 prints CHECK and still ends; test73's stall path now also prints the end lines.

For the pn rig: it contains no 32-pin wrap arm (EF-228's capture belonged to the earlier N4 program), so no arm was removed; its CERT sweep over P32–P47 became P4–P15.

All rigs are DEBUG text only: none depends on a DEBUG display window. The end-print form is the 2026-12 bench form (`--- end of report: N lines above ---`, 100 ms, `=== END ===`).
The N in test60–63, batch1, test50, test72 and test73 is fixed by the program's structure; the other rigs count at run time.

## Independent review, round 1 (2026-12-15)

Reviewer: an independent rig-review agent, not the author. Method: `git diff` of every rig; test72 and test73 diffed against their originals in the IOSP audit folder; every pin literal, relative selector, `addpins` span, hand-encoded word and printed line count re-derived; each rig built with `pnut-ts -d` (v1.55.13) to a scratch file outside the repo; the three rigs with hand-encoded words also built with `-l` (listing kept in scratch, not the repo) and the words read back from the listing bytes. Nothing in the rigs was changed.

### Verdicts

| Rig | Verdict |
|---|---|
| test60, test61, test62, test63 | READY |
| iosp-titus-verification-batch1 | READY |
| test50-eventtiming-rdpin-restart | READY (manifest timeout, MINOR 2) |
| test72-nco-phaselock | READY |
| test73-syncserial-gapless | READY |
| test-vo-j-005r-streamer-capture-ceiling-and-skew | READY (MINOR 1) |
| test-f361-f564-subpin-cogstop | READY (NIT 3) |
| test-evidence-trust-pn-filter-lag-wrap-order | READY (MINOR 1) |

No MAJOR finding. Nothing touches P32 or above or drives P0-P3 in any rig.

### What was checked and held

- **Pins, all rigs.** Every numeric pin and `#3x`/`#4x` literal was grepped. test60-63 and batch1 use P4 only; test50 P4/P5 (timer reads +1 = P5); test72 P4-P7 (PH cell P6: A = -2 = P4, B = -1 = P5; PD cell P7: A and B = -3 = P4); test73 P4/P5 (`P_PLUS1_B` from P4 = P5); vo-j-005r P16-P31 (MON_R P17 A = -1 = P16, MON_F P18 A = -2 = P16, NULL P19, weak low P20-P31 = `WEAK_LO 20 addpins 11`, guard `16 addpins 15`); f361 Q1 P16-P31, Q2 P4-P6 (monitor P6, A = -1 = P5); pn P4-P7 driven, P4-P15 certified (`PA_LO 4 addpins 11`; `PB_*` removed from every use). No relative selector reaches P0-P3, and no INA/INB/DIRA/DIRB/OUTA/OUTB, `SETSE` or `ADDPINS` span outside P4-P31 exists in any rig.
- **Hand-encoded words, decoded.**
  - vo-j-005r streamer words: `CAP_4P` = `$E000_0000 | $0080_0000 | (16 << 17 = $0020_0000) | 1024` = `$E0A0_0400`; `CAP_8P` = `$E0AE_0400`; `CAP_16P` = `$F0A0_0400`. D[22:20] = %010, which Silicon Doc `:1447` makes "select pins 47..16"; D[19] = 0 with the 4-pin template `1110 dddd wppp p00a` (`:1375`) gives base P16; the 8-pin (`wppp 1110`, `:1380`) and 16-pin (`wppp 0000`, `:1382`) templates carry no pin-offset bit, so they read P16-P23 and P16-P31. The program's own CFG gate compares these against the typed constants.
  - vo-j-005r `WYPIN ycnt,#16` = `$FC27_C410` (S field 16, D unchanged from the original `$FC27_C420`), read back from the listing bytes `10 C4 27 FC`; `SETXFRQ`, `WRFAST`, `POLLXFI`, `XSTOP` words unchanged and also found in the listing.
  - pn `CAP4` = `$E080_0000 | (4 << 17 = $0008_0000)` = `$E088_0000` (group %000, D[19] = 1, base P4); `DRVH #4` = `$FD64_0859` and `DRVL #4` = `$FD64_0858` (D field 4 in bits 17:9, S unchanged; originals `$FD64_4059/58` had D = 32); `WYPIN ycnt,#4` = `$FC27_C404`. All four read back from the listing bytes.
- **Claim.** test60-63, batch1, test50, test72 and test73 name no pin, and the relative geometry is unchanged (test72: -2/-1/-3 offsets; test73: the +1 neighbour; test50: the +1 neighbour). Sub-pin bases in f361 keep the structure of the original: base bits [3:2] still toggle, two group codes per mode (%010 and %011 against %100 and %101). vo-j-005r: the claim names no group; Silicon Doc `:1443-1454` makes %ppp a window selector only.
- **End prints and N.**
  - test60-63: 2 report lines (header + one verdict, three verdict branches, one printed). batch1: 5 (header, RA-06, RA-12, RA-17, "complete"; each test prints exactly one line). test50: 3. test72: 5. test73: 6 on the normal path and 4 on the stall path (header, IN line, buffer line, STALL). All match the hard-coded N.
  - vo-j-005r counts in `ln_out()` (`lineCount++` before the one `debug(zstr_(@lineBuf))`); that is the only report `debug()` in the file and `say()` goes through it, so every line is counted. `ln_d(lineCount)` is evaluated before the end line's own `ln_out()`, so N excludes the end line.
  - pn counts in `lo()`, the only report `debug()` (`:2633-2634`); every `p0`/`ls..lo` path goes through it. N excludes the end line for the same reason.
  - f361: 30 `nLines++` against 31 report `debug(` calls after `nLines := 3` for the three header lines, plus one `debug()` in a comment; every report `debug` has its `nLines++`, and the three end `debug`s are not counted. N is right on every path (two early-return paths included).
- **Logic.** The diff shows only pin constants, comments, header text, the `nLines`/`lineCount` counters and the end prints. The vo-j-005r `report_all` loses its `say("=== END ===")` and `finish()` gains the three end lines; nothing else moved.
- **Manifest.** All eleven paths resolve from `bench/` (`ls`). No `# wire:` line. The runner's marker test is the exact line `=== END ===`; the header text `'=== END'` in vo-j-005r and the error text `=== END: PINS BUSY ...` do not match it.
- **Builds** (`pnut-ts -d -o <scratch>`, v1.55.13), all equal to the author's sizes: test60 9,815; test61 9,812; test62 9,824; test63 9,828; batch1 10,382; test50 9,830; test72 10,083; test73 10,238; vo-j-005r 22,982 (listing: 2 DEBUG records, 24 bytes); f361 13,415; pn 28,438 (listing: 2 records, 8 bytes; OBJ 19,212, VAR 397,472, as the pn header now says).

### Findings

**MINOR 1 — an aborted run now reads as "PASS: END found" (vo-j-005r; same shape already in pn).** `test-vo-j-005r...spin2:471-484` (`finish()`) is reached from every path, so the "pins busy" stop (`:1346-1352`), the "no measuring cog" stop (`:437-442`) and a STALLED worker (`:451-464`) now print the exact `=== END ===`. Before this change those paths printed `=== END: PINS BUSY ... ===` or none, so the runner (`run-bench.sh:538-595`) recorded a loud `FAIL: terminal ended without END`; now it records `PASS: END found (exit 0)` for a run that measured nothing. The log is not hidden: the STOP / RIG FAIL / `=== GATES: ... RIG FAIL line(s)` lines precede the end lines and the runner's only test is the marker. pn already behaves this way (`STOP:` at `:439-442` still reaches `p0("=== END ===")` at `:457`), so the convention is "END = ran to its own end; the verdict is in the log". Not unsafe if acceptance of EF-095 / EF-225..227 / EF-244..247 requires reading the log, which a re-filed ledger entry does anyway. Recommended, either: (a) say in the manifest header that a `PASS: END found` row is not a verdict and that STOP / RIG FAIL lines must be looked for (cheap), or (b) print the exact END only on the paths that produced results. Arbiter's choice; no rig change is needed for READY.

**MINOR 2 — test50 hang limit may be shorter than its own bounded path (manifest line `test50 ... 120 END`).** `test50-eventtiming-rdpin-restart.spin2:65-69`: `wait_in` is a Spin2 `repeat 200_000_000` of `PINREAD`; the INCONCLUSIVE path runs it twice (`:44`, `:46`), the NOT-CONFIRMED path once. A Spin2 loop iteration is on the order of a microsecond at 200 MHz, which gives roughly 100-200 s per timed-out wait. This is an estimate (not timed on silicon), but 120 s is probably too short for either non-CONFIRMED outcome; the runner would then report `FAIL: hung` on a legitimate verdict. The expected CONFIRMED path takes about 1 s, so it does not affect the EF-015 re-run if the chip behaves as before. Manifest comment "Hang limit covers the bounded INCONCLUSIVE path" is unproven.

**MINOR 3 — EF-011 has a proof arm not in this manifest.** EF-011 cites `test4` (transition) as well as test60-63. `tests/debug-windows/test4-init-order-compare.spin2` runs `start_old(0, ...)` / `start_new(1, ...)` on P0 and P1, which the bench may not drive. So EF-011 can be re-filed for pulse, NCO, async-TX and DAC-noise only; the transition mode stays void until test4 is moved. Not a rig defect; the arbiter should know before closing EF-011.

**NIT 1** `test50-eventtiming-rdpin-restart.spin2:23` and `test73-syncserial-gapless.spin2:32`: the moved constants' trailing comments lost their column alignment.

**NIT 2** `test-vo-j-005r...spin2:75` still says "the full rig used P8..P15" under the RE-PIN heading (stale, pre-existing); `:69-71` reads "more than the free set (P4-P31 on this board) holds in one group", which is true but the rig itself uses P16-P31 only.

**NIT 3** f361 prints its arm names as "P0 no worker", "P1 alive", "P2 stopped" (`:414`) and "S0..S6"; the header now says these are arm names, not pins, but P0-P2 are the wired pins, so a log reader can misread them. Consider relabelling when the program is next edited. f361's group coverage also changes: the original bases 40 and 44 sat in group %101, the wrap-around group "7..0, 63..40"; the new bases 24 and 28 sit in %011, an ordinary group. The EF-105 re-filing should state P16-P31 and groups %010/%011, and its limit "Bases in P32..P47 only" must be replaced, not carried.

**NIT 4** (answer to the review brief, no change needed) EF-095: the claim ("sustained one sample per clock in 4-, 8-, 16-pin modes; filt0 at tap 0 delays its lane by N + 1") names no pin group, and the documents treat %ppp as a window selector only. But no source states the A and B halves are symmetric in the streamer, so the moved result is a new measurement on the INA side (the original read the INB side), not a reproduction. Gate A (`lane N = P(16+N)`) would fail loudly on a mapping error, and any rate or skew difference would show as a different reading. Re-file EF-095 with "P16-P31, group %010" in its *How proven*. The same applies to pn: its timing constants (the DRVH/GETCT frame, `c`, `delta`) are measured at run time by the rig's own ladder, but they are measured on OUTA/DIRA now (`DRVH #4`), not OUTB/DIRB (`DRVH #32`), so EF-225..227 and EF-244..247 should be re-filed as results on P4-P7, not carried by comparison.

## Re-run C addition: P-J SETQ spans, void arms only (2026-12-15) — pending independent review

Voided: EF-138, the four instructions that read a pin on P32..P39 (WRPIN read through INB, WYPIN, AKPIN read by IN, WXPIN read by RQPIN Z). The other 40 of its 44 instructions, and EF-139 … EF-144, EF-202 and EF-203, stand from the earlier run. Rig: `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2`; details in `campaigns/2026-11-evidence-trust/README.md` (last section). Built `pnut-ts -d` 28,511 bytes (listing read in scratch: the F02 cog image ends at long 322, `F_SLOT` is 464).

| Arm | Was | Now |
|---|---|---|
| F02 WRPIN, WXPIN, WYPIN, AKPIN (span base `#PS_BASE`, window set-up DIR, IN, Z) | P32..P39 (DIRB, INB, `RQPIN`) | **moved** to P16..P23 (DIRA bits 16..23, INA bits 16..23, `RQPIN` on 16..23; base `#16`) |
| F02 DIRx, OUTx, FLTx, DRVx (base `#PA_BASE`, window set-up DIRA/OUTA) | P0..P7 (span reaches P0..P3) | **moved** to P8..P15 (base `#8`, `PA_WIN` `$0000_FF00`; span reaches P8..P11) so nothing drives P0-P3 |
| F02 BITx, RDLONG | no pin | unchanged (in-run controls) |
| F14 count limits (LUT read, LUT write, cog write), `$1FC` wrap, EF-067 / ALTD `$204`, FIFO delay, sweep | no pin driven | unchanged (in-run controls); the cog-write count arm no longer sets any register or pin |
| F14 register block (EF-202, EF-203): DIRA `$FF` / OUTA `$A5` on P0..P7, DIRB `$FF00` / OUTB `$5A00` on P40..P47, INA / INB reads, the eight-register comparison | drove P0..P7 and P40..P47 | **disabled, not deleted**: prints `NOT RUN: P32+ not available on this bench` for each x (511, 512, 600); `kreg` / `kregsay` kept uncalled, the cog-write lines kept as comments. The DIRA/OUTA half is disabled with it: the verdict compares all eight registers, and it would drive P0..P3 unmoved |
| Clean-up worker (`WRPIN #0`) | P0..P7 and P32..P47 | P8..P23 only |

Other changes: the snapshot no longer reads DIRB, OUTB or INB (printed as 0) and the set-up and restore no longer write DIRB or OUTB; the restore clears DIRA before the window `WRPIN #0`, so mode 0 never runs with DIR high; `PS_MASKB` stays the relative window mask and the INA window is shifted down by `PS_BASE`, so every mask the verdicts read is relative as before; `pins_ok()` is rewritten for P8..P23 (windows disjoint, nothing near P0..P7 or P24..P31); the run prints one `BENCH:` line saying so. Two `##` operands replace `#PA_WIN` (it no longer fits 9 bits) and one `OR dira,##PS_MASKA` replaces `OR dirb,#PS_MASKB`.

End lines: `nLines` is incremented in every print helper and at each direct `debug(`, so N is counted at run time; `main` prints `--- end of report: N lines above ---`, waits 100 ms, then `=== END ===`. Manifest line proposed (not added): `../../2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2 240 END`. Run time was never measured; the limit is an estimate. Not checked on silicon.

### Independent review, P-J SETQ spans (2026-12-15)

Reviewer: an independent rig-review agent, not the author. Verdict: **READY** (no MAJOR; MINOR 1 and 2 should be fixed in the header before the run, neither blocks it).

Method: `git diff` of the rig and the whole file read; EF-138, EF-139, EF-202, EF-203 read in the ledger; DIRL and WRPIN pages and the errata page (`p2kbArchSiliconErrata`) from p2kb; Silicon Doc streamer table (`silicon-doc-text.txt:1355-1445`); `pnut-ts -d -l -o <scratchpad>` (v1.55.13) to a scratch file, then the template words decoded from the built image (a throwaway script in scratch, not in the repo). The listing `pnut-ts` wrote beside the source was moved to scratch; the repo holds no new file from this review.

**1. Pins: held.**
- No `DIRB`/`OUTB`/`INB` remains in running code (grep: only comments, `kreg`, never called, and the disabled `k_cwr` lines). No Spin2 pin call (`PINWRITE`, `PINCLEAR`, `ADDPINS` and the like) exists in the file. P32 and up is never named by a running instruction.
- Span reach: every F02 span word decodes to D = 8 (DIRx..DRVx, base P8) or S = 16 (WRPIN/WXPIN/WYPIN/AKPIN, base P16); Q in a slot is 2 (RDLUT) or 3, so 4 pins at most: P8..P11 and P16..P19. A slot always begins with RDLUT, so a stale Q (11 from the slot load, 66 from the record write) never reaches a span. Every rig-own `WRPIN`/`WXPIN` (set-up, restore, clean-up worker) is directly preceded by `SETQ #0`.
- Set-up writes DIRA only through `f_da0`/`f_oa0` masked with `##PA_WIN` (P8..P15) and `or dira,##PS_MASKA` (P16..P23). Clean-up covers P8..P23. The register-block code that drove DIRA/OUTA on P0..P7 is commented out.
- FIFO arm streamer `$B001_FFFF`: `1011` = RFLONG to 32 pins, `dddd` = 0 (Silicon Doc: "no streamer DAC output", `silicon-doc-text.txt:1421`), `e` = D[23] = 0 (pin output needs `e` = 1, `:1439`), ppp = 0, count `$FFFF`. It drives no pin and no DAC. No cog sets DIRA there either.
- P62/P63 are touched only by the DEBUG link itself.

**2. Encodings: held.** Words read from the built image (`t_ins` in the DAT, the object starting at file offset $2A37):
- `DIRL #8` = `$FD64_1040` (op `$6B`, I = 1, D = 8, S = `$040`); the 32 DIRx..DRVx words are `$FD64_1040..$FD64_105F` (S = `$040 + i`, as `wcheck()` requires). FIELD form `+ 3<<15` gives D = 200 = 8 + 3·64, which is `PA_BASE | F_CNT << 6`.
- `WRPIN f_repo,#16` = `$FC05_6C10`, `WXPIN` `$FC15_6E10`, `WYPIN` `$FC25_7010`, `AKPIN #16` = `$FC0C_0210` (D = 1, bit 19 = 1): `(w>>20)&$FF` = `$C0/$C1/$C2/$C0`, S = 16; FIELD form S = 16 + 3·64 = 208, as `wcheck()` requires. `SETQ #3` `$FD64_0628` and `SKIP #%10` `$FD64_0431` are in the image unchanged.
- `PA_WIN` = `$0000_FF00` and `PS_MASKA` = `$00FF_0000` need `##` (AUGS) and have it; `PS_MASKB` = `$FF` and `PS_BASE` fit a 9-bit immediate. `pins_ok()` asserts `PS_MASKA == PS_MASKB << PS_BASE`, `PA_WIN == $0000_FF00`, the windows disjoint, nothing in P0..P7 or P24..P31.
- INA shift: `f_a1` xors the INA before and after, `shr #PS_BASE`, `and #$FF`: INA bit 16+k becomes mask bit k. The premise `((O_IBA >> PS_BASE) & PS_MASKB) == PS_MASKB` is the same test on the intersection. `RQPIN` takes `f_p` = 16..23 (S[5:0]).
- Restore: `mov dira,#0` and `outa,#0` precede the `WRPIN #0` loop, so mode 0 never runs with DIR high; REP block is the three instructions up to the `nop` label.
- `wcheck()` derives the D/S forms from `PA_BASE`/`PS_BASE`; the opcode, CZ, L, I and the per-instruction S code are checked against fixed values, so a template edit would fail it. It does not independently pin `PA_BASE` to 8, but `pins_ok()` bounds it to P8..P12 and `PS_BASE` to 16.
- Cog layout from the listing: `f_qf` cog $100, `f_cid` $142 = 322 (`OUT_N - 1` = 66 apart), `f_slt` $1D0 = 464, `k_base` $123, `k_kcid` $127, `k_cend` $138 (21 from `k_base`), `k_code` $0EF, `k_op0` $0C1; image longs 0, 1, 88, 89 are `$F602_11F8, $FB06_1301, $FC63_F90C, $FD9F_FF4C`, none `SENT`. So `tables()` should pass.

**3. The claim: held.** The moved arm measures the same four instructions with the same layouts and controls (NOSQ NOT TAKEN, FIELD TAKEN, S0 TAKEN, probe Q = 2, EF-108 on RDLONG) on P16..P23, and answers EF-138's void clauses (SETQ not applied to WRPIN/WXPIN/WYPIN/AKPIN after 1, 2, 4 ADDs, a cancelled ADD, a SKIP-skipped ADD) the same way: IN of P16..P23 through INA (WRPIN, WYPIN, AKPIN), Z by RQPIN (WXPIN). The premise is set up and gated by the rig, not assumed:
- WRPIN: `$C000_0000` on each pin with DIR low and OUT = 0 (OUTA bits 16..23 are zero because `f_oa0` is masked to P8..P15), so A = OUT inverted = 1 and IN = 1 (the A selector `%1100` is "this pin's OUT bit, inverted", WRPIN page).
- WXPIN/WYPIN/AKPIN: repository mode with TT = 00, WXPIN `$5A00_0000 + k` raises IN and sets Z.
- Both are read back before the span (snapshot into `f_bef`), intersected over the 32 trials, and `fcls` returns class 7 (premise failed, "NO READING") unless INA[23:16] = `$FF` (and, for WXPIN, Z of each pin = `X0_V + k`). A pin that did not read 1 would therefore be loud, not a silent TAKEN/NOT TAKEN.

**4. The disabled block: held.** `kreg` and `kregsay` have no caller; `rvd`, `wname` and the `RG_*` constants other than `RG_DIRA`/`RG_OUTA` (used by `pins_ok()`) are dead. The count verdict (`pk(...)`, `ctl`) reads only `rcs`, set from `kcls()`, so no verdict or count depends on the register block. `NOT RUN` is `p1()`, counted, printed once per x (3 lines, op 2 only). N: every `debug(` in the file (grep) is either in `p0..pk`/`pkv` (each increments), or preceded by its own `nLines++`/`+= 2` (CASE two lines plus the conditional Z / `f_r0` line, PROBE, MAP, SUMMARY, the RAW lines, the image line, the F14 RAW lines in `k_end`, `k_e67oor`, FIFO, SWEEP, PHASE), or is the end line / `DEBUG_END_SESSION`. `nLines := 0` is the first statement of `main`. The RIG FAIL paths (`pins_ok`, `tables`) reach the end lines through `p0`. N excludes the end line and `=== END ===`, as in the other rigs. DEBUG: 30 records, 1,533 bytes of data (under the 5.8 KB proven).

**5. Logic unchanged apart from the pins, the disabled block and the end prints: held, with the author's disclosed extras.** The diff shows only these further changes: the restore order (DIRA before `WRPIN #0`, an improvement the author noted); INB to INA plus the shift in the snapshot, `f_acc` and the premise; `pins_ok()`; `q(2)`/`q(3)` always 0; `waitms(100)`. The F14 arms (counts, `$1FC`, EF-067/ALTD `$204`, FIFO, sweep) have no pin and no change except the register block.

**7. Ledger and errata: nothing blocks.** Ledger grep for SETQ/WRPIN/WXPIN/WYPIN/AKPIN:
- No finding contradicts the rig. EF-012 (a `WRPIN #0` resets a running smart pin with no DIR cycle) agrees with the restore; the set-up configures with DIR low, as the WRPIN page requires.
- E6 (DAC-noise `%00001` with DAC_MODE and TT = 00) does not apply: `REPO_V` = `%00001 << 1` has M[12:10] = 0, so it is the long repository, and OUT is 0 anyway.
- E7 (no-wait `RDFAST`) does not apply: the FIFO arm uses `rdfast #0` (D[31] = 0, the waiting form, EF-087).
- E1 (SETQ block transfer with an ALTx/AUGS/AUGD between) is deliberately run by `k_e67` (op 6) and `k_oor` (op 7), as the EF-067 and EF-142 controls; the header names EF-067 and EF-142 but never E1 (NIT 2). The F02 spans are not block transfers and have no ALTx between.
- E3: the rig uses `GETCT` without WC and `waitms`, both correct per the erratum.
- No other entry (EF-108, EF-139, EF-140..144, EF-202, EF-203) is contradicted.

**8. Build and run time.** `pnut-ts -d -l -o <scratch>/pj.bin`: **28,511 bytes**, as the author reports; 30 DEBUG records, 1,533 bytes DEBUG data; OBJ 17,704, VAR 22,204. Run time: the earlier runs of this program are in the ignored logs: `debug_261112-134418` ran from `13:44:19.660` (F02 header) to `13:44:21.558` (last line), 1.9 s, and `debug_261112-153305` from `15:33:06.565` to `15:33:08.430`, 1.9 s (F02 about 1.4 s, F14 about 0.5 s). This version prints about the same number of lines minus the nine register lines and plus one `BENCH` line, and adds 100 ms, so expect **about 2 s**. The proposed 240 s is far above that. It is also about the worst case in which every F02 run hangs (about 1,212 runs x 3 repeats x 50 ms + a clean-up each), so it is not wrong, only slow to report a hang; 30 s would still leave 15 times the normal time. Arbiter's choice; the manifest path form (`../../2026-11-evidence-trust/tests/...`) is right.

### Findings

**MINOR 1 — masks print as absolute bits, and the header and the author's note say relative (header, `fcls`).** For DIRx/OUTx/FLTx/DRVx the mask is the DIRA/OUTA change, which `fcls` compares with `$F << PA_BASE` (PA_BASE = 8). A TAKEN case therefore prints `mask $0000_0F00`, NOT TAKEN `$0000_0100`, STALE `$0000_0700`; the earlier run printed `$0000_000F` and so on, because the base was 0. The header's READINGS paragraph says "mask m relative to the base: TAKEN m = %1111, NOT TAKEN m = %0001", and the note above says "every mask the verdicts read is relative as before": true for the four smart-pin instructions (INA shifted down, `$0000_000F`) and false for the 32 DIRx..DRVx cases (and, as before, BITx, `$0000_00F0`). The class numbers and the SUMMARY/MAP lines are right; a reader comparing a CASE mask with the header, or with the earlier log's `$0000_000F`, would read a correct TAKEN as OTHER. Fix in the header's top note (and the same sentence in the README): "Masks: DIRx/OUTx/FLTx/DRVx print absolute DIRA/OUTA bits (TAKEN `$0000_0F00` = P8..P11, NOT TAKEN `$0000_0100`, STALE `$0000_0700`); BITx absolute register bits (TAKEN `$0000_00F0`); WRPIN/WXPIN/WYPIN/AKPIN bits relative to P16 (TAKEN `$0000_000F`). Read the class, not the mask." The legend line "mask bit k = base + k" can say "(pin or bit number base + k; DIRx..DRVx and BITx absolute, the smart-pin four relative to P16)".

**MINOR 2 — the header's older prose still says things that are false, and the top note covers them only by a catch-all.** After the new note, the text still states in the present tense: "Bare P2 board ... NOTHING attached"; "PINS P0..P7 and P32..P47 only" with the three pin paragraphs; the F02 set-ups ("FLTx starts with DIR high on P0..P7", "each of P32..P39 gets WRPIN ..."); and the whole REGISTER BLOCK paragraph ("first sets PTRA, PTRB, DIRA $FF ... DIRB $FF00 ... reads all eight registers"), which no longer runs. A reader of the header alone, or a ledger writer quoting "How proven" from it, could cite the wrong pins or a block that did not run. The note's sentence "The text below that names P0..P7, P32..P39 or P40..P47 describes the earlier run" does not cover "NOTHING attached" or the register block, which names none of those in its lead. Fix: put a short bold line before the older prose, "THIS RUN: P8..P23 only; the P0-P2 wire stays fitted and untouched; the register block (EF-202/EF-203) is NOT RUN. Sections PINS, WHAT IS READ (pins), and REGISTER BLOCK below describe the earlier run and are kept for the record", and change "NOTHING attached" to "nothing attached but the P0-P2 wire". The log side is already clear (the `BENCH:` line and the three `NOT RUN` lines).

**NIT 1** The `hp` VAR line lost its comment alignment after the inserted `nLines` line (`:378`); `RG_WINB`, `RG_INB_M` are now dead constants kept for the disabled code (stated in the comment); `PS_MASKB`'s comment can say "$FF, relative".

**NIT 2** The header does not name erratum E1 for the `k_e67`/`k_oor` ALTD arms or E7 for the waiting `RDFAST` of the FIFO arm. Both are by design (EF-067, EF-142; EF-087), so a reader of the new errata page should find one line: "E1 is run on purpose (EF-067, EF-142); the FIFO arm uses the waiting RDFAST, outside E7".

**NIT 3** `bench/manifest-rerun-c.txt:9-10` says only vo-j-005r and pn end on their abort paths. This rig also prints `=== END ===` after `RIG FAIL` (pins, tables) and after a per-instruction RIG FAIL verdict, so a runner PASS is not a verdict here either; add "and pj-setq-spans" when the line is added.

**Answer on the run time.** About 2 s from two earlier logs of the same program; 30-60 s is a sufficient hang limit, 240 s is safe.

Nothing was changed in the rig, the manifest or the README; no staging, no commits.

### Fixes applied to the P-J rig (2026-12-15, author) — header and comments only, no code change

- MINOR 1: the header now has a MASKS PRINT AS FOLLOWS paragraph (DIRx..DRVx absolute, TAKEN `$0000_0F00`; BITx absolute `$0000_00F0`; the smart-pin four relative to P16, `$0000_000F`; read the class, not the mask), and the legend line says the same. The sentence above in this file ("every mask the verdicts read is relative as before") is wrong for DIRx..DRVx and BITx and is superseded by this paragraph.
- MINOR 2: a bold THIS RUN line (P8..P15 and P16..P23; nothing attached but the P0-P2 wire; register block NOT RUN) now precedes the older prose; "NOTHING attached" is marked as the earlier run; PINS, WHAT IS READ, the set-ups and REGISTER BLOCK are labelled as the earlier run's record.
- NIT 1: the `hp` comment is aligned; `RG_WINB` (unreferenced) is removed; the other `RG_*` are marked unused in this run (kreg and the commented-out k_cwr lines still name them); `PS_MASKB`'s comment says "$FF, relative".
- NIT 2: the header names E1 (run on purpose by k_e67 and k_oor, EF-067 and EF-142) and E7 (does not apply: waiting RDFAST #0, EF-087).
- NIT 3: manifest untouched, for the coordinator.
- Rebuilt `pnut-ts -d`: 28,623 bytes (was 28,511; the longer legend string). No .bin or .lst in the repo; the file is ASCII.
