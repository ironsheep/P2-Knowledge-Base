# BV-12 adc-internal, re-run 3 (diagnostic run): every engine read its parameters one long early

2026-12-15. Log `bench/logs/headless_261215-214055.log` (30 s runner timeout). Program `tests/test-bv-12-adc-internal.spin2` at HEAD 61058d90. Cross-read: `headless_261215-213855.log` (BV-11) and `headless_261215-213844.log` (BV-08, clean). No hardware; read from the logs, the source and the Silicon Doc. The mechanism and its proof are in `BV-11-rerun3.md` section 1; this file applies it to BV-12.

Script: `/tmp/claude-1000/s/525132025012/scratchpad/r3/decode_r3.py` (`python3 -I decode_r3.py <bv11-log> <bv12-log>`).

## 1. The defect, and what each engine received

All five engines read their block with `setq #PAR_N - 1 / rdlong x_path, ptra[BK_PATH]` (sites in section 5). Under a SETQ block read the PTRA index is overridden with zero (SD:3283), so the read starts at `blk[0]` (BK_DONE), not `blk[BK_PATH]`. BV-12's block (CON L418): BK_DONE 0, PATH 1, J 2, K 3, K2 4, A 5, WR 6, WX 7, WY 8, OPT 9, PIN 10, ADDR 11; PAR_N 11. Every register is one long early:

