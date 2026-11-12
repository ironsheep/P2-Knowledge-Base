# P-I and P-O, Visit-1B re-run: first-reader analysis (2026-11-12)

Logs (git-ignored; read with `grep -a`), cited `PI:N` and `PO:N` by line:

- P-I: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261112-153248.log` (943 lines)
- P-O: `.../tests/logs/debug_261112-153332.log` (961 lines)
- Visit-1 comparison logs: `debug_261112-134407.log` (P-I), `debug_261112-134447.log` (P-O), cited `V1-PI:N`, `V1-PO:N`.

Programs and the binaries that ran (the log's own "Size:" line equals the file; SHA-256 re-computed here with `sha256sum`):

| Program | `.bin` bytes | SHA-256 | Log line |
|---|---|---|---|
| `test-evidence-trust-pi-sbranch-aug.spin2` | 84,996 | `f407f9812cef3fce4bc8a7ba8d0861d390d8adb4b62380cb8a08da18d3fca2a4` | PI:6 |
| `test-evidence-trust-po-bitexact-lut-cordic.spin2` | 60,875 | `f6c68cc97008e5043d59effee7b6aeb06557683e90d7f908dbe52fc192fcbd3a` | PO:14 |

Both match `rerun-reviews.md` (first 16 hex) and the amendments in `pi-design.md`. Visit-1 binaries: P-I 84,425 bytes (`89d9ae18...`), P-O 58,800 bytes (`5587df96...`), so neither arm is a byte-identical replicate of Visit 1.

## 1. Summary

| Item | Reading | Status |
|---|---|---|
| P-I cog, 42 other S-branches + DJNZ control | PC PLUS FIELD, landing `$0004_00C0`, in every case | reproduces EF-136, no disagreement |
| P-I hub, 42 other S-branches + DJNZ control | LANDS ON LABEL (ret = label + 4), in every case | reproduces EF-137, no disagreement |
| P-I cog JPAT, JNPAT, JXMT, JNXMT | PC PLUS FIELD, `$0004_00C0`, all gates held | NEW, accept (draft EF-NNN) |
| P-I hub JPAT, JNPAT, JXMT, JNXMT | LANDS ON LABEL | NEW, accept (draft EF-NNN+1) |
| P-I SUMMARY | cog 46 PC+FIELD / 0 NO READING; hub 46 LABEL / 0 NO READING (was 42 + 4 NO READING) | PI:935, PI:938 |
| P-O arm W, 6 cells (WAITXMT WC/WZ/WCZ, no SETQ; flag set before; set during the wait) | CLEARED in all 6: the named flag(s) read 0 from preset %11 and %00, the unnamed flag kept | NEW, accept (draft EF-NNN+2) |
| P-O arm W premises and controls | 3 POLLXMT premises held; 2 SETQ controls held; GETBRK in-run control held | PO:664-666 |
| P-O arm A fixed pairing | NO TORN VALUE SEEN x4 (this one pairing, overlap proven) | not an entry |
| P-O arm A sweep (7 pairings x 4 lags) | NO READING x4 by design; every control held; 0 torn in 28 crossing phase-cases | no EF; rig worked as designed |
| P-O arms X, L, S, C, A timing | every verdict text equals Visit 1 except two C DRAIN/FILL verdicts (section 5) | one disagreement with EF-182, see 5.1 |
| P-O NO READING lines | 40 grep hits = 36 legend/field text + 4 real verdicts (the A sweep) | section 3 |

No RIG FAIL, no STEP HUNG, no OTHER in either log (`grep -ac "RIG FAIL|STEP HUNG|OTHER, see" PO log` = 0; P-I log: the only `RIG FAIL` hit is the legend, PI:13).

## 2. P-I re-run, derived from raw lines

### 2.1 Case format

Each case prints P (near form, taken setup), N (near form, not-taken setup), T (far form, taken setup), then the verdict. Columns of an R line: `class value kind ret x snap0 snap pa pb`. Classes: 1 LABEL, 2 PC PLUS FIELD, 4 NOT TAKEN. `snap0` / `snap` are the GETBRK WC words before and after the set-up (`snap` is the word the gate reads; `tres()` and the verdict never use them, `agree()` does, which is why event cases print `repeats agree 0`; verdict class, value, kind and D-after agree in every repeat of every case). GETBRK bit 8 = PAT, bit 10 = XMT, bit 11 = XFI, bit 12 = XRO (`BK_PAT = 8`, `BK_XMT = 10`, `BK_XFI = 11`, src lines 253-255; the log's `$1C70` = bits 4,5,6 stale SE plus 10, 11, 12).

Gate (src `sbad`, lines 645-659): PAT set needs bit 8 = 1; PAT clear bit 8 = 0; XMT set bits 10 and 11 both 1; XMT clear bit 10 = 0. The printed line `flag control after the setup, runs checked 9, not as intended 0` is 3 forms x 3 repeats.

### 2.2 Set-up gate values and landings (cog)

| Case | Form: set-up | snap0 -> snap (bit tested) | Gate | Lines |
|---|---|---|---|---|
| JPAT | P: PAT set | `$0070` -> `$0170` (bit 8 = 1) | held | PI:306 |
| | N: PAT clear | `$0070` -> `$0070` (bit 8 = 0) | held | PI:307 |
| | T: PAT set | `$0070` -> `$0170` | held | PI:308 |
| | control line | 9 checked, 0 bad | | PI:309 |
| JNPAT | P: PAT clear | `$0070` -> `$0070` | held | PI:315 |
| | N: PAT set | `$0070` -> `$0170` | held | PI:316 |
| | T: PAT clear | `$0070` -> `$0070` | held | PI:317; control PI:318 |
| JXMT | P: XMT set (3 reps) | `$0070`/`$1870`/`$1870` -> `$1C70` x3 (bits 10, 11 = 1) | held | PI:340-342 |
| | N: XMT clear (3 reps) | `$1870` -> `$0070`, `$0070` -> `$0070` x2 (bit 10 = 0) | held | PI:343-345 |
| | T: XMT set (3 reps) | `$0070`/`$1870`/`$1870` -> `$1C70` x3 | held | PI:346-348; control PI:349 |
| JNXMT | P: XMT clear | `$1870`,`$0070`,`$0070` -> `$0070` x3 | held | PI:355-357 |
| | N: XMT set | `$0070`,`$1870`,`$1870` -> `$1C70` x3 | held | PI:358-360 |
| | T: XMT clear | `$1870`,`$0070`,`$0070` -> `$0070` x3 | held | PI:361-363; control PI:364 |

In every one of these runs `snap0` has bit 8 (PAT) and bit 10 (XMT) clear, so the flag was raised by the set-up and was not left over.

Landings, cog: near P = class 1, kind 1, ret `$0000_00C1` (lands on `$C0`); near N = class 4, kind 4, ret 0 (falls through); far T = class 2, value `$0004_00C0`, kind 3, ret `$0004_00C4` in every repeat (PI:306-308, 315-317, 340-348, 355-363). Words: JPAT `$FBCC_10D1`/`$FBCC_11F7`, JNPAT `$FBCC_30D1`/`$31F7`, JXMT `$FBCC_14D1`/`$15F7`, JNXMT `$FBCC_34D1`/`$35F7`; AUGS `$FF00_01FF`; field `$0003_FED1` = expected; near S `$01F7` = expected (PI:303-305, 312-314, 337-339, 352-354). Verdicts: PI:310, 319, 350, 365 (PC PLUS FIELD).

### 2.3 Hub

| Case | Form: set-up | snap0 -> snap | Lines | Landing (ret; label) |
|---|---|---|---|---|
| JPAT | P set / N clear / T set | `$1870` -> `$1970` / `$1870` -> `$1870` / `$1870` -> `$1970` (bit 8) | PI:770-772; control PI:773 | T ret `$C9C4`, label `$C9C0` (PI:769); verdict PI:774 |
| JNPAT | P clear / N set / T clear | `$1870` -> `$1870` / `$1870` -> `$1970` / `$1870` -> `$1870` | PI:779-781; control PI:782 | T ret `$CF0C`, label `$CF08` (PI:778); verdict PI:783 |
| JXMT | P set (1 rep) | `$1870` -> `$1C70` | PI:804 | T ret `$DEE4` x3, label `$DEE0` (PI:803); verdict PI:812 |
| | N clear (3 reps) | `$1870`,`$0070`,`$0070` -> `$0070` | PI:805-807 | |
| | T set (3 reps) | `$0070`,`$1870`,`$1870` -> `$1C70` x3; control PI:811 (9 checked, 0 bad) | PI:808-810 | |
| JNXMT | P clear / N set / T clear (3 reps each) | `$1870`,`$0070`,`$0070` -> `$0070` / `$0070`,`$1870`,`$1870` -> `$1C70` / `$1870`,`$0070`,`$0070` -> `$0070` | PI:817-825; control PI:826 | T ret `$E42C` x3, label `$E428` (PI:816); verdict PI:827 |

Hub checks: T = class 1, value 0, kind 3, ret = label + 4 in every repeat; near P ret = T ret minus `$68` (JPAT `$C95C`, JNPAT `$CEA4`, JXMT `$DE7C`, JNXMT `$E3C4`); consecutive block labels differ by `$548` (`$C9C0`, `$CF08`, `$D450`, `$D998`, `$DEE0`, `$E428`); the hub far words equal the cog template's (third value of each `hub:` line = 1, PI:769, 778, 803, 816). Near N is class 4 (falls through) in every repeat. The far words and near S are unchanged from the cog case.

### 2.4 The 42 + DJNZ

Counts by `grep -acF` of the T-line pattern: cog `T far, taken rep 0 [...] $0000_0002 $0004_00C0 $0000_0003 $0004_00C4` = 47 cases (46 + DJNZ); the repeat lines 1 and 2 with the same values = 24 more, so 71 cog T lines; hub T lines with `$0000_0001 $0000_0000 $0000_0003` = 71; total T lines 142 = 71 + 71. `SUMMARY cog ... 0 46 0 0 0 0`, `SUMMARY hub ... 46 0 0 0 0 0`, `DJNZ control reproduced EF-107 (1 yes) 1` for both (PI:935, 938); MAPs PI:934 (all 2) and PI:937 (all 1). The DJNZ control: cog PI:24 (class 2 at `$0004_00C0`), hub PI:481.

## 3. P-O NO READING lines (40) classified

`grep -ac "NO READING" PO log` = 40. By line:

| Lines | Count | What it is | Real? |
|---|---|---|---|
| PO:231, 237, 243, ... 363 (every 6th; arm C case lines, cases 0..22) | 23 | legend text `case, reading (1 INDEPENDENT, 2 ONE HELD, 3 BOTH, 0 NEITHER, 4 NO READING)`; the printed reading is never 4 (values: cases 0-6 = 3, 7-8 = 2, 9-11 = 3, 12-13 = 2, 14 = 3, 15-22 = 2) | legend |
| PO:757, 759, 761, 763, 766, 769, 772, 775, 778, 781, 784, 787 | 12 | legend text of the arm S block line `reading (1 ALL ARRIVED, 2 NONE, 3 PARTIAL, 0 STRAY, 4 NO READING)`; printed readings: PO:757 = 2 (the receiver-disabled 128-long control, expected NONE), the other 11 = 1 (ALL ARRIVED) | legend |
| PO:957 | 1 | `steps that hung (each printed as NO READING where it was used) 0`: the count is 0 | legend/field text |
| PO:953, 954, 955, 956 | 4 | `VERDICT A long at offset 1 / 2 / 3, A word at offset 3: NO READING, no torn value in 7 cog pairings ... absence is not called NOT OBSERVED` | real, by design |

23 + 12 + 1 + 4 = 40. The four real ones are the sweep readings named in `RESULTS.md` ("a clean sweep reads NO READING"); none is a hung step, an overlap failure or a failed control.

## 4. P-O re-run arms

### 4.1 Arm W (PO:636-714), WAITXMT without SETQ

Worker (src 3469-3564): `XINIT #0,#0` and `POLLXMT WC` first, then set-up per state, then `GETBRK WC` (bit 10 kept), then the poll or the wait. NCO "rollover every clock" (`w_fq`). State 0: `SETQ w_fq`, `XINIT` 256 rollovers, `XCONT` 4 rollovers, `WAITX #400`, so both commands are over. State 1: the same XINIT/XCONT, no wait. State 2: as state 0, then a SETQ far timeout. State 3: `SETXFRQ #0`, perpetual XINIT with a perpetual XCONT buffered behind it, SETQ near timeout.

