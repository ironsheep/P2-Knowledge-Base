# BV-12 adc-internal, re-run 2 (diagnostic run): where it stopped, and the hub

2026-12-15. Log `bench/logs/headless_261215-181419.log` (runner timeout, 30 s). Program `tests/test-bv-12-adc-internal.spin2` at HEAD f47e9e69, the version run (a scratch `pnut-ts -d` compile succeeds; the build file was not compared byte for byte for this program, only BV-08's was). No hardware; read from the log, the source and the Silicon Doc.

Script: `/tmp/claude-1000/s/525132025012/scratchpad/r2g/decode_dump.py` (`python3 -I decode_dump.py <log> 2`; here it only shows the two dumps are all zero).

## 1. Log integrity

- 133 lines; program output L21 (title) to L129 (arm SP header, 18:14:22.162). L130 `Timeout expired` 18:14:49.753, 30.002 s after the start. No `--- end of report`, no program `=== END ===` (the only one is the runner header, L4). The program stopped printing at 2.4 s and the log is silent for the last 27.6 s.
- No `[CUT]`. One ENGINE HANG line (L108). The log is whole up to its stop.
- **Many printed values after L107 are zeros from cleared tables, not readings** (as the first read of the previous run found): L109-L128 (arm S, S3 and S2: `first reports $0000_0000`, `samples equal: yes`, `start 3 ... yes yes yes`, the `stamps ... yes` lines) are `0 == 0`.
- The pre-engine DIAG is healthy: clkfreq `$0BEB_C200`, clkmode `$0100_09FB` (L24), the fixed 100 ms CT wait (20,000,000 CT clocks) shows 89 ms against L26's host stamp (.854 to .943) and 104 ms against L25's (.839): the host's stamps of the dump lines are batched, so only the order of magnitude is read from them; `waitms(1)` is 200,144 CT clocks (L28), the authority.

## 2. Where it stopped

**The last line printed** is L129, arm SP's header (`--- arm SP: g1 adc_per_pin_spread. ...`, 18:14:22.162). Nothing follows for 27.6 s. Arm SP's first row would start an engine and, if it failed, print `(an engine cog did not report ...)` and an ENGINE HANG line within 100 ms (cog 0's wait is CT-bounded, 20,000,000 clocks, L737-L751). Neither appeared, so **cog 0 itself stopped producing output at the start of arm SP**. The cause of that silence is not established by the log.

**The last recorded engine fault** is arm S's first engine, L107/L108: `ENGINE HANG: row 0 run 1, engine cog 1, engine number 647 ... the engine's last stage 2 = 2 - block read; in its set-up, timed section or tail ...; clkfreq now 0`. So engine 647 (arm S3_ARM, row 0, run 1) wrote stage 2 and never wrote stage 4 or done within 100 ms; cog 0 stopped it. 646 engines had reported before it (arms Y, CAP-T, F, L and D), and arm L did not run. Arms S3 and S2 then print only zeros and `NO VERDICT` (L109-L128), and arm SP's header is the last line.

**Why engine 647 hung: a source lead, not proven.** Arm S's EV path builds one `getct + TMO_CLKS` target per start (L2524-L2525, `ev_dl`) and reuses it in a `setq ev_dl / waitse1 wc` for each of the nine reports (L2527-L2528). Every other wait of the program builds a fresh target first (arm Y L2492-L2494; arm SP `sp_wait` L3001-L3003). In this run IN never rises in any ADC row (arm Y: 7 timeouts of 7 in all 11 rows, L56-L65), so arm S's first wait times out at +40,000 clocks and the second reuses a target that is already past. SD:2084 documents "a future CT target" and says nothing about a past one. If a past target waits for the CT to come round (about 2^32 clocks, 21 s), the engine sits in its set-up/timed section at stage 2 for far longer than 100 ms: that is the observation. Arm Y's seven fresh-target waits all ended at the timeout (period 40,021 = 40,000 + 21), which shows fresh targets work. The reuse case was never run before this. Arm C has the same pattern (L2559-L2562). On a chip where IN rises, none of this is reached.

## 3. The hub in BV-12

- **Intact after the first engine** (L52-L54): clkfreq `$0BEB_C200`, clkmode `$0100_09FB`, hub `$00..$3C` all zero. That engine is arm Y's control row on the **EV engine, which has no WRFAST**. So this intact dump says nothing about the flush: no capture had run.
- **clkfreq is 0 at the hang line (L108).** Between L54 and L108 the engines that ran were EV (arm Y), TM (CAP-T, F, L) and CP (arm D). Only CP uses WRFAST and the streamer. CP runs after arm F and L and before arm S, and it is the only engine that writes more than its own block. **That the zero came from CP is likely, not proven**: no dump or clkfreq print lies between arm D's rows and the hang line.
- **CP had the flush** (`xstop`, `rdfast #0, cp_addr`, L2899-L2900) and every CP row reported (arm D printed all its rows; no hang until arm S). So **BV-12's flush did not prevent the damage**, if CP did it. That is the opposite of "the hub is intact, so the flush cures it".
- **Arm D's rows say the capture did not land in its block either.** Every row prints knees `-1` (L91-L95) and `XFI 0` for P4 and P5, including the CAP-S rows C1 and C2 where both pins are plain-driven high (DRVH at frame 0 and 13), which must give one rise per lane. The block's capture longs are pre-filled with `$3C` (L804), a byte pattern that has no single rise; knees from a capture the FIFO never wrote read -1. `XFI 0` (`pollxfi` found the streamer not finished at T0 + 600 for a 512-clock capture, L2895-L2897) is a second sign that the capture did not complete. Not separable from the log: (a) the capture never wrote into `blk`; (b) it wrote elsewhere; (c) it wrote and the knee test rejects it. The CAP-S control line says `FAILED` (L96).
- If (b) with pointer 0 holds as in BV-11, CP's last row (arm D's W row, ADC pins low, IN zero) would write zeros over hub `$00..` and clear clkfreq: this fits `clkfreq now 0`. It is a fit, not a test.

**BV-08 and BV-11 have no flush; BV-12's CP has one. All three end with the hub low area or the capture wrong.** The flush is not the discriminator.

## 4. Did any row produce valid data?

No. Before the hub problem, with the hub intact (L52-L54 show it for the first engine only):

| Arm | Printed | Reading |
|---|---|---|
| Y | all 11 rows periods 40,021 and 7 timeouts of 7; `CONTROL Y ... FAILED` L67, `- LEG Y` L68, `+ LEG Y ... FAILED` L69 | IN of P4 never rose in 40,000 clocks in any row. Control failed. VOID. |
| CAP-T | `pad P10 at f 2,4..19: 00000000000000000`; stamps `no (first row off: 2)` | a plain pin driven high reads low at every frame; control FAILED (L75). VOID. |
| F | 73 zeros; + leg row 0 (needs 1) FAILED; control FAILED | IN never read high. - leg held but cannot fail on a pin whose IN never rises. VOID. |
| L | not run (F failed) | |
| D | knees -1, XFI 0, control CAP-S FAILED | VOID. The "IN in reset 0 0 0" and "W (-1, -1, 0)" lines are from this table and not readings. |
| S, SP, C | not run, or zeros | VOID. |

Gates that held: the stamps line for arm Y (`paths 1: yes`, L66), the `words` check (L48: the composed words equal the hand-decoded ones). Nothing else.

**This is not the hub problem.** Arms Y, CAP-T and F failed with the hub intact, on P4 and P10 (pins P4-P11 are used by BV-07 to BV-11 and BV-09 respectively and read correctly there), so the earlier reading that P32-P39 were an unpowered group does not explain it: the same failures appear on P4 and P10. A plain DRVH followed by TESTP reading low at every frame 2..19, and an ADC pin whose IN never rises, are two separate observations of the TM and EV engines, unexplained here. They need their own diagnosis. BV-12 cannot give readings until they are understood, whatever is done about the hub.

## 5. Cause, at its strength

| Statement | Strength |
|---|---|
| The program stopped at the start of arm SP; the last recorded engine fault is engine 647 at stage 2. | Proven (L107-L108, L129). |
| clkfreq was 0 by arm S and intact after the first (EV) engine. | Proven (L52, L108). |
| A WRFAST/CP engine wrote hub low, even with the flush. | Likely, not proven (no dump in between). |
| The flush cures it. | **Not supported**; the intact dump is of an engine without WRFAST. |
| Engine 647 hung on a reused, already-past SETQ timeout target. | Lead (source reading; one untested semantic). |
| Cog 0's silence in arm SP. | Not established. |
| Arms Y, CAP-T and F fail on P4 and P10 independent of the hub. | Proven as observation; cause unknown. |

## 6. Silicon behaviour or program defect?

- Hub overwrite: see BV-08-rerun2.md and BV-11-rerun2.md; undecided, no finding.
- Engine 647: if a past SETQ timeout target waits for a CT wrap, that is a silicon behaviour the program tripped (SD:2084 says "future"); to claim it a bench row must wait on a target already past and time it. **Not yet a finding.** It is also a program defect in the plain sense (the other waits build a fresh target).
- ADC IN never rising on P4 (raw, SINC3, SINC2 sampling, X = 32 or 8192): either the programs' route to IN (SETSE1 on the rise, TESTP) is wrong or the chip's IN does not behave as SD:4264/4389 are read to say. Undecided; the arm's own controls prevent a reading.

## 7. Proposed fix (a proposal; the program is not edited)

1. **Arms S and C: build a fresh target before every `waitse1`** (`getct ev_dl`, `add ev_dl, ev_tmo`, `setq ev_dl` inside `.rp` at L2527 and `.cr` at L2561), as arm Y and arm SP do. The timeout then bounds each report, not the start's nine; a start on a dead pin costs 9 x 40,000 clocks = 1.8 ms instead of one wait. Safe: it is the pattern already shown to end at the timeout; it cannot change a result on a chip where IN rises (the SE1 flag is level-held, a fresh target only moves the timeout). It clears the only source-level cause of engine 647 but does not touch the silence in arm SP.
2. **CP: the experiment of BV-08-rerun2.md (register-pointer block read, stage writes after the capture)**, plus widening the DIAG dump to `$00..$7C` and printing `@blk[BK_R0 + R_CAP]` and its first eight longs after the first CP engine. Add a DIAG (clkfreq, clkmode, `$00..$7C`) between arm D and arm S so the point of the damage is observed.
3. **Diagnose arms Y, CAP-T and F before any re-run** (they gate the verdicts and fail with the hub intact): a short probe that runs `drvh` and `testp` of a plain pin, and a raw ADC pin with a TESTP loop of 40,000 clocks, with the stage dumps, in an engine of BV-13's shape (BV-13 reads DRVH high from f = 9). This is discovery, not a fix.
4. **Make arm SP's silence observable:** a one-line print per row (row, run, engine number) before each `start_wait`, so the stopping row is named.

Safe without another round of discovery: items 1 and 4, and the DIAG part of item 2. Items 2 (engine change) and 3 are experiments. The program as a whole is **not** safe to re-run for readings until item 3 is answered.

## NOT CHECKED

- Where between L54 and L108 clkfreq became 0 (no dump between).
- Whether engine 647's wait on a past target wraps (never timed).
- Why cog 0 printed nothing after L129.
- Whether the capture of CP rows reached `blk`, hub low, or nowhere.
- Whether the build's `.bin` equals a scratch compile for this program.
- Why P10's plain DRVH read low at f 2..19 and P4's ADC IN never rose.
