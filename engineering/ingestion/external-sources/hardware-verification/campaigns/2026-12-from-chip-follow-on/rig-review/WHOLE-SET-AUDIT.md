# Whole-set audit: the twelve follow-on bench programs, task 567

Date 2026-12-18. Fresh read-only auditor. Compiled scratch copies with pnut-ts 1.55.13; changed no program, plan, runner or register.

**Whole-set audit: PASS (0 BLOCKER, 0 MAJOR, 3 MINOR)**

## Pins (all inside P4-P23, pairwise disjoint)

| Program | Pins | Note |
|---|---|---|
| BV-16, 17, 18, 19 | none | BV-16 SETSE1 and SETQ2 operands are LUT events and addresses; BV-19 streamer words have e=0, so no pin |
| BV-20 | P4, P5 | P5 reads P4 by A = -1 |
| BV-21 | P7, P8, P9 | P9 reads P8 by -1; P6 unused |
| BV-22 | P10, P11 | 4 and 5 are cog numbers |
| BV-23 | P12-P15 | P14 reads P12 by -2 |
| BV-24 | P16, P17 | P16 reads P17 by +1 |
| BV-25 | P20-P23 | arm pins P20+m with partner pin ^ 1; P21 reads P20 by -1 |
| BV-26-0, BV-26 | P62 only | plain serial TX, no debugger |

Nothing touches P0-P3, P24-P31, P58-P61 or P63 by the program's own code.

## Size and hang limits

| Program | .bin | OBJ | VAR | DEBUG data | Header limit | Expected run | Worst case |
|---|---|---|---|---|---|---|---|
| BV-16 | 24,467 | 15,248 | 2,000 | 3 | 60 s | ~35 s | ~50 s |
| BV-17 | 17,139 | 7,920 | 592 | 3 | 10 s | ~1 s | ~4 s |
| BV-18 | 21,011 | 11,792 | 1,792 | 3 | 10 s | ~1 s | 6.7 s with download |
| BV-19 | 22,783 | 13,564 | 95,000 | 3 | 180 s | 20-60 s | <63 s |
| BV-20 | 36,119 | 26,900 | 171,904 | 3 | 120 s | 10-30 s | ~95 s |
| BV-21 | 31,467 | 22,248 | 219,200 | 3 | 120 s | 25-75 s (unmeasured) | <80 s |
| BV-22 | 32,251 | 23,032 | 26,864 | 3 | 90 s | 5-15 s | ~64 s |
| BV-23 | 31,335 | 22,116 | 42,008 | 3 | 60 s | 10-20 s (unmeasured) | <30 s |
| BV-24 | 23,315 | 14,096 | 9,680 | 3 | 30 s | <10 s | <15 s |
| BV-25 | 36,771 | 27,552 | 187,916 | 3 | 60 s per load | ~11 s | ~29 s |
| BV-26-0 | 6,408 | 128 | 4 | none (no -d) | 10 s | ~1.1 s | |
| BV-26 | 13,460 | 7,180 | 920 | none (no -d) | 10 s | ~2 s | |

DEBUG data is 3 of 10,748 bytes (limit 5.8 KB). Every limit equals the manifest and run-sheet value; every .bin equals the run-sheet figure.

## Findings

