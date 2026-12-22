# BV-37 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261222-160021.log` (L = log file line), program `CF/tests/test-bv-37-rdpin-c.spin2`
(S = program line). One board, 200 MHz, 2026-12-22. Second reader.

**Order kept.** Blind verdicts were recorded before `CF/analysis/BV-37.md`, the retrospective or the first reader's
scripts were opened. The comparison is the last section.
**Method.** `/tmp/claude-1000/s/339677076628/scratchpad/sr586/bv37.py`: line count; C against bit 31 of D in every
printed run-1 token and every at-rest read; Spin2 values against the PASM2 D. Totals over 3 runs are program counts.

## 0. Log integrity
Printed 190 report lines, counted 190; `=== END ===` present.

## 1. VO-J-212
**Pre-registered** (S:106-118): C = Z[31] / C = 0 / OTHER / INCONCLUSIVE / NO VERDICT; Spin2 WHOLE VALUE / BIT 31
CLEARED / OTHER / INCONCLUSIVE / NO VERDICT.
**Legs** (arm P), from raw: scope armed C 1 with D 0; raw ADC high D `$FFFF_FFFF` with C 0, Spin2 `$7FFF_FFFF`;
triggered C 0; span read `$1234_0032` C 0. Both C values and a C unlike bit 31 are seen by this path.
**Values**: no printed read in %01011, %01101, %01110, %11101 or %11111 has C unlike bit 31; Spin2 `RQPIN()` and
`RDPIN()` equal D in 72, 72, 72, 120, 120 of the same numbers of values, bit 31 set in 48, 48, 48, 72, 72.
**Verdict: C = Z[31] and Spin2 WHOLE VALUE in all five modes.**

**Attack and limits.** In the count modes the counts run -7 to 7, so bits 31..3 are alike and C following any of them
reads the same; only the receive modes' 32-bit words tell Z[31] from Z[30] and Z[0]. Reads came 650 to 820 clocks
after an edge (header). %01110 with Y[0] = 0, sync receive with X[5] = 1 and other word sizes were not run.

## 2. Summary
| Arm | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| VO-J-212 | C = Z[31], WHOLE VALUE, five modes | yes | no |

## 3. NOT CHECKED
Recompile and the `.bin` hash; the engine code past S:520; runs 2 and 3 of the stepped reads (not printed).

## 4. Comparison with the first read
**AGREE** on every mode (its 77 tokens a mode recount the same). The draft sentence omits two limits that bear on the
served claim. Replacement: "On one board at 200 MHz, in modes %01011, %01101, %01110, %11101 and %11111 under the
settings run, the C flag of `RDPIN`/`RQPIN` equalled Z[31] in every read the program counted, and Spin2
`RDPIN()`/`RQPIN()` at rest returned the same 32 bits. In the count modes the values were -7 to 7, so bit 31 was not
told apart from the lower sign bits; reads were 650 to 820 clocks after an edge."
Retrospective: "in every read" becomes "in every counted read".

**EFs.** EF-407: agrees (C is not the top bit in ADC raw mode). EF-352, EF-381: agree. EF-230: consistent only; the
entry records Z, and cites v55 for Spin2's bit 31 (V55:543), without a measured C. EF-351: extends. EF-391, EF-234,
EF-097, EF-380: context.
