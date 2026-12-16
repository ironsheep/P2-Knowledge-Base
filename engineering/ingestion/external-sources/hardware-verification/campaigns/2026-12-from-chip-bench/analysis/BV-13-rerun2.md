# BV-13 pad-and-dac-no-wire, re-run 2: first-reader analysis (2026-12-15)

First reader of the re-run. Every verdict is re-derived from the raw values in the log against the program's pre-registered contract (L23-L41 and the verdict code). I read the whole log, VERDICT lines included, so the independence is in the arithmetic, not the reading order. Hints from Chip's notes are not read and are cited nowhere as agreement. Nothing was filed, staged, committed or edited besides this file.

**Status of this run.** The program moved from P40..P47 to P4..P11 (the board breaks out P0..P31 only). The earlier run on P40..P47 is VOID by rule, so **every arm's result here is its only valid result**, read in full below, and no line of this file compares a value with that run or calls anything a replication.

Log (cited `L<n>`, the file's own line numbers): `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-181450.log`.
Program (cited `S<n>`): `.../campaigns/2026-12-from-chip-bench/tests/test-bv-13-pad-and-dac-no-wire.spin2` (2,982 lines).

## 0. What ran, and log integrity

| Item | Value |
|---|---|
| Program version | last commit touching `tests/test-bv-13-pad-and-dac-no-wire.spin2` = `f47e9e69` (2026-12-15 17:50:28); `git status` on `tests/` clean, so HEAD is the source. Source mtime 17:34:48, binary `bench/build/test-bv-13-pad-and-dac-no-wire.bin` 35,439 bytes, mtime 18:09:59 (run-summary.md:336 "35439 bytes"), run at 18:14:50 (L1). Equals the independent reviewer's build (35,439). The log carries a file name only; I did not rebuild. |
| Board | P2-EC, Rev C, N = 1, PropPlug `P6yh4spg` (L10), `pnut-term-ts` v1.1.4, `pnut-ts` 1.55.13; wire list none (run-summary.md). Board, revision and N from the dispatch. |
| Pins | P4..P11 driven or configured; P15 read only; nothing attached; none of P0..P3 (L22; reviewer round 6). |
| Report range | title L21, closing L166 `--- end of report: 145 lines above ---`; 166 - 21 = 145 = 145 (`bv13_rerun2.py`). **Not LOG TAIL LOST.** One `end of report` line. |
| END | L167 `=== END ===`, 96 ms after the closing line (L166 .358, L167 .454). |
| Cut and marks | `[CUT]` 0; no RIG FAIL, FAILED, NO VERDICT or INCONCLUSIVE result in the report range after the pre-registration block; the only `*` is on D2's counts, which vary by 1 between runs (section 3, D2); the one `~` is the text "~12.9 mV" (L73), not a twin mark; no row prints a twin mark; timestamps never decrease. |
| Stamps | seven `stamps:` lines (L82, L92, L96, L118, L130, L151, L157), each `WAITCT1 release less target 4 ... one value per path: yes`, paths 2, 4, 2, 2, 1, 1, 1 (script). |
| Words | L42-L43 print the composed words and `equal to the hand-decoded words: yes`. |
| Run time | the report spans 18:14:51.366 to 18:14:52.358 (1.0 s) against the 30 s hang limit. |

## 1. Summary

| Arm | Verdict (re-derived from raw) | Printed verdict | Agrees | VOID | VO row |
|---|---|---|---|---|---|
| CAP-Y, -OWN, -O, -T, -H | all five held: each route reads its pin low and high, 3 runs equal | held (L46-L50) | yes | no | none (controls) |
| T bracket TL | held: Adj Logic reads 0 at code 0 and 16 at code 255 in both halves, U = Dn = 121 | held (L61) | yes | no | VO-J-157 |
| **TS** Adj Schmitt | **HYSTERESIS: U 161, Dn 86, H 75 codes in each of 3 runs** | HYSTERESIS (L67) | yes | no | VO-J-157 |
| **TD** Adj > D at $40, $80, $C0 | **OFFSET-CONSTANT: U = Dn = D at all three, spread 0, 3 runs** | OFFSET-CONSTANT (L68) | yes | no | VO-J-157 |
| Y P_SYNC_IO on the ADJ input | SAME-KNEE (f 9 and f 9) | SAME-KNEE (L84) | yes | no | VO-J-158 |
| R TESTP P8 | KNEE at f 9, exact | same (L100) | yes | no | VO-J-160 |
| R TESTB INA | KNEE at f 10, exact | same (L101) | yes | no | VO-J-160 |
| S P_SYNC_IO on own-pin read-back | LATER-KNEE by 1 (f 9, f 10) | same (L103) | yes | no | VO-J-159 |
| O1 OTHER with P10 inverted | FROM-OUT | same (L113) | yes | no | VO-J-161 |
| O2 OTHER with P10 smart | FROM-SMART-OUTPUT | same (L117) | yes | no | VO-J-161 |
| O3 (sub-reading) | P10 rise knee 9, P11 fall knee 9, difference 0 | same (L119) | yes | no | VO-J-161 (prints only) |
| D1 %00001 | TRACKS-PERIOD, f - P = 5 at P 16, 24, 40 | same (L134) | yes | no | VO-J-162 |
| D1 %00010 | TRACKS-PERIOD, f - P = 5 at P 16, 24, 40 | same (L137) | yes | no | VO-J-162 |
| D1 %00011 | TRACKS-PERIOD, f - P = 5 at P 256, 512 | same (L140) | yes | no | VO-J-162 |
| D2 Z after DIRL | KEPT in 3 of 3 runs (127, 126, 128) | same (L146) | yes | no | VO-J-162 |
| H1 hand-over | CLEARED-AT-HANDOVER | same (L153) | yes | no | VO-J-163 |
| H2 XSTOP | RESTORES-SETDACS | same (L159) | yes | no | VO-J-163 |
| H3 stopped cog | R2-LOW (an undriven pad not excluded) | same (L164) | yes | no | VO-J-163 |

**VOID list for this run: none.** TS and TD, which the earlier program could not decide because its finder stand-in failed its legs, are decided here because the new finder legs held (section 3, T). The earlier run's VOID status is not a property of this run.

## 2. CAP, the capture controls (L44-L50)

Pre bits (1 pin b, 2 pin a, 4 pin c, 8 INA bit), three runs equal on every row (script decode):

| Route | Low | High | Decode |
|---|---|---|---|
| Y (P7 Adj Logic reads P6's pad) | 8 | 15 | low: only the INA bit; high: b, a, c all 1 |
| OWN (P8 TESTP and TESTB INA) | 0 | 15 | the INA bit is P8's own pad here: 0 low, 1 high |
| O (P11, P10 own, P9 A +1 on P10) | 8 | 15 | all three follow P10 |
| T (P5 Adj Logic reads P4's DAC) | 8 | 13 | b and c (both P5) read 1 at `$FF`; a (P4, a DAC pin) reads 0 with the ADC off |
| H (P9 Adj Logic reads P8's DAC) | 8 | 13 | the same |

Each route reads its pin low then high: held. **Unregistered observation (the INA bit):** the `8` on every row that does not read P8 is bit 15 of INA, P15 (the unused-bit default, `NO_BIT`), a pin BV-13 never drives or configures and no gate reads. It read 1 in all 24 such row-reads (8 rows x 3 runs), at both levels. Cause not investigated. N = 1.
Selector note: CAP-O's P9 has A = +1 with DIR low (the rows pass `O_ADIR | O_BDIR`, no `O_CDIR`) and reads P10's pad at both levels, and CAP-Y's P7 and CAP-T's P5 in Adj Logic at DIR low read their neighbours: relative and Adj selectors deliver at DIR low on these pins. That is a by-product of held controls, not a test of any selector rule.

## 3. Per arm

### T, g1 pad_input_thresholds (L51-L73): P4 DAC swept 0..255..0, 2,000 clocks per step, 16 reads per step, P5 reads P4's pad through its ADJ input

**Rows (script; every sum equals `16 x (512 - U - Dn)` exactly, all 9 rows, all 3 runs identical, band 0/0, one crossing per half):**

| Row | U | Dn | ends (0 code up, 255 up, 255 down, 0 down) | sum | line |
|---|---|---|---|---|---|
| TL Adj Logic | 121.00 | 121.00 | 0/16/16/0 | 4320 | L52 |
| TF0 DAC $00, Adj > $80 | 256.00 | 256.00 | 0/0/0/0 | 0 | L53 |
| TF1 DAC $FF, Adj > $80 | 0.00 | 0.00 | 16/16/16/16 | 8192 | L54 |
| SN P5 A = +1, P6 OUT, K $80 | 128.00 | 128.00 | 0/16/16/0 | 4096 | L55 |
| SNP P5 A = +1, P6 OUT, K $A0 / $60 | 160.00 | 96.00 | 0/16/16/0 | 4096 | L56 |
| TS Adj Schmitt | 161.00 | 86.00 | 0/16/16/0 | 4240 | L57 |
| TD Adj > $40 | 64.00 | 64.00 | 0/16/16/0 | 6144 | L58 |
| TD Adj > $80 | 128.00 | 128.00 | 0/16/16/0 | 4096 | L59 |
| TD Adj > $C0 | 192.00 | 192.00 | 0/16/16/0 | 2048 | L60 |

How U and Dn are made (S:1172-1229): the rising half's summed counts give `U = 256 x 16 - sum`, so U is the first code that reads high on the way up; likewise Dn is the lowest code that still reads high on the way down. A trip lies between the code that reads 0 and the next. Because every step reads all-0 or all-16 (band 0/0), the `.00` digits are not sub-code information: the resolution is one DAC code.

**The finder, which voided the earlier program's TS and TD, now passes.** The finder is a digital stand-in: P6, a plain output at DIR high, has its OUT set each step to `code >= K` (by the same `OUTNC` the sweep uses), and P5, in Pin Logic with A = +1 and DIR low, reads P6's pad. + leg SNP (K up $A0, down $60): U = 160 = `$A0` and Dn = 96 = `$60` exactly in all 3 runs, inside (ends 0/16/16/0) (L56, L62). - leg SN (K $80): U = Dn = 128 = `$80` exactly in all 3 runs, inside (L55, L63). So the reducer, the stepping, the step timing and the up/down halves read a known digital threshold and a known hysteresis (H 64) to the code. The finder does not test the Adj analog route; it tests everything around it.
Other gates: bracket TL held (L61): 0/16/16/0 in all runs; CAP-T; words. TD + leg TF1 reads 16 of 16 at all 512 steps in all runs and - leg TF0 reads 0 at all 512 steps (L64, L65; sums 8192 and 0, ends 0/0/0/0 and 16/16/16/16). TS's own rails: Adj Schmitt reads 0 at code 0 and 16 at code 255 in both halves (L66; TS ends 0/16/16/0). All held.

**TS, re-derived (S:1693-1719):** H = U - Dn = 161 - 86 = 75.00 codes in each of 3 runs; band steps 0 + 0 (at most 2); each half inside; H >= 2 in every run. **HYSTERESIS; agrees (L67).**
**TD, re-derived (S:1724-1762):** no half outside the sweep (ends 0/16/16/0 at each D); rising bands 0 + 0 + 0 <= 2; U - D = 0.00 at $40, $80 and $C0, and Dn - D = 0.00, in each of 3 runs; spread 0 <= 2 codes. **OFFSET-CONSTANT; agrees (L68).** The H(D) sub-readings are 0.00 at all three D (L69-L71).
**TL, sub-reading (L72):** U = Dn = 121 = 474 per-mille of 255, inside the DS:2163 band (codes 77..178), in each run.

**Reference frame, mandatory for this arm.** Every quantity is a DAC code (code c is nominally c / 255 of VIO, L73: "codes, not volts"). There is no GIO or VIO reading and no ADC read of the swept pad in this program, so nothing here is placed against a calibrated rail.
- U, Dn of Schmitt: both on the same sweep, so H = U - Dn cancels a common DAC offset and scales only with DAC gain; a gain error would have to exceed 97 % to bring 75 codes under 2.
- TD's U - D = Dn - D = 0 at three levels is the run's own in-sweep control for the sweep itself: the same DAC, steps, reads and reducer give no apparent hysteresis and no offset on a plain comparator. A settling lag in the 2,000-clock step would move U up and Dn down by the same amount; TD shows neither moves by a code, so a lag does not produce TS's 75.
- TD's null is "within one code", not "exactly zero": a trip at D means the comparator reads 0 at DAC code D - 1 and 1 at D. The scale offset between the DAC code and the comparator level D is therefore in (-1, 0] code at each of the three levels (<= 0.4 % of VIO).
- Alternative frames recomputed (post hoc, gating nothing): TS in per-mille of 255: U 631, Dn 337; of 256: U 629, Dn 336; TD $80 against a raw midpoint of 127.5 would read +0.5, below the 2-code class boundary. The classes do not change with the frame.
- Observation, not a result: the Schmitt window brackets Adj Logic's single trip (86 < 121 < 161).
Alternatives not excluded: the finder verifies the reducer on a digital route, so a fault confined to the Adj Schmitt analog path that still reads 0 at code 0 and 16 at 255 is not excluded by it; rails and TD's null are what constrain that.

### Y, g1 pad_input_delays (L74-L85): DRVH P6 at frame 0, TESTP P7 reads P6's pad through ADJ
Raw (script, f 2..27, 25 samples each, monotone 0..1, exact): w0 Adj Logic knee f 9 (f 8 reads 0); w1 Adj Logic + P_SYNC_IO knee f 9; w2 Adj Schmitt knee f 9; w3 Adj > $80 knee f 12 (f 11 reads 0). Legs (L79): f 200 reads 1 on w0..w3 in all 3 runs; DRVL f 27 reads 0 on all. + leg, - leg held (L80, L81); stamps paths 2 (L82); control held (L83). w1 less w0 = 0: **SAME-KNEE (f 9 and f 9); agrees (L84).** Sub-readings (L85): Adj Schmitt less Adj Logic 0; Adj > $80 less Adj Logic 3.
Alternatives: (i) the bit may not have taken: `words_ok` shows the composed word equals the hand-decoded word, but no row shows P7 was clocked, only that the knee did not move; "same knee" means no 1-clock shift on this pair at 200 MHz, not "P_SYNC_IO does nothing". (ii) The 3-clock later knee of Adj > $80 mixes the comparator's own latency with the pad edge reaching a higher threshold (128 against 121 codes) later; not separated. Reference frame: knees in clocks from DRVH's start to TESTP's start (f), sampled at one clock; P7's Adj Logic knee 9 equals P8's own-pad TESTP knee 9 (arm R) and P10's (O3), so the ADJ route adds no clock over an own-pad read at this resolution.

### R and S, g2 23 and g5 8 (L86-L104): DRVH P8 at frame 0, read by TESTP and TESTB INA, without and with P_SYNC_IO
Raw (script): w0 TESTP knee f 9; w1 INA knee f 10; w2 TESTP + P_SYNC_IO knee f 10; w3 INA + P_SYNC_IO knee f 11; each f before reads 0 (exact), monotone. Legs: f 200 reads 1 on w0..w3, DRVL f 27 reads 0 (L91). R + leg, - leg, control held (L93-L95); S + leg, - leg, control held (L97-L99); stamps paths 4 and 2 (L92, L96).
**R: TESTP KNEE at f 9; TESTB INA KNEE at f 10; INA less TESTP = 1; agrees (L100-L102).** **S: TESTP with P_SYNC_IO less without = +1: LATER-KNEE by 1 (f 9, f 10); INA with less without = +1 (L104); agrees (L103).**
Alternatives: R's knee is "DRVH to first visible high through this read route", not the pad's own propagation; both reads share the same output delay, so the INA less TESTP difference is the read-side figure. S: one pin drives and reads, so the +1 is the sum of any output-side and input-side clocking and cannot be placed. Arm Y (an input-side change on a neighbour) read 0 and arm S (output and input on one pin) read +1: the two are different pins and routes, and the data do not say which side carries S's shift. Reference frame: f is clocks from DRVH's start to the read's start at one-clock resolution; the first high differs by route (TESTP 9, INA 10) by the read-side constant.

### O, g1 other_output (L105-L119): P11 TT %10 (OTHER drives it), P10 even below it, P9 (A +1) reads P10's pad
Bits: 1 P11, 2 P10 (its pad if plain, its IN if smart), 4 P9 = P10's pad, 8 the INA default bit (P15). Pre = post on every row, 3 runs equal (L106, L107; script).
O1 (P10 a plain pin, DIR high): inv0 OUT0 `9` (P11 1, P10 0, P9 0); inv0 OUT1 `14` (P11 0, P10 1, P9 1); inv1 OUT1 `8` (P11 0, P10 0, P9 0); inv1 OUT0 `15` (P11 1, P10 1, P9 1); - leg `8` (P11 0). Legs: + leg inv 0: OUT 0 gives P11 1 and OUT 1 gives P11 0 (L110); - leg: P11 TT %00 reads 0 (L111); control: CAP-O, and P9 reads P10's pad as OUT, inverted by P_INVERT_OUTPUT, on every O1 row (L112). Re-derivation (S:2158-2169): P11 on the inverted OUT 1 row = 0 and on the inverted OUT 0 row = 1; if P11 followed the inverted pad it would read the opposite on both rows (P10's pad is 0 with OUT 1 and 1 with OUT 0). **FROM-OUT; agrees (L113).**
O2 (P10 smart, TT %01 transition mode): reset OUT1 `9` and reset OUT0 `9` (P11 1, P10's IN 0, P9 0); smart-high OUT0 `14` and OUT1 `14` (P11 0, IN 1, P9 1); - leg `8`. Legs: + leg reset OUT 0 gives P11 1 and smart-high OUT 1 gives P11 0 (L114); - leg P11 TT %00 reads 0 (L115); control: P9 reads P10's pad and P10's IN reads 0 on the reset rows, 1 on the smart-high rows, pre and post (L116). Re-derivation (S:2180-2191): P11 on the reset OUT 1 row = 1 and on the smart-high OUT 0 row = 0, so P11 is NOT of P10's smart output (or pad), not NOT of its OUT bit (which would read 0 and 1). **FROM-SMART-OUTPUT; agrees (L117).**
O3 (L108, L109, L119): P10 rises at f 9 and P11 falls at f 9 (both exact, monotone): difference 0, printed only.
Alternatives: O1's P10 has DIR high on every row and O2's reset rows have DIR low in a smart mode, so the O1 and O2 conditions differ in DIR as well as in mode; each is decided in its registered form but together they are not a clean test of OUT bit against smart output at one DIR. O2 cannot separate P10's smart output from its pad (with the output enabled they are the same level). The reset rows show P10's pad at 0 although P10 is undriven there (an observation, not a test of a floating pad). Reference frame: P11 against the bits P10's own state gives in the same rows; no clock reference except O3's f.

### D1, g3 20 (L120-L140): P4 smart DAC (TT %00, OUT low, ADC off), DIRH at frame 0, TESTP P4's IN at f = P - 8 .. P + 16
Raw (script): first IN high at f 21, 29, 45 for P 16, 24, 40 in %00001 (L121-L123) and in %00010 (L124-L126); at f 261, 517 for P 256, 512 in %00011 (L127, L128); each f before reads 0 (consecutive f), each sweep monotone 0..1, windows exactly P - 8 .. P + 16. f - P = 5 in all eight configurations. Legs: f 2P + 40 reads 1 in every configuration in all 3 runs, and held in reset reads 0 (L129); control: stamps paths 1, IN read 0 in reset before every row (L130, L131). + and - legs held for each mode (L132-L139). **TRACKS-PERIOD, knee f - P = 5, for %00001, %00010 and %00011; agrees (L134, L137, L140).**
Reference frame: f is clocks from DIRH's start to TESTP's start, so IN first reads high 5 clocks after the nominal period end, for P = 16 .. 512. A constant 5 over a factor of 32 in P excludes a delay proportional to P; it does not separate the DIRH-to-counter-start delay from the IN-to-TESTP read delay (TESTP is a 2-clock read, SD:2005), nor say whether the counter starts at DIRH or earlier. ADC off in all rows (TT %00, OUT low).

### D2, g3 20 (L141-L146): P4 %00010 TT %01, X 256, Y `$8080`; DIRH, IN, AKPIN, IN, RQPIN z1a, z1b 24 clocks later, IN, DIRL, IN, IN about 206 clocks after DIRL, RQPIN z2, RDPIN z3
Raw (L142): OUT high: flags 15/15/15, z1a 127/126/128, z1b 127/126/128, z2 127/126/128, z3 127/126/128 (each with `*`: the three runs differ); OUT low: flags 15/15/15, z1b, z2, z3 0/0/0. Flag decode: bits 1 and 2 (both rises seen) set; bit 4 (IN just before DIRL) = 1; bit 8 (IN right after DIRL) = 1; bit 16 (IN just before z2) = 0 in every run. Legs: + leg: both IN rises arrive and z1b is in 1..255 in every run (L143); - leg: OUT low (ADC off), both rises arrive and z1b = 0 (L144). Control: IN 0 in reset before DIRH, IN 1 before DIRL and 0 just before z2, words (L145).
Re-derivation (S:2355-2377): per run z2 = z3 = z1b in all three runs: (127, 127, 127), (126, 126, 126), (128, 128, 128). **KEPT; agrees (L146).** The `*` marks run-to-run variation of an ADC count by up to 2 (126..128), which the verdict does not use (it compares within a run).
Reference frame: counts out of the window X = 256 (127/256 = 0.496, 126/256 = 0.492, 128/256 = 0.500); no GIO or VIO calibration exists in this program, so the counts are not placed against the run's own rails and are not claimed as a level. The verdict is an equality of three reads of one sample sequence and does not depend on the frame. **Unregistered:** 126..128 is below the ledger's 129..133 for OUT high at TT %01 (`P2-EMPIRICAL-FINDINGS.md:3409`, another pin and day, a different run of the DAC mode); the program does not gate on it.
Alternatives: equal counts would also come from a pin that kept converting a steady level; the control that IN reads 0 just before z2 (IN low after DIRL, SD:3946) is what separates "in reset" from "still running", and it held. z2 and z3 were read about 206 clocks after DIRL, inside X = 256; a longer wait was not run. Bit 8 shows IN still reads 1 right after DIRL and 0 about 206 clocks later (the control checks bits 4 and 16 only).

### H, g3 23 (L147-L165)
**H1 (L148-L153), P10 streamer pin, XINIT A then XCONT B.** Per run (mid A / mid B / after B): HA 1/1/1, 0/0/0, 0/0/0; HNA (pins off) 0/0/0 ... all 0; HB 1/1/1, 1/1/1, 0/0/0; XCONT stamp less XINIT stamp 10/10/10. + leg (HA mid A reads 1) held; - leg (HNA mid A and mid B read 0) held; control (HB mid B reads 1, every after-B read 0, XCONT back within 100 clocks, P10 low before and after, CAP-O, stamps paths 1) held. HA mid B = 0 in every run while HB (the same hand-over with pins enabled) mid B = 1: **CLEARED-AT-HANDOVER; agrees (L153).** Limit: B's window starts where A's ends, so "cleared at the hand-over" and "cleared at A's end" are the same instant; the registered meaning is "pins read low during a no-pin command that follows a pin command".
**H2 (L154-L159), P8 cog DAC read by P9 (Adj Logic).** Per run (at sd / mid / post): HX1 8/8/8, 1/1/1, 0/0/0 (SETDACS 0, stream high); HX2 24/24/24, 0/0/0, 1/1/1 (SETDACS `$FF`, stream low; sd bit is 16, so 24 = 8 + 16 reads P8 high); HXN (dddd %0000) 8, 0, 0; HXE (no XSTOP) 8, 1, 0. + leg: HX1 mid 1, HX2 mid 0 and HXE post 0 held; - leg HXN mid 0 held; control: HX1 reads 0 and HX2 reads 1 at sd before XINIT (bracket), HXE mid 1, CAP-H, stamps held. HX1 post 0 and HX2 post 1: the pad returned to the SETDACS level, not the streamer's last value (which would be HX1 post 1, HX2 post 0): **RESTORES-SETDACS; agrees (L159).**
**H3 (L160-L165), a stopped cog's DAC channel.** Stop row (per run r0 / r1 / r2 / COGCHK): 0 1 0 0 in all 3 runs; no-stop row: 0 1 1 -1 in all 3 runs. + leg: r0 0 and r1 1 on both rows, every run (L161); - leg: the no-stop row's r2 reads 1 (L162); control: COGCHK reads the engine stopped before the stop row's r2 and running at the no-stop row's r2; every handshake answered; CAP-H (L163). The stop row's r2 reads 0 after the stop, in 3 of 3 runs; r3 50 ms later 0 in 3 of 3 (L165, gates nothing). **R2-LOW; agrees (L164).** Limit as registered: an undriven pad is not excluded, so no level is claimed for the channel after the stop.

## 4. Reference frames, per arm (what each quantity is normalized against)

| Arm | Quantity | Against | Could the reference alone produce the verdict? |
|---|---|---|---|
| T TL | U = Dn | the DAC code scale (VIO / 255 nominal); the DS:2163 band 77..178 | no: sub-reading only; 121 is 6.5 codes below the nominal 127.5 |
| T TS | U, Dn, H | the same scale; H a difference on one sweep; TD's U - D = 0 as the in-run null | no: H = 75 is 37 times the class boundary; settling lag is excluded by TD |
| T TD | U - D | D, the comparator's own level; P4 and P5 are in the same group of four pins; finder SN and SNP exact | no: a one-code resolution null, constant at three levels |
| Y, R, S, O3 | knee f | one-clock steps from DRVH's start to the read's start; P7's Adj Logic knee equals P8's own TESTP knee | the frame is the quantity; differences between rows share it |
| O1, O2 | P11's bit | P10's OUT, pad and IN bits read in the same rows | no |
| D1 | f - P | P from 16 to 512 | no (constant over a factor of 32) |
| D2 | z1b, z2, z3 | each other, per run; counts of X = 256 | no: not placed against rails, not needed |
| H | pad reads | HB, HNA, HXN, HXE and the sd bracket in the same rows | no |

## 5. Observations outside the registered classes (recorded, not fitted)
1. P15, never driven or configured here, read 1 in every row-read that uses it as the unused-bit default (section 2).
2. TS's window (86..161) brackets Adj Logic's trip (121); TD's trips equal D at three levels.
3. D2's counts 126..128 are below the ledger's 129..133 for OUT high at TT %01, on a different pin and day; D2 bit 8 (IN right after DIRL) reads 1.
4. Adj > $80's knee is 3 clocks after Adj Logic's (Y), not separated into comparator latency and edge crossing.
5. O2's P10 pad reads 0 on the reset rows although undriven.

## 6. VO rows
VO-J-157 (T), -158 (Y), -159 (S), -160 (R), -161 (O1, O2), -162 (D1, D2), -163 (H) all stay OPEN until acceptance. **Their bench cells still name the old pins** (`VERIFICATION-OPPORTUNITIES.md:210-216`: "P40 to P47", "P42 and P43", "P44", "P46 and P47", and VO-J-160 names TESTB INB, now INA); the program uses P4..P11 and INA, so the cells are stale (the arbiter's to change). VO-J-157's family question (where Adj Schmitt and Adj > D trip, is there hysteresis) is answered here for the Adj route only; the Pin-input family is VO-J-173.

## 7. EF candidates (one line each, true strength; nothing drafted or filed; each needs the arbiter's overlap check against EF-221, EF-247, EF-054, EF-055, EF-105, EF-071)
1. **T, Adj Schmitt (VO-J-157):** P5's ADJ input in Adj Schmitt reading P4's DAC pad swept 0 to 255 to 0 (2,000 clocks per step, 16 reads) tripped up at code 161 and down at code 86 (H 75 codes, 29 % of 255), no noise band, in 3 runs; in DAC codes, not volts; one board.
2. **T, Adj > D (VO-J-157):** the same route in Adj > D tripped at the DAC code equal to D, up and down, at D = $40, $80, $C0 (spread 0, 3 runs); to one code; Adj Logic tripped at 121 in both directions.
3. **Y (VO-J-158):** with P6 driven by DRVH and P7 reading it through its ADJ input in Adj Logic, P_SYNC_IO on P7 did not move the first-high knee (f 9 with and without, exact, 3 runs); Adj Schmitt f 9, Adj > $80 f 12; one pin pair, 200 MHz, N = 1.
4. **R (VO-J-160):** after DRVH on P8 (nothing attached), TESTP first reads the pin high at f = 9 clocks from DRVH's start and TESTB INA at f = 10 (exact, 3 runs); INA one clock after TESTP.
5. **S (VO-J-159):** P_SYNC_IO on a pin that drives and reads itself moved TESTP's first-high knee from f 9 to f 10 and INA's from 10 to 11 (one pin; the sum of output and input clocking).
6. **O1 (VO-J-161):** with P10 a plain pin (DIR high) and P_INVERT_OUTPUT set, the odd pin P11 with TT %10 read NOT of P10's OUT bit (0 with OUT 1 and the pad low; 1 with OUT 0 and the pad high), not NOT of the inverted pad.
7. **O2 (VO-J-161):** with P10 in transition mode with TT %01, P11 read 1 with P10's smart output low and OUT 1, and 0 with it high and OUT 0: it followed P10's smart output (or its pad), not its OUT bit; output and pad not separated.
8. **D1 (VO-J-162):** in DAC modes %00001, %00010 and %00011 (TT %00, OUT low, ADC off) IN first reads high 5 clocks (TESTP at f) after the period's nominal end after DIRH, at every period tested (16, 24, 40; 256, 512), exact.
9. **D2 (VO-J-162):** at %00010 with TT %01, OUT high, X 256, Y `$8080`, the RQPIN and RDPIN values read about 206 clocks after DIRL (IN low) equalled the value read before DIRL in each of 3 runs (127, 126, 128 of 256).
10. **H1 (VO-J-163):** P10 read high during a pin-enabled streamer command and low during the buffered no-pin command that followed it (3 runs), and high in the same window when that command also enabled pins.
11. **H2 (VO-J-163):** XSTOP returned the DAC0 channel to the SETDACS level both ways: HX1 (SETDACS 0, stream high) read low and HX2 (SETDACS `$FF`, stream low) read high after XSTOP; the XSTOP-less ending read low.
12. **H3 (VO-J-163):** after the cog that wrote SETDACS `$FF` stopped, the pad of a DAC pin (TT %01, that cog's id) read low in 3 runs and 50 ms later; an undriven pad is not excluded, so no level is claimed for the channel.

## 8. Not sure, or not checked
- The DAC-code scale (code c = c / 255 of VIO) is the program's nominal; DAC linearity and offset are unstated; no volts are claimed anywhere.
- That P4 and P5 share one VIO and GIO group is from pin numbering (groups of four), not read from the log.
- The unprinted control conjuncts (`pp_all` pre and post bits per row) are re-derived only where the log prints the bits (CAP, O, H2); elsewhere I rely on the printed `held`, and each dependent verdict would fail closed.
- I did not rebuild the binary (size and mtime only), did not read the engine instruction by instruction, and did not check the ARM TABLE line cites beyond those used above.
- Whether `OUTNC` and A = +1 deliver at DIR low on pins other than P5/P6 is not tested; the finder passing shows it on P5/P6 only.

## 9. Scripts
`/tmp/claude-1000/s/525132025012/scratchpad/r2e/bv13_rerun2.py` (`python3 -I bv13_rerun2.py <log>`): integrity (title, closing, END, `[CUT]`, marks, stamps lines), CAP bit decode, every arm T row with the `16 x (512 - U - Dn)` check, the finder legs, TS and TD classes and H(D), every f-sweep knee with exactness and monotonicity, O1 and O2 re-derivation, D1's f - P, D2's per-run test and flag decode, the H lines. No comparison with the earlier BV-13 run was made by any script.