Premises (POLLXMT, one run each) (PO:637-645, 664):

| State | POLLXMT WC C | GETBRK XMT bit | Held |
|---|---|---|---|
| 0 (flag set before) | 1 (PO:638) | 1 (PO:639) | yes |
| 1 (XINIT then XCONT, no wait) | 0 (PO:641) | 0 (PO:642) | yes |
| 3 (NCO stopped, command buffered) | 0 (PO:644) | 0 (PO:645) | yes |

`W POLLXMT premises ... -1 -1 -1` (PO:664). SETQ controls (PO:646-663): event first from preset %11: C/Z written 0, the unnamed flag kept 1, 4 clocks, GETBRK bit 1, all three forms; timeout first from preset %00: written flag 1, unnamed kept 0, `$17B` = 379 clocks (inside 300..600), GETBRK bit 0, all three forms. `W SETQ controls ... -1 -1` (PO:665); `W in-run control, state 2 ... -1` (PO:666).

The six cells (each cell = two presets, each run twice with C, Z and the XMT bit identical: the repeat flag `$FFFF_FFFF` on every run line):

| Cell | Preset %11: C, Z after; clocks; GETBRK bit | Preset %00: C, Z after; clocks; GETBRK bit | Reading | Verdict line |
|---|---|---|---|---|
| state 0, WC | 0, 1; 2; 1 (PO:667-669) | 0, 0; 2; 1 (PO:670-672) | CLEARED (named C = 0, Z kept 1 / 0) | PO:674 |
| state 0, WZ | 1, 0; 2; 1 (PO:675-677) | 0, 0; 2; 1 (PO:678-680) | CLEARED (named Z = 0, C kept 1 / 0) | PO:682 |
| state 0, WCZ | 0, 0; 2; 1 (PO:683-685) | 0, 0; 2; 1 (PO:686-688) | CLEARED | PO:690 |
| state 1, WC | 0, 1; `$EA` = 234; 0 (PO:691-693) | 0, 0; 234; 0 (PO:694-696) | CLEARED | PO:698 |
| state 1, WZ | 1, 0; 234; 0 (PO:699-701) | 0, 0; 234; 0 (PO:702-704) | CLEARED | PO:706 |
| state 1, WCZ | 0, 0; 234; 0 (PO:707-709) | 0, 0; 234; 0 (PO:710-712) | CLEARED | PO:714 |

