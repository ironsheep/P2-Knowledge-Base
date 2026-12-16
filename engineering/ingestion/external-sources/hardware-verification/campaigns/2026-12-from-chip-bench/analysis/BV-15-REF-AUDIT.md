# BV-15 reference audit (Group B log `headless_261215-160516`)

Record of the reference audit run on 2026-12-15 and re-run on 2026-12-16 at filing. It is the source of the
narrowings in EF-INDEX notes for EF-253 and EF-257 (arbiter ruling Q1, `FILING-PLAN.md`). It is not a ledger entry.

## Method

Two scripts, copied here from the session scratchpad so the audit is reproducible: `scripts/sn_cal.py` and
`scripts/other_arms.py`. Both read only the printed rows of the log. Neither touches the bench.

Argument handling (read before running):
- `sn_cal.py LOG [LOG ...]`: every argument is a log path; it parses the `SN bracket, row P2 1x` line and the
  `SN P2|P0 (...) <gain>: null code (slope) per run` lines. One log is enough. It prints, per pin and run, the raw null,
  the count offset of the pin's own calibrated midspan from 32,768, the calibrated null (raw + offset / slope), the
  spread and the c + a/g residual of both, and the ST borrowed code from raw and from calibrated nulls. The offset uses
  the mean of the start and end brackets (`CAL_START=1` would use the start bracket only).
- `other_arms.py LOG1`: one log path; it parses the `DR`, `AR` and `OD` rows. DR: Ro with the pad-path zero as the
  program takes it, with the zero re-referenced to the DAC's own code-0 reading (ZERO), and with both ends
  re-referenced (ZERO and FS). AR: P0's own 1x input as implied by the 150 kohm and the 15 kohm drive. ST: the density
  at the lent code (ODN) against the density after an overdrive. Its ST last block uses constants typed into the
  script (slope, lent code, raw and calibrated null from `sn_cal.py`'s output), not parsed values; it prints no DO
  figure (the DO line in its docstring has no code behind it).

Commands (run from `campaigns/2026-12-from-chip-bench/`):

    python3 -I analysis/scripts/sn_cal.py bench/logs/headless_261215-160516.log
    python3 -I analysis/scripts/other_arms.py bench/logs/headless_261215-160516.log

## Output summary

`sn_cal.py`:
- P2's calibrated midspan sits 236.5 to 242.8 counts above 32,768 (P0: 207.2 to 212.5). Calibrated P2 nulls at the five
  gains: 127.48 to 127.64 (spread 0.09 to 0.16 code, raw 1.44 to 1.50). Calibrated P0 nulls: 127.70 to 128.39
  (spread 0.57 to 0.67, raw 1.88 to 2.00).
- ST borrowed code from P2's null: 10x raw mean 127.375 gives 127; calibrated mean 127.500 gives 128. 100x: 127.500
  gives 128 either way.

`other_arms.py`:
- DR, zero re-referenced to ZERO (down pull / up pull, % from nominal): 990R -0.28..-0.33 / -1.31..-1.47 (program
  -1.04..-1.15 / -1.31..-1.47); 600R +0.60..+0.66 / -0.78..-0.81 (program -0.20..-0.44 / -0.78..-0.81); 124R
  +1.24..+1.42 / +0.12..+0.37 (program +0.84..+1.04 / +0.12..+0.37); 75R +1.54..+2.56 / +1.56..+1.86 (program
  +0.91..+1.97 / +1.56..+1.86). Pooled over all rows and both pulls: program -1.47 .. +1.97 %; ZERO reading
  -1.47 .. +2.56 %. Re-referencing both ends gives +151 % to +369 % for the 2 V modes' up pull (nonsense).
- AR: R0 implied by the 150 kohm drive 501,924 to 502,381, by the 15 kohm drive 475,918 to 478,876; the two
  disagree by 4.9 to 5.5 % (ratio 1.049 to 1.055). Rx: 150 kohm 503,534 to 504,495, 15 kohm 498,994 to 500,167; the
  two differ by 1.09 %, 0.87 %, 0.91 % in runs 1, 2, 3.
- ST: density at the lent code (ODN) 0.49 at 10x and 0.60 to 0.605 at 100x; after the overdrive 0.49 and 0.594 to
  0.605. Lent code 127 at 10x is 0.375 below the raw null and 0.520 below the calibrated one; 128 at 100x is
  0.500 above the raw null and 0.483 above the calibrated one.
- TH scale: 3,907.8 to 3,909.1 ppm of span per code against 3,921.6 nominal; 75 codes = 0.2931 to 0.2932 of the span.

## Narrowings the ruling states, and whether the output supports each

| Narrowing (ruling Q1) | Supported by the output? | Filed as |
|---|---|---|
| EF-253: the range -1.5..+2.0 % depends on the zero reference; under the ZERO reading it is -1.5..+2.6 %; a sensitivity, not a correction; the +-25 % class is unaffected | Yes: -1.47 .. +2.56 % under ZERO; every value is far inside +-25 % | EF-INDEX note on EF-253 |
| EF-257: "at the null's density" overstates. At 100x the density at the lent code is 0.60 and the target is the rounded code; at 10x the lent code 127 against 128 is a tie | Yes: ODN 0.60 to 0.605 at 100x; 10x calibrated null 127.500 sits 0.520 above 127 and 0.480 below 128 (raw 127.375 gives 127, calibrated gives 128) | EF-INDEX note on EF-257 |
| EF-252: |d0 - d2| of 267 to 524 ppm is stated finer than the arm's resolution of about 1,000 ppm | **No.** Neither script computes any DO figure, and no printed resolution of about 1,000 ppm appears in either output. The only 1,000-ppm figures are the program's own class limits (`|d2|/10 + 1,000`, the drift limit), which are not a measured resolution. | **Not filed. Held; reported to the arbiter.** |
| Other lines: AR nominal drives disagree by 5 %, Rx agrees to 0.9 % | Partly: the 5 % holds (4.9 to 5.5 %); Rx agrees to 0.9 % in runs 2 and 3 and 1.09 % in run 1 | Recorded here only; not a note on a ledger entry |
| TH unaffected | Yes: TH is a DAC-code comparison; the per-code scale is 0.3 % under nominal and moves no trip | Recorded here only |