| register | intended | received |
|---|---|---|
| `x_path` | blk[PATH] | blk[DONE] = **0** always (PT_EV / PT_F0 / PT_XA / the first path of every engine) |
| `x_j` | J | PATH |
| `x_k` | K | J |
| `x_k2` | K2 | K |
| `x_a` | A | K2 |
| `x_wr` | WR | A |
| `x_wx` | WX | WR |
| `x_wy` | WY | WX |
| `x_opt` | OPT | WY |
| `x_pin` | PIN | **OPT** (0, or 1 in arm Y's + leg) |
| `x_addr` | ADDR | **PIN** |

So every row ran its engine's FIRST path, with its WRPIN/WXPIN words shifted, on pin **P0** (P1 when OPT = 1), and the capture engine wrote its capture to hub address = the pin number. The script replays this for arm D's row (PIN 4): `cp_addr` = 4.

## 2. Where did the hub get zeroed?

**By the first capture engine (arm D, row 0, run 1), which streamed 128 bytes from hub `$04`.** No separate zeroing exists.

| Log line | Reads | Means |
|---|---|---|
| L55-L59 | after the first (probe) engine: clkfreq `$0BEB_C200`, hub `$40..` intact | before any capture. The engines up to arm D (EV, TM, PR) write no capture. |
| L105 | `cp_addr` as the engine saw it **`$0000_0004`**; sent `$0000_88A8` | arm D's pin is 4 (`PIN_D0`); the shifted read gave `cp_addr` = blk[BK_PIN] |
| L106 | 0 of 128 capture bytes differ from FILL | nothing landed in `blk[BK_R0 + R_CAP]` |
| L107-L111 | clkfreq 0, clkmode 0; hub `$00` = `$0000_0000`, `$04..$18` = `$FFFF_FFFF`, `$1C` = `$0000_03FF`, `$20..$7C` = 0 | decoded (script): the long at `$00` is untouched (its original value 0); from `$04`, lane 0 and lane 1 are both 1 for 101 samples and both 0 for the rest. 128 bytes from `$04` cover `$04..$83`, so clkmode `$40` and clkfreq `$44` are inside. |
| L112 | `waitms(1)` 320 clocks | `clkfreq / 1000` = 0 plus overhead: the zeroed clkfreq. |

The two lanes fall together at sample 101: in the path the engine ran (PT_XA, the first CP path), `dirh #DSPAN` at frame 24 (T0+64+24+latency) drives P4 and P5 low (OUT 0), and the pads read 0 from then on. Zero bytes are what the capture of two low pins is.

## 3. Why did CAP-T fail with the probe passing?

**Neither tested P4 or P10; both tested P0, and CAP-T ran the wrong path.**

- **The probe (`eng_pr`).** `pr_pin` is the 10th register and received blk[BK_OPT] = 0 (`rr(i, 0, 0, 0, 0, 0, 0)`, L841). All four probe "pins" (P4, P10, P6, P12) drove and read **P0**, the pin with the bare wire. Of course it passed (a plain DRVH reads high, DRVL low); it says nothing about P4, P10, P6, P12. The cells starred in the first line (`undriven TESTP 1* ina 1*`, L61) mean the row's runs differ (`ln_cell` marks a row, `good(rIdx)`, L1316): P0's wire read high in the first engine of the arm and 0 after the engine had driven it low. The probe also made the engine touch P0 on every run (see section 7).
- **CAP-T (`eng_tm`).** `tm_path` received 0 = PT_F0, never PT_C0/PT_C1; `tm_pin` received OPT = 0 = P0. The F0 path configures P0 with `wrpin tm_wr` (= A = 0), raises DIR (`dirh`, OUT low: P0 driven low) and TESTPs P0 at f = 2. A driven-low pad reads 0 at every f: the printed row (L88) `00000000000000000`. It is the pad of P0 driven low, not P10 "driven high". `tm_j` received PATH (5 or 6), moving the CT1 target by 5 or 6 clocks: consistent with the stamp line (L89: "paths 2 ... no (first row off: 2)"), not derived.
- **Arm F** (L93): the same engine path F0 on P0 with a zero WRPIN: IN of "P4" = 0 at every f (L93), the + leg's f 2000 reads 0 (L94).
- **Arm Y** (L71-L85): `ev_pin` = OPT: P0 (P1 in the + leg, OPT_WY = 1), `ev_wr` = A = 0, so no ADC word was ever written; every wait timed out (periods 40,021 = 40,000 + 21, 7 timeouts). Rows with OPT_WY (the + leg, every Y row, the SINC2 sub-reading) ran on **P1**; the control and - leg rows (opt 0) on **P0**. The + leg line's "IN in reset (run 1) 1" (L72) against 0 in the others is a floating-pad read of P1 or P0 in run 1: it is not separated by the pin (the Y rows also ran on P1 and read 0).

All of arms Y, CAP-T, F, L, D are void as readings. The re-run 2 conclusion "arms Y, CAP-T and F fail with the hub intact, on P4 and P10, cause unknown" is **explained and withdrawn as an unknown**; the earlier "P32-P39 an unpowered group" reading was also drawn from engines with this read form and is not established (if that version had the same block read, it is void too; not checked).

## 4. Do all engines use the defective form?

Yes: EV, TM, PR, CP and SP. The FLUSH line is a separate matter.

**The FLUSH line (L23; source L602): "the capture engine (arm D, CAP-S) executes RDFAST #0 after XSTOP ... ; BV-08 and BV-11 do not."** The statement is still literally true at HEAD (no `rdfast` in either program; `grep rdfast` finds none), but it is stale as a diagnostic: it was written when the flush was a candidate cure. BV-08's clean re-run 3 has no flush (BV-08 L47-L54, L214-L221), the flush was present in BV-12's CP engine in re-runs 2 and 3 and the hub was still overwritten, and the cause is now the read form. Drop the line (and the header's FLUSH item) in the normal version; keep `xstop`/`rdfast` in CP, harmless (BV-09's form).

## 5. Every defective site

| Engine | Site (HEAD) |
|---|---|
| EV (arms Y, S, C) | L2624-2625 |
| TM (CAP-T, F, L) | L2808-2809 |
| PR (probe) | L2957-2958 |
| CP (arm D) | L3020-3021 (after the new `xstop` / `setxfrq` / polls preamble) |
| SP (arm SP) | L3175-3176 |

Not defective: `wrlong #n, ptra` stage and done writes (plain PTRA), `mov x_p, ptra / add x_p, #BK_R0*4 / setq / wrlong` result writes (register pointer), `wrlong cp_addr, cp_p` (register pointer). BV-08 and BV-11: see `BV-11-rerun3.md` section 5.

## 6. The stop point

The last line is L112, `DIAG CT clocks across waitms(1): 320` (host 21:40:57.396), printed inside `start_wait` for arm D's first capture engine (after `diag_cap` and `diag("after the first capture engine")`). The timeout follows at 21:41:25.684, 28.3 s later. After L112, arm D runs 8 rows x 3 runs (about 24 more engines) with no print until `d_line`, so the log cannot name a finer point: **somewhere in arm D's remaining engines or its report, in cog 0 itself** (a hung engine would print `ENGINE HANG` within 100 ms, CT-bounded; nothing did). The cause is **not established** (section 8). Re-run 2 survived the same overwrite far longer (arm D, S printed) and stopped at arm SP's header.

## 7. Proposed fix (a proposal; the program is not edited)

**Minimal, one change per engine:** read through a register pointer, as BV-08 and BV-09 do. Each engine already has a `*_p` register that is written before use later, so no new register is needed:

```
eng_ev          mov     ev_p, ptra
                add     ev_p, #BK_PATH * 4
                setq    #PAR_N - 1
                rdlong  ev_path, ev_p           ' BK_PATH .. BK_ADDR
```
and the same with `tm_p` (L2808), `pr_p` (L2957), `cp_p` (L3020, after the preamble) and `sp_p` (L3175). Each `*_p` is reloaded by `mov x_p, ptra` before the results block (L2765, 2917, 2988, 3125, 3219), so nothing else changes.

Ship in the same pass: delete the FLUSH line (L602) and header item 7 ("the capture engine's ONE change", L353-L355 and the blocks naming BV-08 / BV-11 as single-variable experiments); re-word `stage_name` only if the stage text mentions the form (it does not); correct the BV-12 round notes (rig-review/BV-12.md rounds 5-7: "the probe passes: arms run" no longer reads as evidence).

**What must be re-judged after the fix, not assumed:** the probe's verdicts (now real, P4/P10/P6/P12); whether arms Y, CAP-T, F still fail (that was the P0/P1 rows); arm S's engine 647 hang (a stage-2 hang that ran with scrambled parameters, PT_EV path on P0, after the hub was already damaged: the "reused past SETQ target" lead of BV-12-rerun2.md section 2 is neither confirmed nor excluded; the fresh-target edit of round 5 stays correct either way).

**DIAG prints, keep:** the probe (12 short engine runs, now real) and its gating; `diag_cap` and the "after the first capture engine" `diag` (the pointer line is the one-line proof the read is right); `diag("after arm D, before arm S")` and `diag("end of run")` (hub intact, clkfreq unchanged). Keep the arm SP progress lines for this one run (15 lines; drop after a clean complete run). **Drop:** the "first engine started" line (racy by its own text), the 100 ms fixed-wait line, the FLUSH line. Optional guard: after the first capture engine, `clkfreq <> _clkfreq` prints RIG FAIL and goes to `finish()`.

## 8. Remains unexplained

- **Cog 0's silence after L112** (section 6) and, in re-run 2, after arm SP's header: unobserved. Re-run 2 shows the overwrite alone does not stop cog 0 at once.
- **Engine 647's stage-2 hang** (re-run 2): ran on a scrambled path and a zeroed time base; its cause is not separated from the read defect and the hub damage.
- **Whether P0 and P1 (the bare wire) were driven** (below).

## Hardware-safety note (for the arbiter)

The defect drove **P0 and P1** in re-runs 2 and 3 of BV-12: `pr_pin`, `tm_pin` and `ev_pin` took OPT = 0 or 1, so `DRVL`, `DRVH`, `DIRH` and a WRPIN went to P0 (control rows, CAP-T, F, the probe, arm S's first row) or P1 (arm Y rows with OPT_WY). The programs said "the bare wire on P0-P2 is not touched"; for the earlier versions that was false. **P2 was not driven in re-run 3**, and in re-run 2 only arm SP could have driven it (its span `0 | 11<<6` = P0..P11, all to one level, low, in one DIRH): whether an SP engine started in re-run 2 is not shown (that version had no progress line). **No engine drove P0 and P2 to opposite levels at any time.** The full table (run, program, engine/arm, pins, P2) is in `rig-review/BV-12.md` round 8. BV-08 (P4..P7) and BV-11 (P4, P5) use constant pins and never touched P0-P3.

**Status (same day):** the fixes proposed above are applied (rig-review round 8, pending independent review): all five engines read through a register pointer; header item 7, the FLUSH line and the racy DIAG lines are gone; a `clkfreq <> _clkfreq` guard ends the report; pins are P4-P15 only.

## NOT CHECKED

- That the fixed engines run (they compile: `pnut-ts -d`, 37,415 bytes; not run).
- That P0/P1 were actually driven (inferred from the register map; the log's rows are consistent with it, no pin was read back).
- The pre-round-3 versions of BV-12 (P32+, INB): whether they had the same block read.
- Why cog 0 stopped at L112 and whether arm D's later rows finish.