Gates all held: premise-held field `$FFFF_FFFF` on every reading line (PO:673, 681, 689, 697, 705, 713); state 0 needs GETBRK bit 1 in both runs (1 each) and a wait of at most 10 clocks (2); state 1 needs a wait of at least 200 clocks (234; the instruction before the wait costs about 22 clocks, so the XCONT takeover at about 256 rollovers reads about 234, as expected for one rollover per clock). The unnamed flag kept its preset in every run (`w_un`). The reading line prints `reading 1 CLEARED`.

Two things this arm does not show: it never reads the XMT flag after the wait, and presets %01 and %10 were not run.

### 4.2 Arm A

Timing premise (PO:791-818): all eight crossing forms read one more than aligned in lowest and highest (e.g. WRLONG aligned `9 8 7 6 5 4 3 10`, offset 1 `10 9 8 7 6 5 4 11`, PO:791-792; RDLONG aligned `15 14 13 12 11 10 9 16`, offset 1 `16 15 14 13 12 11 10 17`, PO:801-802): identical to EF-186.

Fixed pairing (cogs 1, 2; PO:819-895): cases 1-4 NO TORN VALUE SEEN, overlap proven (reader changes seen `$1044`/`$1388`), controls `-1 -1` (aligned long and in-long word never torn; byte-by-byte writes seen torn, PO:891). Case 6 (long byte by byte) torn `$3317` of `$9C40` reads (first torn `$B5B6_B7A4`); case 7 (word byte by byte) torn `$323A` (first `$0000_B5A2`).

Sweep (PO:896-952): reader/writer cogs 1/2, 1/3, 1/4, 1/5, 1/6, 1/7, 2/1 for d = 1..7; 4 start lags summed per (phase, case); every one of the 56 (phase, case) lines reads `runs overlapped of 4  4`, `reads 160_000`. No `A sweep torn run` line was printed (count 0). Case numbering: `asc` = 1, 2, 3, 4 (crossing: long at offsets 1, 2, 3, word at 3), 6 (long byte by byte, control), 7 (word byte by byte, control), 0 (aligned long, control), 5 (word at 1, in-long, control).