1. (Closed) BV-17 `test-bv-17-ret-push-pop.spin2`: cls_hub (:755), the hub pads, hub_saved (:930) and hub_pushed (:955) were changed after the last review (R4, fixed in code; .bin grew 16,023 to 17,139). They have now had a fresh decoded review, "Round 3" in BV-17.md: READY, no finding. Not a finding of this audit.
2. MINOR, BV-23 header about :418-420: CLKSET in a DEBUG build touches P63 (the debugger's repository pin), against the plan's "only P62 above P31". The header says so; no pad is driven by the program, and the next load's reset restores it. Fix: none needed beyond keeping the header text.
3. MINOR, BV-20 header :460 and BV-20.md round 2: the size is given as 36,171 bytes; the build is 36,119. It only feeds the download-time estimate. Fix: change the figure.
4. MINOR, BV-25 header :54 and :916: loads 2 and 3 still say "SEED (+ n)", but after the late edit "+ n" needs IN as found = 1 (:897, :900); with IN 0 a small count is OTHER, and :906 says so. Text only, no wrong verdict. Fix: reword to "SEED, or SEED + n when IN was 1".

## The three late edits (and a fourth)

- BV-23 (`slow_rig()` :714-726, `WH_REF` :466, :1093, :2628, call at :679): diffed against the reviewed copy; only these and the ARM TABLE numbers differ. The loop G_D to G_K prints a RIG FAIL for each arm of the slow part whose own row failed, not those refused. About 39 cited ARM TABLE lines were printed and each lands. PASS.
- BV-25 (arm F, :897 and :900 `... and rv(R_F0, 0, XI_I0) == 1`, header :63-65, prediction text :2685-2687): diff against `bv25v3/t.spin2` shows only the header text, "230" to "242", sizes and these two conditions; engines identical. PASS.
- BV-26 (`op(act, OP_NEW, ..., F_RUN | F_NOWC)` at :640 for `take()`): argument-identical to what `take` sent, minus the record update; in the full-pool arms nothing is handed out. ARM TABLE lines 673, 677, 679, 731 and the canary :119 verified. PASS.
- BV-17 (not on the list): finding 1, now reviewed in BV-17.md Round 3 (READY).

## Checked, and how

- All twelve compiled clean from scratch copies; .bin, OBJ, VAR, DEBUG sizes in the table; equal to the headers and the run-sheet.
- Pin operands extracted and read in code per program (scratch script and greps); partner pins by relative selector resolved.
- Cross-program state: the chip reset between loads clears smart pins, locks and clock mode; hub and LUT are written before they are read in each program; BV-25 follows the power-cycle and no other program uses P20-P23; BV-23 restores 200 MHz via `clock_to(C_FAST)` and its failure shapes are documented; BV-26's pool "as found" is read after a reset. No program assumes what an earlier one leaves.
- `=== END ===` is printed only inside each `finish()` (canary :119), after the "end of report: N lines above" line and a 100 ms wait, then `repeat`; no DEBUG_END_SESSION; BV-20 :873 and the other mid-run calls go through `finish()`.
- Construction: no non-ASCII; no line over 118 columns; `DEBUG_COGS = %0000_0001` in all ten -d programs; no printed line starts "Cog"; the one backquote is a BV-20 header comment (:102), not printed. The closing line is identical in eleven programs; BV-26-0 prints only the marker, so a uniform closing-line check must skip it.
- 24 VO rows: each VERDICT text sits in exactly its planned program (BV-16: 178, 183, 185, 187; BV-17: 180; BV-18: 107; BV-19: 063; BV-20: 095, 189, 151; BV-21: 182, 186, 188, 194, 196; BV-22: 177, 191; BV-23: 181; BV-24: 193; BV-25: 179, 192, 190, 195; BV-26: 184).
- Reviews: last verdict READY in all twelve; disk copies equal the "as staged" figures or differ as the "After" sections say.
- Manifest `manifest-follow-on.txt` and `RUN-SHEET.md` read: BV-25 is lines 29-31, the first; no pin shared; limits equal the headers; the two nodebug lines carry `nodebug@2000000` and expect END; no source listed both ways (the runner refuses that).

## Not checked

- Nothing was run on silicon. The chip reset's effect on smart pins and locks is taken from the plan and reviews.
- Each RIG FAIL path was not traced beyond the reviews; the engines (DAT) were not decoded.
- BV-21 and BV-23 run times are unmeasured.
- The manifest and run-sheet were still being written by the arbiter when read.

Left running: none.

## After the audit (2026-12-18, the arbiter)

- Finding 3: fixed in BV-20's header (a comment; the build is unchanged at 36,119 bytes). BV-20.md keeps the figure its
  reviewer was given.
- Finding 2: no change, as the audit says. The debugger owns P63 in every `-d` program.
- Finding 4: no change. "SEED + n" is the name of a printed class, and the header defines it with IN = 1 (:63-65).
- All twelve compiled again after this: clean, every `.bin` size equal to the run sheet's.
- The manifest ran through `run-bench.sh` against the stub terminal with the real `pnut-ts`, under `bash` and
  `bash --posix`: 14 loads in order, `-b 2000000` and no `-d` on the two `nodebug@` lines only. A stop at line 40 and a
  resume with `--from 40` loaded each line once.
