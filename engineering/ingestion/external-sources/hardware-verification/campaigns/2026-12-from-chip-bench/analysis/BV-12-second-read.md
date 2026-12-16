# BV-12 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160419.log` (L = log line), program `tests/test-bv-12-adc-internal.spin2`
(S = program line). Bare board, P32, P33, P36, P38 and the spans P0-P15, P32-P47, nothing attached, Rev C, N = 1.
Written without opening any first-analysis file (`BV-12.md` did not exist when I started). The log carries no
usable measurement (section 1); the checks are of the controls and legs, arithmetic and the code that gates the
verdicts.

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line L148 | `--- end of report: 127 lines above ---`, whole |
| Report lines from the `=== BV-12` title (L21) to L147 | 127, all `Cog0`, no gap. N matches |
| End marker | `=== END ===` L149 |
| `WORDS` L42 | `ADC GIO $0010_0030`, `ADC VIO $0010_8030`, `ADC FLOAT $0011_0030`, `A = OUT $4000_0030`: SSSSS = $30 >> 1 = %11000 (ADC), TT %00; the line says `equal to the hand-decoded words: yes` |
| Time base | `finish()` waits `waitms(100)` between L148 (22.292) and L149 (22.308): **16 ms**, as in BV-08 (and not as in BV-07, 09, 10 where it is 96 ms). Engine waits "within their limit" (nominally 100 ms) expire in 0 to 16 ms: arm S L94 22.107 -> L95 22.107; arm SP L116 .160 -> L117 .169; arm D L77 .473 -> L78 .489 |

LOG TAIL LOST does not apply. The 16 ms gap is a property of this run's cog 0 timed waits (see section 7).

## 1. What the data are

Nothing produced a signal.

- Arm Y (L44-L53): all 10 rows, including the raw X-only control and the SINC3 + leg, read `periods (rises 2-7) 40021 40021 40021 40021
  40021; timeouts 7`. 40021 is the engine's WAITSE1 timeout (40,000 clocks plus 21 of overhead; "first rise from the base target 40037"
  is the same thing). Every one of the 7 rises timed out in every row and run: the ADC pin's IN never rose in the window. The expected raw period
  is 32 (SD:4264); it was never seen.
- CAP-T (L61): `pad P38 at f 2,4..19: 00000000000000000` = 17 zeros (f = 2, 4 .. 19). A plain P38 driven high read low at every f
  (expected 0 then 1). Its stamps failed (`first row off: 2`, L62).
- Arm F (L66-L67): IN of P32 at f 2, 4 .. 75 all 0; the + leg row at f 2000 reads 0 (expected 1).
- Arms D, S, SP, C: the first engine of each arm "did not report done within its limit" (L78, L95, L117, L138). Every result long in those
  arms is its initial 0: D knees -1 (the program's "no rise" value); S first reports `$0000_0000`; SP every Z0, Z1, GIO, VIO read `0..0`;
  C every count `0*`.

## 2. Each verdict, from the raw values

| Item | Raw | Reproduced |
|---|---|---|
| Y control | periods 40021 not 32; timeouts 7 (need none) -> control FAILED | yes (L55) |
| Y - leg | judged with the control; same rows -> FAILED | yes (L56) |
| Y + leg | periods 40021 not 320 -> FAILED | yes (L57) |
| Y verdict | NO VERDICT | yes (L59) |
| CAP-T | all f read 0: pad never high; sweep not monotone-0-to-1; stamps off -> FAILED | yes (L63) |
| F control | CAP-T failed; stamps off at row 2 -> FAILED | yes (L70) |
| F + leg | f 2000 reads 0 (needs 1) -> FAILED | yes (L71) |
| F - leg | SINC2 8192, AKPIN at 200, TESTP at 206 reads 0 -> held | see below |
| F verdict | NO VERDICT | yes (L73) |
| L | placed from F's knee; F failed -> NO VERDICT | yes (L76) |
| D | CAP-S rows not run (engine lost); `XFI 0`; NO VERDICT | yes (L93) |
| S3, S2 | first reports 0, controls not run -> NO VERDICT | yes (L105, L115) |
| SP GIO, VIO | bracket `no` at all 8 groups; control, + leg, - leg not run -> NO VERDICT | yes (L135, L136) |
| C | printed only, 0 counts | n/a |

**F - leg "held" is vacuous.** The leg needs IN low after the acknowledge, and a dead pin reads low at every f. It held here for the same reason the + leg failed.
It supports nothing; it is not evidence that the AKPIN worked.

Sentinels read as data (lines printed by the program, none gating): D L85 `lane skew -13` is knees (-1) - (-1) - 13 with both knees the
"no rise" value -1; L87 `B ... 0` likewise; L92 `(-1, -1, 0)`; S L96-L98, L106-L108 `samples equal: yes` and L101, L111 `first report equals start 1's: yes yes yes` are
equalities of dead zeros; SP L131-L134 `FLOAT mean less (GIO+VIO)/2 ... 0` and `widest within-group range 0 counts` are differences of dead zeros. None of these
may be quoted as "no spread" or "equal"; they are all-zero, un-run data.

## 3. Why it fails (what the log supports)

All arms fail, including those whose engine reported (Y, CAP-T, F). The same pins, P32 and P38, in the same chip session, neither run the ADC (Y, F)
nor show a plain drive (CAP-T). The engine timing is right where it can be checked: arm Y's engine runs (11 rows, each a row, twin and release twin, 3 runs: about 99 runs if RUNS = 3, which I took from the
`runs` loop but did not confirm)
took L43 21.104 to L58 21.290 = 186 ms, about 1.9 ms a run; seven timeouts of 40,021 clocks are 280,147 clocks = 1.4 ms at 200 MHz, so the engine's clock
is 200 MHz. So the engine's CT-based timeline is at 200 MHz, while cog 0's waits (via `clkfreq`) are short (section 0). Both can hold if cog 0's `clkfreq`
variable differs from the chip's real clock. The dead pins are a separate failure (the pin drive in CAP-T and the ADC output in Y and F). I could not
tell from the log whether P32-P47 are set up wrongly in the engine (S:2361-2689 engines EV, TM, CP, SP) or the failure is in the setup common to all
engine paths. The stamps failure in CAP-T and F (`first row off: 2`: the section length less its WAITX counts is not one value per path) points to the
timed section itself not being the one designed, so the CT1 frame of the rows is not trusted.

