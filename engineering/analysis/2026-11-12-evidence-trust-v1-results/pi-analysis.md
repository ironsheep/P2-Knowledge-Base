# P-I analysis: backward `##Label` on the 47 S-branch instructions, cog and hub

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pi-sbranch-aug.spin2` (the "source", cited `src:N`).
Log: `.../campaigns/2026-11-evidence-trust/tests/logs/debug_261112-134407.log` (cited `log:N`), run 2026-11-12, 945 lines.
Design: `engineering/analysis/2026-11-10-evidence-trust-v1-rig-design/pi-design.md`; run-sheet note: `run-sheet-notes.md` P-I section. VO row: VO-J-057. Prior entry: EF-107.
Build check: a fresh `pnut-ts -d` (v1.55.10, build 11/5/2026) of the source gives 84,425 bytes, SHA-256 `89d9ae18b7ec89333e175f79767311f9c37e05686cd1d5aa31673c84a0ac06c4`, identical to the committed `tests/test-evidence-trust-pi-sbranch-aug.bin`. The `-l` listing is in the scratchpad (`.../scratchpad/recompile/test-evidence-trust-pi-sbranch-aug.lst`).

## 1. Summary table

Reading per question = the far form (`instr ...,##label`, 303 longs back, field `$3FED1`) under the taken setup, 3 repeats agreeing.

| Question (instruction set) | Cog execution | Hub execution |
|---|---|---|
| DJNZ (control, EF-107) | PC PLUS FIELD, landing `$4_00C0` — control reproduced (log:31-33) | LANDS ON LABEL — control reproduced (log:483-485) |
| 42 instructions: DJZ DJF DJNF IJZ IJNZ TJZ TJNZ TJF TJNF TJS TJNS TJV CALLPA CALLPB JINT JNINT JCT1-3 JNCT1-3 JSE1-4 JNSE1-4 JFBW JNFBW JXFI JNXFI JXRO JNXRO JXRL JNXRL JATN JNATN JQMT JNQMT | PC PLUS FIELD, landing `$4_00C0`, all 42 — **accepted** | LANDS ON LABEL, all 42 — **accepted** |
| JPAT, JNPAT | RIG FAIL (near control) — NO READING | RIG FAIL — NO READING |
| JXMT, JNXMT | RIG FAIL (near control) — NO READING | RIG FAIL — NO READING |

The "4 NO READING per mode" are exactly JPAT, JNPAT, JXMT, JNXMT (MAP index 31, 32, 35, 36 = `9`; log:934, 937). Reason, same in both modes: the SET setup of the PAT event and of the XMT event did not raise its event flag, so the taken-side control of JPAT/JXMT and the not-taken-side control of JNPAT/JNXMT failed (section 3). Neither mode has a NONE/CLEAN/HOLDS headline over 46; the claims are over 42 per mode.

Raw triage reconciled: 96 `VERDICT` lines = 43 `PC PLUS FIELD` (cog: 42 cases + the DJNZ reading) + 43 `LANDS ON LABEL` (hub, same) + 8 `RIG FAIL` + 2 DJNZ `CONTROL` lines. The "9 RIG FAIL" grep count is the 8 verdict lines plus the legend line (log:21, "9 RIG FAIL"); the "2 NO READING" are the two SUMMARY lines (log:936, 939, "the others NO READING"), not cases.

## 2. Per-question hand-trace

### 2.1 Words, derived by me from the printed words (all 94 cases)

