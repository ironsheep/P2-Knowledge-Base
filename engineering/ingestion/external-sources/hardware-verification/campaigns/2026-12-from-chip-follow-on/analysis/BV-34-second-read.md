# BV-34 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-155957.log` (L = log file line), program `CF/tests/test-bv-34-wait-release.spin2`
(S = program line). One board, 200 MHz, 2026-12-22. Second reader.

**Order kept.** Blind verdicts were recorded before `CF/analysis/BV-34.md`, the retrospective or the first reader's
scripts were opened. The comparison is the last section.
**Method.** `/tmp/claude-1000/s/339677076628/scratchpad/sr586/bv34.py`: line count; r, F and r - F read from the
printed per-x rows. Those rows collapse runs and phases, so the per-run maps are the program's.

## 0. Log integrity
Printed 127 report lines, counted 127; `=== END ===` present.

## 1. VO-J-205
**Pre-registered** (S:88-101): FIXED r / VARIES / MISSED / MATCHES-NONE / INCONCLUSIVE / NO VERDICT, per form.
**Legs** (S:103-113): WAITCT2 r = 4 (EF-284); NEVER ends at its timeout in 1568 of 1568. Held.

| Wait | F | r | r - F |
|---|---|---|---|
| WAITCT2 (+ leg) | 2 | 4 | 2 |
| WAITSE1, rise and fall | 12 | 14 | 2 |
| WAITPAT, high and low | 11 | 13 | 2 |
| WAITATN | 2 | 4 | 2 |
| WAITXFI, 64x1 / 65x1 / 21x3 / 16x4 | 68 / 69 / 67 / 68 | 70 / 71 / 69 / 70 | 2 |

PLAIN and SETQ forms are alike; a wait entered with the flag set takes 2 clocks. TESTP first reads P4's new level at 9.
**Verdict: FIXED for every wait, both forms.** WAITXFI is the command's clocks + 6.

**Attack.** r - F = 2 is measured against a POLL on the same path, so pad and strobe delays cancel in it; r itself
holds them. F for WAITXFI is the first clock a poll can see the flag, not an independently known end of the streamer.

## 2. EF-323
EF-323's figures are length + 10 from a `GETCT`. Its program (`test-bv-06-streamer-events.spin2`, `s_go`) is
`getct` / `waitx #0` / `xinit`, so XINIT starts 4 clocks after that `GETCT`: **length + 6 from XINIT's start**, the
same as here. The program header (S:26-27, :134) and its printed sub-reading say + 8, leaving out the `WAITX`.
They are wrong; no measurement is affected.

## 3. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| VO-J-205 | FIXED: SE1 14, PAT 13, ATN 4, XFI length + 6 | yes | no |

## 4. NOT CHECKED
Recompile and the `.bin` hash; the engine code past S:600; the per-run, per-phase maps (not printed raw).

## 5. Comparison with the first read
**AGREE** on every row and on §3, that EF-323 gives command length + 6. The draft sentence and the retrospective row
claim no more than the run shows. One precision for the draft: "the wait ended at 14 clocks" is "the instruction after
the wait started 14 clocks after the start of the source instruction".

**EFs.** EF-323, EF-284, EF-176 (6 clocks GETCT to GETCT is r = 4), EF-204 (F = 2), EF-363 (TESTP 9): agree.
EF-205, EF-020: consistent.