## 4. Reference frames

There is no analog reading in the log to compare, so no number can carry a reference-frame error. Design check of SP, the arm that would have mattered:
- the bracket per pin uses that pin's own Z0 and Z1 (`z0 < g < (z0 + z1)/2 < v < z1`, S:2159): the run's own calibration, not a global midpoint;
- `FLOAT mean less (GIO+VIO)/2` is per pin, using that pin's own GIO and VIO means (S:2299-2319): own calibration;
- PINS-DIFFER (S:2168-2201) compares the pooled raw 13-bit counts of different pins at one reference, and says "counts of the 13-bit sample"; it
  claims a difference in reading, not in offset, which avoids the BV-15 defect. The within-group and group-mean ranges (S:2203-2239) are raw counts too.
No concern in the design. Not testable on this log.

## 5. Summary table

| Arm | My verdict | Printed reproduced | VOID | Reference-frame concern |
|---|---|---|---|---|
| Y VO-J-092 (every Y) | NO VERDICT (no IN rise in any row) | yes | yes | no (no data) |
| CAP-T | FAILED | yes | yes | no |
| F g5-9 | NO VERDICT | yes | yes | no |
| L g5-9 | NO VERDICT | yes | yes | no |
| D g1 | NO VERDICT (engine lost) | yes | yes | no |
| S3 SINC3 | NO VERDICT (engine lost) | yes | yes | no |
| S2 SINC2 | NO VERDICT (engine lost) | yes | yes | no |
| SP GIO | NO VERDICT (engine lost, bracket no) | yes | yes | no |
| SP VIO | NO VERDICT (engine lost, bracket no) | yes | yes | no |
| C g5-26 (printed only) | no data | n/a | yes | no |

VOID list: the whole run. Causes, from the log: (1) the ADC on P32 produced no IN rise in the 40,000-clock window in any row (arm Y, F); (2) a plain P38
did not read high after DRVH (CAP-T), and the CT1 stamps are off in CAP-T and F (the timed section is not the designed one); (3) the first engine of
arms D, S, SP and C did not report inside a limit that cog 0 enforces at 0 to 16 ms instead of 100 ms (section 0, section 3).

Points I could not reproduce: none from the printed values. Not determined: the cause of (1), (2), (3).

## 6. NOT CHECKED

- The binary hash and the build.
- The SP engine and the CAP-T engine path by reading the code line by line (S:2361-2950); I did not find the failing instruction.
- `clkfreq` and the pin states during the run (not in the log).

## 7. Link to BV-08

BV-08 (`headless_261215-160338.log`) shows the same two signatures: waits that run short (16 ms for `waitms(100)`, engine waits of a few ms) and engines
"not reporting" from their first row. BV-12 adds data (arm Y, CAP-T, F) in which engines did report but the pins gave nothing. BV-07, BV-09 and BV-10
show neither. This is a correlation across runs, not a diagnosis.