| d (cogs) | case 1 changes / torn | case 2 | case 3 | case 4 | case 0 (control) changes / torn | case 5 (control) | case 6 (b-b-b control) changes / torn | case 7 (b-b-b control) changes / torn |
|---|---|---|---|---|---|---|---|---|
| 1 (1,2) PO:897-904 | 16,657 / 0 | 16,657 / 0 | 16,657 / 0 | 16,658 / 0 | 20,002 / 0 | 20,000 / 0 | 160,000 / 52,315 | 77,141 / 51,436 |
| 2 (1,3) PO:905-912 | 16,657 / 0 | 16,657 / 0 | 16,657 / 0 | 16,658 / 0 | 20,002 / 0 | 20,000 / 0 | 160,000 / 52,315 | 77,141 / 51,436 |
| 3 (1,4) PO:913-920 | 16,662 / 0 | 16,662 / 0 | 16,662 / 0 | 16,658 / 0 | 20,000 / 0 | 20,000 / 0 | 160,000 / 52,313 | 77,141 / 51,436 |
| 4 (1,5) PO:921-928 | 16,662 / 0 | 16,662 / 0 | 16,662 / 0 | 16,658 / 0 | 20,000 / 0 | 20,000 / 0 | 160,000 / 52,313 | 77,141 / 51,436 |
| 5 (1,6) PO:929-936 | 16,662 / 0 | 16,662 / 0 | 16,662 / 0 | 16,658 / 0 | 20,000 / 0 | 20,000 / 0 | 160,000 / 52,313 | 77,141 / 51,436 |
| 6 (1,7) PO:937-944 | 16,662 / 0 | 16,662 / 0 | 16,662 / 0 | 16,658 / 0 | 20,000 / 0 | 20,000 / 0 | 160,000 / 52,313 | 77,141 / 51,436 |
| 7 (2,1) PO:945-952 | 16,660 / 0 | 16,660 / 0 | 16,660 / 0 | 16,664 / 0 | 20,000 / 0 | 20,000 / 0 | 160,000 / 52,314 | 77,140 / 51,432 |

Per crossing case: 7 phases x 4 lags = 28 runs, 4,480,000 reads in total over the 4 cases, 0 torn. Both byte-by-byte controls tore in all 7 phases (about 33 % and 32 % of reads); the aligned and in-long controls never tore in any phase. Rig gate logic checked against `a_sweep` (src 2451-2473): for the long cases the controls are `asc` index 4 (case 6) and 6 (case 0); for the word case 5 (case 7) and 7 (case 5); `nr`, `rig`, `torn` all FALSE, so the last branch (NO READING, "absence is not called NOT OBSERVED") prints (PO:953-956). That is the reading pre-registered in the design ("a clean sweep reads NO READING"). No EF.

What that reading may not be turned into: "never torn in the tested phases" as a served statement. The hub phase is "assumed from cog numbers" (src header 212-216), and no control shows a one-clock window can be hit.

## 5. Comparison with the accepted Visit-1 entries

### 5.1 DISAGREEMENT: arm C hub-operation figures and two classifications (EF-182)

`grep -an "VERDICT" ` on both P-O logs gives identical verdict text for every arm except two lines of the C DRAIN/FILL block:

| Line | Visit 1 | Visit-1B |
|---|---|---|
| WRLONG DRAIN/FILL (case 11) | V1-PO:502 `NOT SEPARABLE FROM TIME, no WAITX rung has this period` | PO:502 `AS THE WAITX OF EQUAL PERIOD ... the rung case is 17` |
| WRBYTE DRAIN/FILL (case 13) | V1-PO:506 `NOT SEPARABLE FROM TIME` | PO:506 `AS THE WAITX OF EQUAL PERIOD ... the rung case is 17` |

Cause in the raw lines (mean period, largest stamp interval; `C hub-op verdict for case ... its mean period` lines):

| Position / op | Visit 1 | Visit-1B | Lines |
|---|---|---|---|
| WAIT RDLONG | 14 | 12 | V1-PO:391; PO:391 |
| WAIT WRLONG | 8 | 6 | V1-PO:394; PO:394 |
| WAIT RDBYTE | 14 | 12 | V1-PO:397; PO:397 |
| WAIT WRBYTE | 8 | 6 | V1-PO:400; PO:400 |
| WAIT COGID | 6 | 6 | V1-PO:403; PO:403 |
| WAIT SETQ+RDLONG x4 | 17 | 15 | V1-PO:406; PO:406 |
| DRAIN RDLONG | 16 / largest 18 | 16 / 16 | V1-PO:418; PO:418 |
| DRAIN WRLONG | 15 / 16 | 14 / 16 | V1-PO:421; PO:421 |
| DRAIN RDBYTE | 16 / 18 | 16 / 16 | V1-PO:424; PO:424 |
| DRAIN WRBYTE | 15 / 16 | 14 / 16 | V1-PO:427; PO:427 |
| DRAIN COGID | 14 / 16 | 14 / 16 | V1-PO:430; PO:430 |
| FILL (all rows) | NOP 16, RDLONG 24, WRLONG 16, RDBYTE 24, WRBYTE 16 | same | V1-PO:463-490; PO:461-490 |
| WAITX #40 control | 44, LOST | 44, LOST | |