- Every `words:` line carries AUGS `$FF00_01FF` and near fall-through `$FD80_0049` (= `JMP #\c_nt`, equals `w_ntw`, src:1012). Every `field` line reads `$0003_FED1 $0003_FED1 $0000_01F7 $0000_01F7` (measured field = expected; near S = expected -9). 94 of 94 (checked: `grep -c "FD80_0049"`-class counts; the log's per-case lines, e.g. log:26-27, 35-36, 311-312).
- Field arithmetic: cog `wef = ($C0 - ($1ED+2)) & $3FFFF = -303 = $3FED1` ✓. Hub `wef = ((hb+136 - (pf+8)) sar 2)`, with `pf = hb+1340`: `(136-1348)/4 = -303` ✓.
- Opcode check by hand for the three families: DJZ `$FB64_CED1` bits 27..19 = `1011 0110 0` = `$16C` ✓; DJNZ `$FB6C` = `$16D` ✓; CALLPA `$FB44_CED1` = `$168` ✓, CALLPB `$FB54` = `$16A` ✓ (so no EF-106 style mis-encoding, as in the design note); events `$FBCC_xxD1`: bits 27..19 = `1011 1100 1` = `$179` ✓ with D field = event number (JPAT `$FBCC_10D1`: D = 8 ✓ event 8 = PAT; JNPAT `$FBCC_30D1`: D = `$18` ✓). I = bit 18 = 1 in all.
- Hub far words equal the cog template's: the third value of every `hub:` line is `$0000_0001` (47 of 47, log lines `hub: label, far pair, ...`).
- Landing prediction (cog): `gPred = ($1EF + $3FED1) & $FFFFF = $4_00C0` ✓ printed on every cog `cog:` line (e.g. log:28).

### 2.2 Cog execution (rule: P lands `$C0`; N falls through; T read)

Cog landing arithmetic used for every verdict: sled reporter kind 1 with ret `$C1` → landing `$C0` = CLAB → LABEL; kind 3 (hub sled) with ret `$4_00C4` → landing ret-4 = `$4_00C0` = gPred → PC PLUS FIELD; kind 4 (ret 0) → NOT TAKEN.

For every one of the 42 instructions the lines of one case run: P lines, N lines, T lines, then VERDICT, in that order immediately above the verdict. P = class 1, kind 1, ret `$0000_00C1` (all reps). N = class 4, kind 4, ret 0 (all reps; none for CALLPA/CALLPB). T = class 2, value `$0004_00C0`, kind 3, ret `$0004_00C4` (all reps). "agree 0" lines (event cases) differ only in the printed GETBRK snapshots, which the rig never uses (src:596 compares class/value/kind/x only); I re-compared class, value, kind, ret and x across the 3 repeats by eye: identical.

| # | Instr | Cog P / N / T lines | D after (x) on T | Hub P / N / T lines | Hub T ret → label |
|---|---|---|---|---|---|
| 1 | DJNZ (ctl) | 29 / 30 / 31 | 1 (D 2→1) | 481 / 482 / 483 | `$2B20` → `$2B1C` |
| 0 | DJZ | 38 / 39 / 40 | 0 (1→0) | 490 / 491 / 492 | `$25D8` → `$25D4` |
| 2 | DJF | 46 / 47 / 48 | `$FFFF_FFFF` (0→-1) | 498 / 499 / 500 | `$3068` → `$3064` |
| 3 | DJNF | 54 / 55 / 56 | 0 (1→0) | 506 / 507 / 508 | `$35B0` → `$35AC` |
| 4 | IJZ | 62 / 63 / 64 | 0 (`$FFFF_FFFF`+1) | 514 / 515 / 516 | `$3AF8` → `$3AF4` |
| 5 | IJNZ | 70 / 71 / 72 | 1 (0+1) | 522 / 523 / 524 | `$4040` → `$403C` |
| 6 | TJZ | 78 / 79 / 80 | 0 | 530 / 531 / 532 | `$4588` → `$4584` |
| 7 | TJNZ | 86 / 87 / 88 | 1 | 538 / 539 / 540 | `$4AD0` → `$4ACC` |
| 8 | TJF | 94 / 95 / 96 | `$FFFF_FFFF` | 546 / 547 / 548 | `$5018` → `$5014` |
| 9 | TJNF | 102 / 103 / 104 | 0 | 554 / 555 / 556 | `$5560` → `$555C` |
| 10 | TJS | 110 / 111 / 112 | `$8000_0000` | 562 / 563 / 564 | `$5AA8` → `$5AA4` |
| 11 | TJNS | 118 / 119 / 120 | 0 | 570 / 571 / 572 | `$5FF0` → `$5FEC` |
| 12 | TJV | 126 / 127 / 128 | `$8000_0000` (C=0; N used C=1) | 578 / 579 / 580 | `$6538` → `$6534` |
| 13 | CALLPA | 134 / none / 136 | PA = `$5A` | 586 / none / 588 | `$6A80` → `$6A7C` |
| 14 | CALLPB | 142 / none / 144 | PB = `$5A` | 594 / none / 596 | `$6FC8` → `$6FC4` |
| 15 | JINT | 150 / 151 / 152 | snap `$0E`→`$0F` | 602 / 603 / 604 | `$7510` → `$750C` |
| 16 | JNINT | 158 / 159 / 160 | snap `$0E`→`$0E` | 610 / 611 / 612 | `$7A58` → `$7A54` |
| 17 | JCT1 | 166 / 167-169 / 170-172 | 0 | 618-620 / 621-623 / 624-626 | `$7FA0` → `$7F9C` |
| 18 | JNCT1 | 178-180 / 181-183 / 184-186 | 0 | 632-634 / 635-637 / 638-640 | `$84E8` → `$84E4` |
| 19 | JCT2 | 192 / 193-195 / 196-198 | 0 | 646-648 / 649-651 / 652-654 | `$8A30` → `$8A2C` |
| 20 | JNCT2 | 204-206 / 207-209 / 210-212 | 0 | 660-662 / 663-665 / 666-668 | `$8F78` → `$8F74` |
| 21 | JCT3 | 218 / 219-221 / 222-224 | 0 | 674-676 / 677-679 / 680-682 | `$94C0` → `$94BC` |
| 22 | JNCT3 | 230-232 / 233-235 / 236-238 | 0 | 688-690 / 691-693 / 694-696 | `$9A08` → `$9A04` |
| 23 | JSE1 | 244 / 245 / 246 | 0 | 702-704 / 705 / 706 | `$9F50` → `$9F4C` |
| 24 | JNSE1 | 252 / 253 / 254 | 0 | 712 / 713 / 714 | `$A498` → `$A494` |
| 25 | JSE2 | 260-262 / 263 / 264 | 0 | 720-722 / 723 / 724 | `$A9E0` → `$A9DC` |
| 26 | JNSE2 | 270 / 271 / 272 | 0 | 730 / 731 / 732 | `$AF28` → `$AF24` |
| 27 | JSE3 | 278-280 / 281 / 282 | 0 | 738-740 / 741 / 742 | `$B470` → `$B46C` |
| 28 | JNSE3 | 288 / 289 / 290 | 0 | 748 / 749 / 750 | `$B9B8` → `$B9B4` |
| 29 | JSE4 | 296-298 / 299 / 300 | 0 | 756-758 / 759 / 760 | `$BF00` → `$BEFC` |
| 30 | JNSE4 | 306 / 307 / 308 | 0 | 766 / 767 / 768 | `$C448` → `$C444` |
| 31 | **JPAT** | 314 (class 4) / 315 / 316 — RIG FAIL | — | 774 (class 4) / 775 / 776 — RIG FAIL | — |
| 32 | **JNPAT** | 322 / 323 (class 1) / 324 — RIG FAIL | — | 782 / 783 (class 1) / 784 — RIG FAIL | — |
| 33 | JFBW | 330 / 331 / 332 | 0 | 790 / 791 / 792 | `$D420` → `$D41C` |
| 34 | JNFBW | 338 / 339 / 340 | 0 | 798 / 799 / 800 | `$D968` → `$D964` |
| 35 | **JXMT** | 346-348 (class 4) / 349-351 / 352-354 — RIG FAIL | — | 806 (class 4) / 807-809 / 810-812 — RIG FAIL | — |
| 36 | **JNXMT** | 360-362 / 363-365 (class 1) / 366-368 — RIG FAIL | — | 818-820 / 821-823 (class 1) / 824-826 — RIG FAIL | — |
| 37 | JXFI | 374-376 / 377-379 / 380-382 | 0 | 832-834 / 835-837 / 838-840 | `$E940` → `$E93C` |
| 38 | JNXFI | 388-390 / 391-393 / 394-396 | 0 | 846-848 / 849-851 / 852-854 | `$EE88` → `$EE84` |
| 39 | JXRO | 402-404 / 405-407 / 408-410 | 0 | 860-862 / 863-865 / 866-868 | `$F3D0` → `$F3CC` |
| 40 | JNXRO | 416-418 / 419-421 / 422-424 | 0 | 874-876 / 877-879 / 880-882 | `$F918` → `$F914` |
| 41 | JXRL | 430-432 / 433 / 434 | 0 | 888-890 / 891 / 892 | `$FE60` → `$FE5C` |
| 42 | JNXRL | 440 / 441 / 442 | 0 | 898 / 899 / 900 | `$1_03A8` → `$1_03A4` |
| 43 | JATN | 448 / 449 / 450 | 0 | 906 / 907 / 908 | `$1_08F0` → `$1_08EC` |
| 44 | JNATN | 456 / 457 / 458 | 0 | 914 / 915 / 916 | `$1_0E38` → `$1_0E34` |
| 45 | JQMT | 464 / 465 / 466 | 0 | 922 / 923 / 924 | `$1_1380` → `$1_137C` |
| 46 | JNQMT | 472 / 473 / 474 | 0 | 930 / 931 / 932 | `$1_18C8` → `$1_18C4` |

(# is the CP-056 index; the log runs DJNZ first, then the rest in index order.)

Cog verdict per row 0,2-14,15-30,33,34,37-46 and DJNZ: T class 2 / kind 3 / ret `$0004_00C4` / value `$0004_00C0` in every repeat → landing `$4_00C0` = gPred → PC PLUS FIELD. My derivation agrees with each printed verdict (log:32/41/49/57/65/73/81/89/97/105/113/121/129/137/145/153/161/173/... and the rest). The D-after values show the condition was evaluated as designed (DJZ 1→0 jumps; DJF 0→`$FFFF_FFFF` jumps; IJZ `$FFFF_FFFF`+1 = 0 jumps; TJV D=`$8000_0000` with C=0 jumps; CALLPA/PB leave `$5A` in PA/PB — the call-return word was pushed, the CALL ran).

Hub verdict per the same rows: kind 3, ret = hub label + 4 in every repeat, and the label printed on the `hub:` line equals ret − 4 for all 42 (the ret column above vs. the `hub: label` values: e.g. DJZ `$25D4`/`$25D8`, JNQMT `$1_18C4`/`$1_18C8`). Stride check: successive rets differ by `$548` = 1,352 = HB_SZ ✓ (`$25D8`, `$2B20`, `$3068`, ..., `$1_18C8`). Near-control rets (P column) are hb+36 for every row (T ret − 104 = near ret). The sled word is at every 2 bytes, so a landing exactly at the label is distinguished from ±2 bytes by the printed ret (a landing at label±2 would print ret ±2). → LANDS ON LABEL, matching each printed verdict. D-after values as for cog.

Control gating per row, derived by me: for each of the 42 the P control is class 1 at the near label (cog ret `$C1`, hub ret hb+36) in all repeats, the N control is class 4 (not for CALLPx), the handler/words checks produced no RIG FAIL, and DJNZ is the reproducing control in each mode, so the gate "DJNZ reproduces EF-107" was open (`dj[0]`, `dj[1]` = 1 on the SUMMARY lines, log:935, 938).

### 2.3 SUMMARY recount

Cog: 42 `PC PLUS FIELD` + 4 RIG-FAIL = 46 ✓ (log:935 `0 42 0 0 0 4`). Hub: 42 `LANDS ON LABEL` + 4 = 46 ✓ (log:938 `42 0 0 0 0 4`). MAP lines log:934, 937 match my per-row classes (positions 31, 32, 35, 36 are `9`; DJNZ at position 1 is 2 in cog, 1 in hub). The SUMMARY text "one reading in every case that read, the others NO READING; class 2 / class 1" (log:936, 939) is correct and does not claim anything about the 4 NO READING cells. No disagreement between my derivation and any printed verdict; no rig defect in the 42 + DJNZ.

No reading outside the pre-registered set occurred (no OFF BY k, no OTHER, no HUNG, no NOT TAKEN among far runs that were read). The only far runs that read NOT TAKEN are gated (JPAT cog/hub, JXMT cog/hub), see 3.

## 3. RIG FAIL diagnoses (JPAT, JNPAT, JXMT, JNXMT; cog and hub = 8 verdict lines)

Raw: in both modes and in all 3 repeats, the near form under the SET setup does not see its flag set. The rig's gates fired correctly (src:702-705); the far runs are not read.

| Case | log lines | What the rig assumed | Raw values |
|---|---|---|---|
| JPAT cog | 314-317 | `modcz _clr,_set wcz` (C=0, Z=1) + `setpat #0,#0` + `waitx #16` sets the PAT flag (src:1102-1105, SD:2159) | P near = class 4 kind 4 (fell through); snap0 `$0070`, snap `$0070` (bit 8 `$100` never set) |
| JNPAT cog | 322-325 | the same SET setup is the not-taken setup (flag set → JNPAT falls through) | P (clear setup, C=0 Z=0) near = class 1 label ✓; N (SET setup) near = class 1, ret `$C1` (branched: flag was clear); snap `$0070` |
| JPAT hub | 774-777 | same | P near class 4; JNPAT hub 782-785: P class 1, N class 1 ret `$CE70` (near label) |
| JXMT cog | 346-355 | `xinit c_xs,#0` (`$4000_0004`) + `waitx #64` leaves the XMT flag set (src:1126-1128, SD:2175 "Set whenever the streamer is ready for a new command") | P near class 4 in 3 of 3 reps; snap0 `$0070`/`$1870`, snap `$1870` (bits 11 and 12 = XFI and XRO set, bit 10 `$400` = XMT clear); N (XMT clear setup) near class 4 ✓ |
| JNXMT cog | 360-369 | the same SET setup is the not-taken setup | P (clear setup) class 1 ✓; N (SET setup) class 1 ret `$C1` in 3 of 3 reps (branched: XMT flag clear); snap `$1870`/`$0070` |
| JXMT, JNXMT hub | 806-813, 818-827 | same | identical classes: JXMT P 806 class 4, N 807-809 class 4; JNXMT P 818-820 class 1 (ret `$E390`), N 821-823 class 1 ret `$E390` (near label) |

Diagnosis, from the source and the raw values:

- **Not a rig-construction fault.** The words are right (section 2.1), the sleds report, P/N of the other 42 events behave, and the listing confirms the setup code assembles as written: `s_pats` at hub `$934` = `FD7C1E6F` (MODCZ, D `$00F` = C `_clr`, Z `_set`, WCZ), then `FBFC0000` (SETPAT #0,#0), then `FD64201F` (WAITX #16) (listing lines 733-735 in the scratchpad `.lst`).
- **PAT.** Under C=0/Z=1 with mask 0 and match 0 the documented condition `(INA & 0) == 0` is always true, yet bit 8 of GETBRK never appears (snap `$0070` before and after, log:314-316, 322-324) and the near JPAT falls through while the near JNPAT branches. Observed: the flag is not set by that SETPAT. The cause is **unexplained**. Candidates, none decidable from this log: (a) the PAT event is only raised on a change of the match state (the match is true from the SETPAT on, so no event); (b) a zero mask is treated as no pattern; (c) the flag needs a pin the cog sees. The documentary text (SD:2155-2162, and the SETPAT page: "set whenever the selected condition holds") says level, so this is either a documentation error or a rig-premise error; the run does not say which.
- **XMT.** The streamer ran (XFI and XRO set, snap bits 11 and 12) but the XMT flag (bit 10) was never set, in either mode, 3 of 3 reps, and bit 10 never appears in any snapshot of the log. Observed: after an immediate `XINIT $4000_0004` that has run to completion, the "streamer ready for a new command" flag is clear. **Unexplained.** Candidates: (a) XMT is a pulse when a buffered (XCONT) command moves into execution and is cleared at XINIT, so an XINIT with no queued command never raises it; (b) it is cleared when the streamer finishes. Premise (SD:2172-2176 versus SD:2116 "streamer-empty") is again the thing to question, not the instruction under test.
- **Run-sheet note.** The note expected JXMT/JNXMT to HUNG if XCONT stalled after a perpetual XINIT (SD:1407 vs SD:1311). They did not hang: the XMT-clear runs (JXMT N, JNXMT P) finished in 3 of 3 reps in both modes (class 4 and class 1, not class 6). So the stall did not occur in these runs; this is a by-product, not a gated verdict.
- **Gated vs independent.** The 8 RIG FAIL lines gate only their own far run. The other 42 verdicts per mode are independent of them: each has its own P and N controls and shares only the DJNZ gate. JFBW/JNFBW, flagged in the run-sheet note as possibly failing in hub, passed (hub P/N/T 790-800).
- **A note on the gated T lines.** JNPAT cog T = class 2 (log:324), JNPAT hub T = class 1 (log:784), JNXMT cog T = class 2 (log:366-368), JNXMT hub T = class 1 (log:824-826): the JNxxx far form under the *clear* setup behaves like the other 42. Under the pre-registered rules they are NO READING (their N control failed, so the rig did not show the condition to decide the branch). I do not use them. If planning wants these four cells, the clean way is to fix the SET setups (below), not to relax the gate.

Proposed minimal fixes (do NOT apply here; a diagnostic first, because the cause is open):

1. **First, a one-cog probe outside this program** that runs the two SET setups, then `POLLPAT WC` / `POLLXMT WC` and `GETBRK`, and prints C. Variants: PAT: (i) as run (`C=0 Z=1`, `setpat #0,#0`), (ii) `C=0 Z=0`, `setpat #0,#1` (`(INA&0) != 1`, always true), (iii) a nonzero mask on a driven free pin (P0–P7 only, per the bench free-pin rule) with the pin driven to the match value before and after `setpat`. XMT: (i) `xinit` alone, (ii) `xinit` then `xcont`, then `waitx #64` (flag set when the queued command starts?), (iii) `xzero`.
2. **If the probe shows the flag can be raised by a form the rig does not use**, change only the SET setup of that event:
   - PAT: replace `s_pats` at src:1102-1105 (`modcz _clr, _set wcz` / `setpat #0, #0` / `waitx #16` / `ret`) by the form the probe proved; the matching `sname` text at src:444 changes with it.
   - XMT: the XMT SET setup is the shared `s_xs` (src:1126-1128), mapped for events 10, 11, 12 in `tset` (src:490-491). Give XMT its own setup label (for example `s_xms`: `xinit c_xs, #0` / `xcont c_xs, #0` / `waitx #64` / `ret`) with one more `ST_` constant at src:232, one more entry in `snp` (src:456-458) and `sname` (src:446-448), and replace the third `ST_XS` in the `tset` SET list (src:490-491, position for e = 10) by it. XFI and XRO keep `s_xs`. Only if the probe supports it.
3. If the probe shows the flags cannot be raised in any form, then the two SET states are not reachable and the four cases stay NO READING by design; the finding is then about the documented flag semantics (section 5).

## 4. Draft EF records

Two records: the cog result and the hub result. Each is exactly as wide as the 42 instructions measured, one distance (303 longs), backward, one board. DJNZ is the control in each and the reading of 42 is "other than DJNZ".

### EF-NNN · A backward `<instr> ...,##label` (AUGS + the instruction, the compiler's 18-bit count, label 303 longs back) misses its label in cog execution on 42 S-branch instructions other than DJNZ, landing in hub at PC plus the field taken positive, as `DJNZ` does — `CONFIRMED`
*KB:* `language/pasm2/concepts/branch_addressing.yaml` (`other_s_branches`, `backward_djnz`); per-instruction anti-pattern entries on `language/pasm2/djz.yaml`, `djf.yaml`, `djnf.yaml`, `ijz.yaml`, `ijnz.yaml`, `tjz.yaml`, `tjnz.yaml`, `tjf.yaml`, `tjnf.yaml`, `tjs.yaml`, `tjns.yaml`, `tjv.yaml`, `callpa.yaml`, `callpb.yaml`, `jint.yaml`, `jnint.yaml`, `jct1.yaml`, `jnct1.yaml`, `jct2.yaml`, `jnct2.yaml`, `jct3.yaml`, `jnct3.yaml`, `jse1.yaml`, `jnse1.yaml`, `jse2.yaml`, `jnse2.yaml`, `jse3.yaml`, `jnse3.yaml`, `jse4.yaml`, `jnse4.yaml`, `jfbw.yaml`, `jnfbw.yaml`, `jxfi.yaml`, `jnxfi.yaml`, `jxro.yaml`, `jnxro.yaml`, `jxrl.yaml`, `jnxrl.yaml`, `jatn.yaml`, `jnatn.yaml`, `jqmt.yaml`, `jnqmt.yaml` (all under `deliverables/ai/P2/`, all present); `language/pasm2/djnz.yaml` (control only). VO-J-057 (cog half, 42 of 46 other S-branches; JPAT, JNPAT, JXMT, JNXMT remain open).
*Kind:* characterization (boundary-map across a family; positive control = EF-107)
*Relation to the documents:* silent. `silicon-doc-text.txt:5566` lists `CALLPA/CALLPB/DJZ..JNXRL/JNATN/JNQMT - rel_imm9/ind_reg20` and `:5571-5575` shows `##` only as `AND address,##$FFFFF` and `DJNZ register,##far_away`; the instruction CSV rows (`P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` 190-236) give "jump to S**"; none states what an augmented field means for these instructions in cog execution. The served YAML (`branch_addressing.yaml:100`) says "Not documented: a backward ##label on any S-branch other than DJNZ. The others share the encoding and have not been run."; this result fills that statement for these 42 and agrees with the prediction that they share DJNZ's behaviour.
*Applicability:* Rev C P2, 200 MHz (`_clkfreq 200_000_000` from the 20 MHz crystal), no pins used, `pnut-ts` v1.55.10 `-d`; `.bin` 84,425 bytes, SHA-256 `89d9ae18b7ec89333e175f79767311f9c37e05686cd1d5aa31673c84a0ac06c4` (equal to a fresh compile)
*Coverage:* backward `##label` of 303 longs (field `$0003_FED1`, 18-bit count) executed in cog RAM from `$1EF`, label at cog `$0C0`, on DJZ, DJF, DJNF, IJZ, IJNZ, TJZ, TJNZ, TJF, TJNF, TJS, TJNS, TJV, CALLPA, CALLPB, JINT, JNINT, JCT1, JNCT1, JCT2, JNCT2, JCT3, JNCT3, JSE1, JNSE1, JSE2, JNSE2, JSE3, JNSE3, JSE4, JNSE4, JFBW, JNFBW, JXFI, JNXFI, JXRO, JNXRO, JXRL, JNXRL, JATN, JNATN, JQMT, JNQMT, each under the setup that makes its condition true. **not tested:** JPAT, JNPAT, JXMT, JNXMT (NO READING: their SET setups did not raise the PAT or XMT flag); any other distance; forward `##`; a register S; LUT execution; the far form with a false condition; the CALLPA/CALLPB return; a second board.
*Controls:* positive, near `instr #label` (9 longs back, 9-bit S) under the same taken setup landed on its label in 3 of 3 repeats for each of the 42 (cog sled return `$0000_00C1`); negative, the near form under the not-taken setup fell through to its `JMP` in 3 of 3 for each of the 40 that have one (CALLPA and CALLPB have no not-taken form); EF-107 control, DJNZ far form read PC PLUS FIELD (`$4_00C0`) before any other case was read; words checked for every case (AUGS `$FF00_01FF`, the CSV opcode, I = 1, D = `c_x` or the event number, field = label's distance as an 18-bit count, near form = same word with S = -9, fall-through = the `$1EF` JMP); the hub sled handler and the case's words unchanged after every case.
*Support:* single-run, 3 fresh-cog repeats of every form, all agreeing in class, value, reporter and D-after
*Verdicts:* execution completed · observation: the far form's pushed return address is `$0004_00C4` in a hub sled long, i.e. landing `$0004_00C0` = `$1EF + $3FED1`, for every one of the 42 · conformance: not applicable (the documents are silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pi-sbranch-aug.spin2`; each case is run in a fresh worker cog (three forms: near taken, near not taken, far taken; 3 repeats each) with the cog filled `$0B0..$1EE` with `CALL #\c_csled`, the LUT with `CALL #\c_lsled`, hub `$3F000..$43FFF` with `CALL #\HANDLER` (`JMP #\c_hsled`); the landing is read from the CALL's pushed return address; log `debug_261112-134407` (2026-11-12)
*Result:* per case, T line `[class value kind ret x ...] $0000_0002 $0004_00C0 $0000_0003 $0004_00C4 ...` and cog line `label $0000_00C0, next address plus field $0004_00C0`; field line `$0003_FED1 $0003_FED1 $0000_01F7 $0000_01F7`; summary `SUMMARY cog [LABEL PC+FIELD OFF NOTTAKEN OTHER NOREADING] of 46: 0 42 0 0 0 4; DJNZ control reproduced EF-107 (1 yes) 1`

### EF-NNN · A backward `<instr> ...,##label` (AUGS + the instruction, the compiler's 18-bit count, label 303 longs back) lands on its label in hub execution on 42 S-branch instructions other than DJNZ, as `DJNZ` does — `CONFIRMED`
*KB:* the same files as the cog record (`language/pasm2/concepts/branch_addressing.yaml` and the 42 per-instruction pages listed there; `language/pasm2/djnz.yaml` control only). VO-J-057 (hub half, 42 of 46; the same four remain open).
*Kind:* characterization (boundary-map across a family; positive control = EF-107)
*Relation to the documents:* silent, as in the cog record (`silicon-doc-text.txt:5566`, `:5571-5575`; CSV 190-236); the served `branch_addressing.yaml:100` "not documented ... have not been run" is filled for these 42.
*Applicability:* identical to the cog record (Rev C P2, 200 MHz, `pnut-ts` v1.55.10 `-d`, 84,425 bytes, SHA-256 `89d9ae18b7ec89333e175f79767311f9c37e05686cd1d5aa31673c84a0ac06c4`)
*Coverage:* the same 42 instructions executed in place in hub RAM, each in its own 320-long block (16 sled longs, the label, 300 sled longs, AUGS, the instruction, `JMP`), with the pair 1,340 bytes after the block start and the label 136 bytes after it (field `$0003_FED1`). **not tested:** JPAT, JNPAT, JXMT, JNXMT; odd-byte landings (the sled word repeats only at 2-byte offsets, so a miss by an odd count would read OTHER or HUNG, not OFF BY k; none occurred); other distances; forward `##`; a register S; the far form with a false condition; the CALLPA/CALLPB return; a second board.
*Controls:* positive, the near form under the taken setup landed on its label (hub sled return = near label + 4) in 3 of 3 for each of the 42; negative, the near form under the not-taken setup fell through in 3 of 3 for each of the 40 that have one; the condition survives the `JMP D` entry into hub (the near controls show it, including JFBW/JNFBW, which the run-sheet note flagged as at risk); EF-107 control: DJNZ far form in hub landed on its label (ret `$2B20` = label `$2B1C` + 4); each hub far pair equals the cog template's word for word; words and handler checked and unchanged.
*Support:* single-run, 3 fresh-cog repeats of every form, all agreeing
*Verdicts:* execution completed · observation: the far form's pushed return address is the block's label + 4 for each of the 42 (e.g. DJZ `$25D8` for label `$25D4`; JNQMT `$1_18C8` for label `$1_18C4`) · conformance: not applicable
*Status:* accepted
*How proven:* same program, rig and log as the cog record (hub half of the same run)
*Result:* `SUMMARY hub [LABEL PC+FIELD OFF NOTTAKEN OTHER NOREADING] of 46: 42 0 0 0 0 4; DJNZ control reproduced EF-107 (1 yes) 1`; T line pattern `$0000_0001 $0000_0000 $0000_0003 <label+4> ...`; hub-block stride `$548` between consecutive cases' returns

No EF is drafted for the PAT or XMT cells: no accepted reading exists. The unexplained flag observations are in section 5.

## 5. Finding candidates

(a) Served YAML statements contradicted: **none**. The served statements are "Not documented ... have not been run" (`branch_addressing.yaml:100`; the `Backward <instr> ##Label` anti-patterns, e.g. `jct1.yaml:43-54`, `tjz.yaml:44-55`, `callpa.yaml:46-56`, `jxmt.yaml:42-53`, `jpat.yaml:42-53`). They become stale for the 42 once the two EFs are accepted (they would then cite the EF and state the measured behaviour); for JPAT, JNPAT, JXMT, JNXMT they stay true. `branch_addressing.yaml:97-99` (DJNZ) is reproduced, not changed. That file's `other_s_branches` wording must be rewritten when the EFs land (this is an update to coverage, not a contradiction).

(b) Observations from the printed-only GETBRK snapshots, not verdict-grade (the rig never uses them; no control isolates them). Recorded for planning, marked unexplained or unaccepted:
1. **PAT flag not raised** by `MODCZ _clr,_set WCZ` + `SETPAT #0,#0` (C=0, Z=1: `(INA & 0) == 0` is always true). SD:2159 and the SETPAT YAML (`language/pasm2/setpat.yaml` content: "set whenever the selected condition holds") say it is set. Snap bit 8 never set, log:314-316/322-324/774-776/782-784. Unexplained.
2. **XMT flag not raised** after `XINIT $4000_0004` ran to completion (XFI and XRO set; bit 10 clear), both modes. SD:2175 "Set whenever the streamer is ready for a new command". Unexplained. Note the SD names the event "streamer-empty" (SD:2116) and "ready for a new command" (SD:2175); the served `jxmt.yaml`/`pollxmt` text follows "streamer empty". A bench probe (section 3, fix 1) is needed before any claim.
3. **GETBRK WC D[3:1] ordering.** The setups change bit 1 for CT1 (JCT1: `$0C`→`$0E`, log:170; JNCT1: `$0E`→`$0C`), bit 2 for CT2 (JCT2 `$08`→`$0C` log:196; JNCT2 `$0C`→`$08` log:210), bit 3 for CT3 (JCT3 `$00`→`$08` log:222; JNCT3 `$08`→`$00` log:236). SD:2581-2583 lists D[03] = CT1, D[02] = CT2, D[01] = CT3, i.e. CT1 and CT3 reversed relative to what the log shows. The other bits follow the SD (SE1..4 bits 4-7, FBW bit 9 `$200`, XFI bit 11, XRO bit 12, XRL bit 13, ATN bit 14, QMT bit 15, INT bit 0). The near controls (flags decide the branches as designed) are consistent with the setups acting on the named counter; the reversed bit order is an observation about GETBRK, not about the branches. Candidate for its own small test (it needs ADDCT1 alone and GETBRK, nothing else).
4. **Event flags other than INT/XRL/ATN/QMT are not cleared on cog start.** Each run's `snap0` (before the setup) equals the previous run's final `snap` in the same physical cog (e.g. log:166-172: `$0E`, `$0C`, ..., stale CT/SE bits `$0070` carried into every later case), while the INT flag does start clear (JNINT P snap0 `$0E` after JINT T ended `$0F`). SD:2129/2195/2202/2209 only claim "cleared on cog start" for INT, XRL, ATN and QMT, so this agrees with them. It is why every setup here establishes its own flag state and why the near controls exist. Not new information against the SD; noted because it was not stated in the run-sheet note.
5. Not a finding but a record: XCONT after a perpetual XINIT did not stall in these runs (see section 3, "Run-sheet note").

## 6. Supersession / agreement notes

- **EF-107** (backward DJNZ `##`: cog misses at PC plus field taken positive, hub lands on label): reproduced bit-for-bit as the control in both modes (cog landing `$0004_00C0` here vs. `$0004_0004` there, which is the same rule `PC + field` at a different next-address: `$1EF` vs `$133`; hub: lands on label). Nothing superseded. The new EFs **extend** EF-107 to 42 further instructions. EF-107's *KB* line lists all 46 other pages "as the DJNZ result only", so those pages' anti-pattern text should now cite the new EFs.
- **EF-106** (`CALLD PA,#label` 20-bit field is a byte offset in hub; compiler encodes an instruction count): not affected. Related by contrast only: CALLPA/CALLPB use the 18-bit long-count form (CP-056) and land on the label in hub in this run, so they do not show the EF-106 miss (CALLPA `$FB44_CED1`, CALLPB `$FB54_CED1`, hub T ret `$6A80`, `$6FC8` = label + 4).
- **EF-099** (`COGATN` with the cog's own bit raises that cog's attention event): agrees. JATN/JNATN controls rely on it; the SET setup produced snap bit 14 (`$5870`, log:908) and the near JATN landed (log:906), the near JNATN fell through under it (log:915).
- **EF-112** (TRGINT1 under STALLI is held): not used beyond the INT SET setup; the setup's flag was raised (snap `$0F`, log:150, 152).
- **EF-123** (AUGS survives a cancelled instruction): unrelated; no interaction.
- Nothing in the ledger would be superseded by these results.
