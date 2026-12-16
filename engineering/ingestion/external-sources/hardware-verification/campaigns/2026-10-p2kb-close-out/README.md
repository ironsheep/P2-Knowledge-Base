# Campaign — 2026-10 P2KB close-out, bench round 1

**Purpose:** settle on real silicon the questions the P2KB close-out study
(`engineering/analysis/2026-10-08-p2kb-close-out-study.md` §5) found that **no ingested source
answers**. Stephen's rule (2026-10-08): "we only do bench runs for things that are not covered in
our ingested source documentation." Group D of the study re-checked the queue against every source
first and killed five questions; these eight programs carry the nine that survived
(`engineering/analysis/2026-10-08-p2kb-close-out-evidence/bench-groupD-recheck.md`).

**Result:** run by Stephen 2026-10-09, first run each (logs `debug_261009-1238xx`..`-124012`, not
versioned). **Seven decided → EF-093..EF-100; one (VO-J-029) gave NO VERDICT from a rig defect** — its
repeatability check compared the per-repetition marker — was fixed, and its rerun the same day
(`debug_261009-125412`) decided it → EF-101. **All eight decided.** Each `.bin` that ran was
byte-identical to a build of the committed source.

| # | Test (`tests/`) | Row | Question | Pins | Verdict | EF |
|---|---|---|---|---|---|---|
| 1 | `test-vo-s059-xoro-zero-seed.spin2` | VO-J-029 | what `??x` returns with `x = 0`, and `x` after | none | ABSORBING (rerun; the first run's rig defect fixed) | EF-101 |
| 2 | `test-vo-s037-cogatn-self.spin2` | VO-J-030 | does `COGATN(1 << COGID())` strobe the issuing cog? | none | DELIVERED (all four forms) | EF-099 |
| 3 | `test-vo-g028-hw-stack-overflow.spin2` | VO-J-031 | what a 9th/10th push loses; the stored entry width | none | DROP-OLDEST; 32-bit entries | EF-094 |
| 4 | `test-vo-s304-pwm-x-zero-fields.spin2` | VO-J-033 | PWM with `X[15:0] = 0` / `X[31:16] = 0` | P4 (never driven) | ZERO = 65,536 (both fields, both modes) | EF-100 |
| 5 | `test-vo-j-028-y-written-dir-low-counter-modes.spin2` | VO-J-028, VO-J-034 | does a Y written in reset survive, nine counter/ADC modes; NCO duty with Y = 0 | P4–P6 (P5, P6 driven) | ORDER-SAFE, all nine; duty Y = 0 CONFIRMED | EF-097, EF-098 |
| 6 | `test-vo-f372-usb-wrpin-on-running-pair.spin2` | VO-J-032 | a live `WRPIN` drive ↔ sniffer on a running USB pair | P0/P1 (driven) | SURVIVES | EF-093 |
| 7 | `test-vo-j-006-lut-share-block-load-and-spin2.spin2` | VO-J-006 | does a block load propagate through LUT sharing; a Spin2 sender | none | PROPAGATES; start-up image arrives; receiver COGINIT resets | EF-096 |
| 8 | `test-vo-j-005r-streamer-capture-ceiling-and-skew.spin2` | VO-J-005 | streamer pin-capture ceiling; filter skew | P32–P47 (P32 driven, P36–P47 held low) | no ceiling to 1 sample/clock; filter delay N + 1 | EF-095 |

**Round 2 (one test, written 2026-10-09):**

| # | Test (`tests/`) | Row | Question | Pins | Verdict | EF |
|---|---|---|---|---|---|---|
| 9 | `test-vo-j-035-usb-wxpin-on-running-pair.spin2` | VO-J-035 | does a WXPIN re-issued or changed FS ↔ LS on a running USB pair take effect (its baud) and leave the next packet intact, after a long and a short settle? | P0/P1 (driven) | SURVIVES (rerun; the first run's rig defect fixed) | EF-102 |

**#9, first run** (`debug_261009-140053`, 2026-10-09; `.bin` 24,942 bytes, byte-identical to a build
of the committed source): **NO VERDICT** — gates K and N1 failed (RIG FAIL), and L and S also failed.
Every arm, every round: n = 0, no status event, baseline `$0C` (steady + SE0). Gates P, Q, O held; N2
and X held only because nothing arrived. The receiver saw no SOP from any packet, controls included.
**Rig defect, not a result:** every arm sent SOP straight from the host IDLE state, which with nothing
attached is SE0 (the host's 15k pull-downs, `silicon-doc-text.txt:4597`; the baseline reads it). The
test this one was built from (#6, EF-093, same pair) drove J (`WYPIN #3`) and let it settle before
every packet, and its packets arrived. The event mask (status bits 4–15) hid the line-state bits, so
this run cannot show whether the transmitter sent anything.

**#9, rework (2026-10-09, 30,214 bytes):** every arm drives J and settles before its WXPIN site; the
line is judged on bits 2..0 (J = %001) — a miss where J was driven at full speed is a RIG FAIL, a miss
at low speed (gate JL) or on D2 (gate JD) takes those arms out of the verdict, as gate L does; bit 3
(steady), the DP-IN wait and the line states seen are printed, not judged (none of them has been
observed on silicon). Written by a fresh agent, reviewed adversarially (one conditional blocker: a
DP-IN gate resting on unobserved behaviour — made an observation; one major: the low-speed J and bit 3
were hard-gated — degraded like gate L), fixed, and the fixes checked by a third agent (PASS; one
header miscount corrected). On the run sheet as #9 RERUN.

**#9, rerun** (`debug_261009-145113`, 2026-10-09; `.bin` 30,214 bytes, byte-identical to a build of
the committed source): **SURVIVES** — every gate held, all 15 arms 5 of 5, each WXPIN arm's packet GOOD
in the new speed's duration window; a separate parse of the 75 raw records re-derives the same verdict
→ **EF-102**.

**Round 3 (one test, written 2026-10-10, «#422»; Stephen chose to settle it before the close-out release):**

| # | Test (`tests/`) | Row | Question | Pins | Verdict | EF |
|---|---|---|---|---|---|---|
| 10 | `test-vo-j-036-qsqrt-rounding.spin2` | VO-J-036 | how do `QSQRT` and Spin2 `SQRT` round a root that is not exact — truncated, nearest or up? | none | FLOOR on both paths, 21,003 / 20,992 cases | EF-104 |

**#10** (`debug_261010-161757`, 2026-10-10; `.bin` 11,848 bytes = the build): first run, GATE C passed, no
GATE R failure; the verdict and all 22 raw distinguishing rows re-derived off the board with an exact
integer square root. Written and reviewed in-session (not by separate agents, unlike rounds 1–2): its
classifier was model-checked against a brute-force reference over every N < 5,000 before the run, which
found and fixed an off-by-one in the CEIL test.

**Nothing attached.** Every program is bare-board: pins come only from the bench's free set
(P0–P7, P32–P47), and the smart-pin tests route between neighbours through the relative-pin input
selectors. VO-J-032 names one conditional fallback (a second USB pair with jumpers P0→P2, P1→P3)
used only if the bare pair reports INCONCLUSIVE.

**How each was made.** Written by a fresh agent from the recheck's specification and the house
exemplars (`2026-09-p2-errata-predictions/tests/test-so9-dac-mode-adc-enable.spin2`,
`2026-10-kb-findings/tests/test-f526-sync-tx-prime-in-reset.spin2`,
`2026-09-p2-errata-predictions/tests/test-divide-by-zero.spin2`); reviewed adversarially by a
second fresh agent before any run; fixed; the fixes checked by a third. Each prints its
pre-registered readings before measuring, gates its verdict on in-run controls, bounds every wait,
and reports from cog 0 only (`DEBUG_COGS = %0000_0001`). Every configuration word and opcode
quoted in a header was read back from the `pnut-ts -d -l` listing (v1.55.8).

**Where things live.** The `.spin2` sources here are the versioned record and are what runs.
`.bin` files are never committed; build with `pnut-ts -d <file>`. Each run's console log is saved
by Stephen and its result is entered as an `EF-NNN` in `../../P2-EMPIRICAL-FINDINGS.md`, then the
row in `../../VERIFICATION-OPPORTUNITIES.md` is marked `DONE → EF-NNN`. Once accepted, a test file
and its result are frozen.

**What a result decides** is stated on each row in `VERIFICATION-OPPORTUNITIES.md` and in each
program's header (*WHAT IS DECIDED*). The study rows waiting on these results are S-037, S-059,
S-304, S-324 (F-372), S-394, the gaps G-006, G-027 and G-028, and F-386's ten mode pages (VO-J-028).
VO-J-006 also feeds the LUT app-note punch-list item and P2AN007.

## Rig review: VO-J-005r pins moved for the re-run (2026-12-15) — pending independent review
EF-095 was taken on P32–P47 (pin group %100). The bench board breaks out P0–P31 only, so the entry is void until re-run on cleared pins.
`test-vo-j-005r-streamer-capture-ceiling-and-skew.spin2` now uses P16–P31 (group %010, "select pins 47..16", whose lower 16 pins are P16–P31):
BUS/MON_R/MON_F/NULL = P16/P17/P18/P19 (`BUS` 32 → 16), `GUARD_LO` 32 → 16, `WEAK_LO` 36 → 20. EF-095's claim (one sample per clock in the 4-, 8- and 16-pin
modes; an N-flip-flop filter at tap 0 delays its lane by N + 1 clocks) does not name a pin group, so the move keeps it; the lane map P(16+N) is checked by gate A.
Encodings: `CAP_4P_X` `$E0C0_0400` → `$E0A0_0400`, `CAP_8P_X` `$E0CE_0400` → `$E0AE_0400`, `CAP_16P_X` `$F0C0_0400` → `$F0A0_0400`
(base << 17 = `$0020_0000`); inline `WYPIN ycnt,#BUS` `$FC27_C420` → `$FC27_C410`. Header text, printed lines and comments follow.
End lines: `ln_out()` counts lines; `finish()` (every terminal path) prints `--- end of report: N lines above ---`, waits 100 ms, prints `=== END ===`,
then `DEBUG_END_SESSION`; the earlier `=== END ===` in the report was removed so it is printed once, last.
Built `pnut-ts -d` 22,982 bytes, 2 DEBUG records, 24 bytes DEBUG data; text only. Status: pending independent review.