So the same hub operations cost 2 clocks less in the wait position (RDLONG, WRLONG, RDBYTE, WRBYTE, SETQ+RDLONG), and the WRLONG/WRBYTE drain mean period moved from 15 to 14, which now has a WAITX rung (case 17). EF-182 as written (op intervals `4, 14, 8, 14, 8, 6, 17`; "7 of 9 AS THE WAITX, 2 NOT SEPARABLE"; WRLONG and WRBYTE DRAIN period 15) does not reproduce at the 1B build: the 1B build reads `4, 12, 6, 12, 6, 6, 15`, 9 of 9 AS THE WAITX, and the drain period 14. What does reproduce: WAIT position 6 of 6 UNDISTURBED (PO:493-498); the WAITX #40 control LOST (PO:492); drain RDLONG, RDBYTE, COGID periods and every FILL row; the headline "match a WAITX of equal mean period, none lost in the wait position". The `.bin` differs by 2,075 bytes, so the worker's hub addresses moved; hub-operation cost depends on slice alignment (EF-144, EF-186), which is the probable cause, but nothing here tests it, so it is recorded as unexplained below. EF-182's numbers are specific to the Visit-1 build; its verdict text "2 NOT SEPARABLE" is not wrong for that build. Recommendation: do not touch EF-182; add an `EF-INDEX.md` note (EF-182: replicate at another image alignment, 9 of 9) when the arbiter files these.

### 5.2 Everything else (agreement)

| Arm / accepted entry | 1B reading | Agrees |
|---|---|---|
| P-I EF-136 (cog, 42) | 42 instructions PC PLUS FIELD, `$0004_00C0`, ret `$0004_00C4`, kind 3, all repeats (PI:24-231, 239-... and the counts in 2.4) | yes, identical |
| P-I EF-137 (hub, 42) | LANDS ON LABEL, ret = label + 4, block stride `$548` | yes, identical (hub labels moved, 12-byte shift noted in `rerun-reviews.md`) |
| P-I DJNZ control (EF-107) | cog class 2 at `$4_00C0`, hub class 1 | yes |
| EF-168 XORO32 | model control 48 of 48 (PO:28, 37), variant 0 = 128 of 128 (PO:38), out-of-sample 80 of 80 (PO:39); seed `$0000_0001` values `$6269_0201 $8490_8405 ...` (PO:29) | yes |
| EF-169 `??` | PO:48-63: long 128 of 128, byte `$0000_0005`/`$93`/`$C0`, word `$8405`/`$3D93`/`$C000` | yes |
| EF-170 SEUSS | maps PO:66, 87; 17 of 17 twice, 50 of 50, 32 / 32 (PO:84, 105-107) | yes |
| EF-171 RGBSQZ | `40 0 -1` (PO:117) | yes |
| EF-172 ALTI, EF-173 AUG | PO:120-153: r `$1234_5678`, `$BD`, r2 `$1234_5678`, d `$0ABC`; `$5A5A_4005`, 7, `$A5A5_A007`; controls `-1 -1 -1` | yes |
| EF-174, EF-175 RDLUT/WRLUT | 53 cases all AS PREDICTED (PO:157-209); families 14/14/4/7/4/3/2 (PO:211-223) | yes |
| EF-176 SETLUTS boundary | cogs 2, 3; counter control 6, 6, 2o = 0 in 16 rounds, 0 timeouts (PO:717-733); d0 = d1 = 2 (PO:750, 754); k = 0 and 40 opposite sides, e spread 0 | yes |
| EF-177 block sizes | 9 of 9 new blocks ALL ARRIVED (PO:764-788) + controls `-1 -1` (PO:789) | yes |
| EF-178 | case readings 7, 8, 12, 13 = 2 (ONE HELD), 15-22 = 2; hold depth and fill (CLEAN THROUGH N = 7) verdicts PO:368, 372, 385 | yes |
| EF-179, EF-180, EF-181 | PO:600-612 (stale `$14D`, `$C`; QSQRT Y = 0, QMT 0; X `$FFFF_FFF5` and Y 10 kept across COGINIT) | yes |
| EF-183, EF-184, EF-185 | class counts `0 5 2 6` (PO:591), exact cases PO:594-596, QFRAC same x3, unit and round trip (PO:632-635) | yes |
| EF-186 | timing premise 8 of 8 +1 (PO:791-818) | yes |

The Visit-1 fixed-pairing race (V1-PO:803-875) carries minor differences: case 6 first torn value `$A1A2_A3B8` with `$3316` torn (V1-PO:859) against `$B5B6_B7A4` with `$3317` (PO:875); crossing-case reader changes `$1046` in cases 1-3 and `$1044` in case 4 in Visit 1 (V1-PO:814, 823, 832, 841) against `$1044` in all four (PO:830, 839, 848, 857). These are in a wide-window tear control and a count of changes; no verdict differs. It was never an EF (E20 was held).

## 6. Draft EF records

Take the next ids from the ledger header (`**Next EF ID: EF-193**`, line 21); EF-NNN = EF-193, EF-NNN+1 = EF-194, EF-NNN+2 = EF-195. Not filed. `*KB:*` paths verified with `ls` (all exist under `deliverables/ai/P2/`).

### EF-NNN · In cog execution a backward `<instr> ...,##label` (AUGS plus the instruction, the compiler's 18-bit count, label 303 longs back) misses its label on `JPAT`, `JNPAT`, `JXMT` and `JNXMT` and lands in hub at PC plus the field taken positive, as `DJNZ` and the other 42 S-branch instructions do — `CONFIRMED`
*KB:* `language/pasm2/concepts/branch_addressing.yaml` (`other_s_branches`); `language/pasm2/jpat.yaml`, `jnpat.yaml`, `jxmt.yaml`, `jnxmt.yaml` (the backward `##Label` anti-pattern entries); `language/pasm2/djnz.yaml` (control only). VO-J-057 (the last four of 46).
*Kind:* characterization (boundary-map across a family; positive control EF-107; completes EF-136)
*Relation to the documents:* silent: `silicon-doc-text.txt:5566` lists the S-branch family and `:5571-5575` shows `##` only for `AND` and `DJNZ`; the instruction CSV rows (JPAT row 189, JXMT row 191 per the served pages) give "jump to S" and no augmented-field rule; the served pages say "Not documented ... only backward DJNZ has been run". Agrees with the behaviour measured for the other 42 (EF-136).
*Applicability:* Rev C P2, bare board, 200 MHz (`_clkfreq 200_000_000` from the 20 MHz crystal), `pnut-ts` v1.55.10 `-d`; `.bin` 84,996 bytes, SHA-256 `f407f9812cef3fce4bc8a7ba8d0861d390d8adb4b62380cb8a08da18d3fca2a4`; P0 is driven by the PAT set-up (`DRVL`/`DRVH`, released with `FLTL`), nothing attached to P0; log `debug_261112-153248`, 2026-11-12.
*Coverage:* backward `##label` of 303 longs (field `$0003_FED1`, 18-bit count) executed in cog RAM from `$1EF`, label at cog `$0C0`, on JPAT, JNPAT, JXMT, JNXMT, each under the setup that makes its condition true (PAT set by `DRVL P0`, `SETPAT #1,#1` with C = 0 Z = 1 so the pattern is false, `DRVH P0`, `DRVL P0`; XMT set by `SETXFRQ $8000_0000`, `XINIT $4000_0100`, `XCONT $4000_0004`, `WAITX #400`). **not tested:** any other distance; forward `##`; a register S; LUT execution; the far form with a false condition; the pin or streamer state other than those set-ups; a second board.
*Controls:* positive, the near form `instr #label` (9 longs back) under the same taken setup landed on its label in 3 of 3 repeats (cog sled return `$0000_00C1`; PI:306, 315, 340-342, 355-357 and the N lines for the partners); negative, the near form under the not-taken setup fell through to its `JMP` in 3 of 3 (class 4); flag gates by the GETBRK WC word after each set-up, read before the near and far runs (PAT set bit 8 = 1 `$0170`, PAT clear bit 8 = 0 `$0070`, XMT set bits 10 and 11 = 1 `$1C70`, XMT clear bit 10 = 0 `$0070`), `flag control after the setup, runs checked 9, not as intended 0` for each of the four cases (PI:309, 318, 349, 364), and bit 8 and bit 10 clear before the set-up in every run; EF-107 control, the `DJNZ` far form read PC PLUS FIELD (`$0004_00C0`) before any other case was read (PI:24-25); words (AUGS `$FF00_01FF`, the opcode with I = 1, D = the event number, field = the label's distance as an 18-bit count, near form = same word with S = -9, fall-through = the `$1EF` JMP) and the handler checked for every case.
*Support:* single-run, 3 fresh-cog repeats of every form, all agreeing in class, value, kind and D-after (the printed GETBRK snapshots differ across repeats in the XMT cases because XFI and XRO persist across a cog restart; the verdicts never use them)
*Verdicts:* execution completed · observation the far form's pushed return address is `$0004_00C4` in a hub sled long, i.e. landing `$0004_00C0` = `$1EF + $3FED1`, for each of the four · conformance not applicable (the documents are silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pi-sbranch-aug.spin2`; each case is run in a fresh worker cog (near taken, near not taken, far taken; 3 repeats each) with the cog filled `$0B0..$1EE` with `CALL #\c_csled`; the landing is read from the CALL's pushed return address; log `debug_261112-153248` (2026-11-12)
*Result:* T line per case `[class value kind ret x ...] $0000_0002 $0004_00C0 $0000_0003 $0004_00C4 ...` (JPAT PI:308, JNPAT PI:317, JXMT PI:346-348, JNXMT PI:361-363); cog line `label $0000_00C0, next address plus field $0004_00C0`; `SUMMARY cog [LABEL PC+FIELD OFF NOTTAKEN OTHER NOREADING] of 46: 0 46 0 0 0 0; DJNZ control reproduced EF-107 (1 yes) 1` (PI:935)

### EF-NNN+1 · In hub execution a backward `<instr> ...,##label` (AUGS plus the instruction, the compiler's 18-bit count, label 303 longs back) lands on its label on `JPAT`, `JNPAT`, `JXMT` and `JNXMT`, as `DJNZ` and the other 42 S-branch instructions do — `CONFIRMED`
*KB:* the same files as EF-NNN.
*Kind:* characterization (boundary-map across a family; positive control EF-107; completes EF-137)
*Relation to the documents:* silent, as EF-NNN; agrees with the PASM2 manual's hub rule for `##Label` ("multiplied by 4 then added to PC when in Hub execution mode", `pasm2-manual-text.txt:2192, 2209, 2613, 2648, 2673, 2690`) and with EF-137.
*Applicability:* as EF-NNN (`.bin` 84,996 bytes, SHA-256 `f407f9812cef3fce4bc8a7ba8d0861d390d8adb4b62380cb8a08da18d3fca2a4`, log `debug_261112-153248`).
*Coverage:* the four instructions executed in place in hub RAM, each in its own 320-long block (16 sled longs, the label, 300 sled longs, AUGS, the instruction, `JMP`), the pair 1,340 bytes after the block start and the label 136 bytes after it (field `$0003_FED1`); the set-ups run in cog. **not tested:** odd-byte landings (a miss by an odd count would read OTHER or HUNG; none occurred); other distances; forward `##`; a register S; the far form with a false condition; a second board.
*Controls:* positive, the near form under the taken setup landed on its label (hub sled return = near label + 4) in 3 of 3 for each; negative, the near form under the not-taken setup fell through in 3 of 3; the condition survives the `JMP D` entry into hub (the near controls show it); flag gates as EF-NNN (`$1970`/`$1870` for PAT set/clear, `$1C70`/`$0070` for XMT set/clear; 9 checked, 0 bad, PI:773, 782, 811, 826; bit 8 and bit 10 clear before every set-up); EF-107 control: the `DJNZ` far form in hub landed on its label (PI:481); each hub far pair equals the cog template's word for word; words and handler checked and unchanged.
*Support:* single-run, 3 fresh-cog repeats of every form, all agreeing.
*Verdicts:* execution completed · observation the far form's pushed return address is the block's label + 4 for each of the four (JPAT `$C9C4` for label `$C9C0`; JNPAT `$CF0C`/`$CF08`; JXMT `$DEE4`/`$DEE0`; JNXMT `$E42C`/`$E428`) · conformance not applicable
*Status:* accepted
*How proven:* same program, rig and log as EF-NNN (hub half of the same run).
*Result:* T line pattern `$0000_0001 $0000_0000 $0000_0003 <label+4> ...` (PI:772, 781, 808-810, 823-825); `SUMMARY hub [LABEL PC+FIELD OFF NOTTAKEN OTHER NOREADING] of 46: 46 0 0 0 0 0; DJNZ control reproduced EF-107 (1 yes) 1` (PI:938); hub-block stride `$548`.

### EF-NNN+2 · `WAITXMT WC`, `WZ` and `WCZ` with no preceding `SETQ` write 0 to the flag or flags they name and leave the other flag as it was, whether the XMT flag was already set (2 clocks) or is set during the wait by a queued streamer command taking over (234 clocks) — `CONFIRMED`
*KB:* `language/pasm2/waitxmt.yaml` (`no_setq_behavior`, `flags_affected`, `description`); `language/pasm2/pollxmt.yaml` (the poll used as a premise); `architecture/event_system.yaml`.
*Kind:* characterization (extends EF-020, which names a 14-instruction wait family that does not include WAITXMT)
*Relation to the documents:* silent for this instruction: `waitxmt.yaml` "Not documented: what the WC, WZ or WCZ effect writes to C and Z when no SETQ precedes this instruction"; Parallax's documents state the result only for the SETQ timeout case. Agrees with the served sibling pages (`waitxfi.yaml`, `waitxro.yaml`, `waitatn.yaml` `no_setq_behavior`, citing EF-020).
*Applicability:* Rev C P2, bare board, 200 MHz, `pnut-ts` v1.55.10 `-d`; `.bin` 60,875 bytes, SHA-256 `f6c68cc97008e5043d59effee7b6aeb06557683e90d7f908dbe52fc192fcbd3a`; log `debug_261112-153332`, 2026-11-12; no pins used (streamer commands carry no pins or DACs).
*Coverage:* WAITXMT with WC, WZ and WCZ, from preset %CZ = 11 and = 00, in two states: (0) XMT set before the wait (NCO one rollover per clock, `XINIT` 256 rollovers, `XCONT` 4 rollovers queued behind it, `WAITX #400`; wait 2 clocks) and (1) XMT set during the wait (the same `XINIT` and `XCONT`, no wait; wait 234 clocks). Each wait is preceded in the same run by `GETBRK WC`, whose XMT bit is 1 before every state-0 wait and 0 before every state-1 wait. **not tested:** presets %01 and %10; other streamer commands, modes or NCO rates; WAITXMT after other event sources; the XMT flag read after the wait; `SETQ`-armed waits other than as controls; hub-executed WAITXMT.
*Controls:* three POLLXMT premises held (state 0 C = 1 with GETBRK bit 1; state 1 C = 0 with bit 0; NCO stopped with a perpetual command buffered C = 0 with bit 0, PO:638-645, 664); with a SETQ and the event first the written flags read 0 from preset %11 in 4 clocks and, with the timeout first (NCO stopped, command buffered), 1 from preset %00 in 379 clocks (300..600) for all three forms (PO:646-663, 665); the in-run GETBRK XMT bit was 1 before every event-first wait (PO:666); the flag the effect does not name kept its preset in every cell.
*Support:* single-run; each run executed twice in fresh cogs with C, Z and the XMT bit identical (repeat flag `$FFFF_FFFF` on every line; clocks are not compared)
*Verdicts:* execution completed · observation 6 of 6 cells CLEARED: WC wrote C = 0 and left Z at its preset, WZ wrote Z = 0 and left C, WCZ wrote both 0, from both presets and in both states · conformance not applicable (the documents are silent)
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` arm W (worker `w_ent`, `arm_w`); log `debug_261112-153332`
*Result:* e.g. state 0 WZ preset %11 `C, Z = $0000_0001 $0000_0000`, 2 clocks, GETBRK bit 1 (PO:675-677); state 1 WCZ preset %00 `0 0`, `$0000_00EA` clocks, bit 0 (PO:710-712); `VERDICT W WAITXMT WC, no SETQ, flag set before: CLEARED` (PO:674) and the five others (PO:682, 690, 698, 706, 714); `W POLLXMT premises ... -1 -1 -1`, `W SETQ controls ... -1 -1`, `W in-run control ... -1` (PO:664-666)

Not drafted: (a) POLLXMT as an entry: it is exercised only as a premise (WC form, three states, no SETQ forms), and its C result equalled the in-run GETBRK XMT bit in all three (1, 0, 0); it is a control in the WAITXMT entry, not a result. (b) The arm A sweep: no entry (reading NO READING by design). (c) The set-ups' own behaviour (the PAT pin transition and the XCONT takeover raising the flags): the 1B logs show only that those set-ups raised the flags (the gate values above); what raises the flag is the P-P probe's question and is not claimed here.

## 7. Served YAML contradicted by these logs (class search over `deliverables/ai/P2/`)

Searches: `grep -rlF "only backward DJNZ has been run"`; `grep -rnE "set whenever the selected condition|ready for a new command|set whenever the streamer"`; `grep -rlis waitxmt|jpat|jnpat|jxmt|jnxmt`; `grep -rnisE "no_setq|without a setq"`.

A. Stale statements now false for these four (not contradicted by a measurement of the opposite; false by omission once EF-NNN and NNN+1 and EF-136/137 stand):
- `language/pasm2/jpat.yaml:42-53`, `jnpat.yaml`, `jxmt.yaml:42-53`, `jnxmt.yaml:42-53`: "Not documented: whether a backward JPAT ##Label lands on its label ... only backward DJNZ has been run" and the `source:` line "this instruction not run".
- `language/pasm2/concepts/branch_addressing.yaml:100` `other_s_branches`: "have not been run" (false for all 46 since EF-136/137; these logs finish the 46).
- The same sentence "only backward DJNZ has been run" is in 46 pages (`grep -rlF` count 46: every S-branch page except `djnz.yaml`), each already false for the 42 of EF-136/137 and for these four after this run.

B. Fillable by EF-NNN+2: `language/pasm2/waitxmt.yaml:3, 23-24, 30-31` ("Not documented ... no SETQ"), and `:4` ("EF-020 ... does not cover this instruction"). Not contradicted; the siblings (`waitxfi.yaml:3`, `waitxro.yaml:3`, `waitatn.yaml:3`) already state the measured form.

C. Contradicted by evidence outside these two logs (V1 plus the P-P probe, which this report does not re-derive), not by 1B alone:
- "The streamer-empty event flag is set whenever the streamer is ready for a new command": `waitxmt.yaml:26-27`, `pollxmt.yaml:9-10`, `jxmt.yaml:5-6`, `jnxmt.yaml:8-9`, `xcont.yaml:46`, `architecture/event_system.yaml:39`, `:132` ("The streamer being ready for a new command"), `architecture/interrupts.yaml:339`. V1 (`pi-analysis.md` 3, V1-PI:346-355) left XMT clear after a lone `XINIT` ran to completion; in these logs the flag is set after `XINIT` plus a queued `XCONT` and `WAITX #400` (PI:340, PO:638-639) and clear while the `XCONT` is still buffered (PO:641-642, 644-645). The 1B logs by themselves support only "set after the queued command has taken over and both ended" and "clear while it is queued".
- "(the PAT flag) is then set whenever the selected condition holds": `setpat.yaml:16-17`; `event_system.yaml:122` (`set_by`). V1 (`pi-analysis.md` 3: C = 0, Z = 1, mask 0, match 0, an always-true condition) left bit 8 clear. In these logs the flag is set by `SETPAT #1,#1` followed by a pin that goes false, true, false (PI:306: `$0070` -> `$0170`), and stays set while the pin is false again. The 1B logs alone are consistent with a latched flag set on becoming true.

D. Not contradicted: `jpat.yaml` / `jxmt.yaml` descriptions of flag clearing (not read by these logs); `waitxmt.yaml:28` "cleared upon XINIT, XZERO, XCONT, POLLXMT, WAITXMT, JXMT or JNXMT" (state 1: clear after XCONT, PO:641-642).

No served YAML cites EF-182 (`grep -rnl EF-182 deliverables` empty), so the section 5.1 difference reaches only `EF-INDEX.md` line 223.

## 8. Unexplained and unchecked

Unexplained (recorded, not chased):
1. Section 5.1: why the same hub operations cost 2 clocks less in the 1B P-O build (RDLONG/WRLONG/RDBYTE/WRBYTE/SETQ+RDLONG in the wait position, and WRLONG/WRBYTE in the drain). Probable cause is the worker's hub slice alignment after a 2,075-byte larger image; not tested.
2. Whether the PAT and XMT flags are cleared by the jump (`JPAT`, `JXMT` and their partners clear the flag "whether or not the branch is taken") or by cog start. In every P-I case the next run's `snap0` has bit 8 and bit 10 clear after a run whose last post-set-up word had them set (e.g. PI:340-341: `$1C70` then `$1870`; PI:306 then 307), while bits 11 and 12 (XFI, XRO) persist (`$1870`). Both explanations fit; no control separates them; not claimed. (EF-149 covers INT, XRL, ATN, QMT cleared and SE1..4, FBW, XFI, XRO kept, and does not mention PAT or XMT.)
3. Arm A fixed pairing: the first torn value and torn count of the byte-by-byte controls differ slightly from Visit 1 (section 5.2); the sweep shows both controls tearing in all seven phases.

Not checked:
- The 1B source was not re-read beyond the lines cited (`sbad`, `agree`, `tres`, `a_sweep`, `arm_w`, `w_ent`); the compile and image were not re-run.
- The P-P log (`debug_261112-153208.log`) was not read; section 7 C uses it only as the arbiter's context.
- Whether the on-board P0 had anything attached; the log cannot show it (the PAT set gate held in all runs).
- `EF-INDEX.md` rows were not edited; the P-I `.bin` SHA/size of Visit-1 EF-136/137 stays as filed.

## 9. Commands that reproduce the numbers

- `sha256sum` and `stat -c %s` on the two `tests/*.bin`.
- `grep -ac "NO READING"` on the P-O log (40); the line list from `grep -an "NO READING" --only-matching`.
- `grep -acF 'T far, taken rep 0 [class value kind ret x snap0 snap pa pb] $0000_0002 $0004_00C0 $0000_0003 $0004_00C4'` on the P-I log (47) and `grep -acE 'T far, taken rep [012] .* \$0000_0001 \$0000_0000 \$0000_0003 '` (71).
- `grep -an "VERDICT"` on both P-O logs, then compare; `grep -an "hub-op verdict for case"` and `grep -an "DRAIN/FILL: mean period and largest stamp interval"` on both.
- `grep -ac "A sweep torn run"` on the P-O log (0).
- `grep -an "flag control after the setup"` on the P-I log (8 lines, all `not as intended 0`).
