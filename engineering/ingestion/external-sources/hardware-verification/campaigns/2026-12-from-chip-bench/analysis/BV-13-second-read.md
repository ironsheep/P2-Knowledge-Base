# BV-13 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160422.log` (L = log line), program `tests/test-bv-13-pad-and-dac-no-wire.spin2`
(S = program line). Bare board, P40 .. P47, nothing attached, no wires, Rev C, N = 1. Written without opening any
first-analysis file (`BV-13.md` did not exist when I started). The log prints every sweep row in full, so the
classes were recomputed by hand against the program's code (`arm_t` S:1590, `knee_pair` S:1781, `arm_y` S:1871,
`arm_d2` S:2277; the others from their printed legs).

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line L163 | `--- end of report: 142 lines above ---`, whole |
| Report lines from the `=== BV-13` title (L21) to L162 | 142, all `Cog0`, no gap. N matches |
| End marker | `=== END ===` L164; the `finish()` gap L163 to L164 is 96 ms (24.759 to 24.855): the program's waits ran at the programmed time in this run, unlike BV-08 and BV-12 |
| `WORDS` L42-L43 | read by hand against the decoded layout: `$0004_0000` Adj Logic, `$0005_0000` + P_SYNC_IO (bit 16), `$000A_0000` Adj Schmitt, `$0014_0000` DAC, `$0014_0002/4/6` DAC modes %00001/%00010/%00011 (SSSSS << 1), `$0014_0044` = %00010 with TT %01 (bit 6), `$0000_004A` transition, `$4000_0000` A = OUT bit, `$1000_0000` A = +1; the line prints `equal to the hand-decoded words: yes` |
| Disagreement marks | `*` only on D2's z values (section 5), where run-to-run variation is expected and is handled by comparing within a run |

LOG TAIL LOST does not apply.

## 1. Capture controls (CAP)

L45-L50: pre bits (1 = P a, 2 = P b, 4 = P c, 8 = INB; each triple = three runs) Y low 8/8/8, high 15/15/15 (all four bits 1); OWN 0/0/0, 15/15/15; O 8/8/8, 15/15/15; T 8/8/8,
13/13/13; H 8/8/8, 13/13/13. Low reads have every plain pad bit 0 and high have them 1, in every run, before and after. CAP-Y, OWN, O, T, H held as printed. One oddity: bit 8 (INB, per the program's legend "1 pin b, 2 pin a, 4 pin c, 8 INB") is 1 at the LOW level of
the Y, O, T and H rows (8) and 0 at the low level of OWN (0), while all rows read 1 at high (OWN 15, Y 15, O 15; T and H 13 = 8+4+1, bits 1 and 2 low as those two routes drive only one plain pin).
The checks the program makes (S:1534-1580) are on the other bits; I could not tell from the log what bit 8 reads in the rows where it is 1 at low, and I did not rely on it.

## 2. Arm T (g1 thresholds): TS, TD

Rows (L52-L60), U (rising trip), Dn (falling trip), ends = reads at code 0 and 255 up and down (16 reads), sum = total reads high of 512 steps x 16:

| Row | U | Dn | ends | sum | check |
|---|---|---|---|---|---|
| TL Adj Logic | 121 | 121 | 0/16/16/0 | 4320 | codes 121..255 up = 135 x 16 = 2160, the same down: 4320 |
| TF0 | 256 | 256 | 0/0/0/0 | 0 | 0 at all 512 steps |
| TF1 | 0 | 0 | 16/16/16/16 | 8192 | 512 x 16 |
| **TN** | 256 | 256 | 0/0/0/0 | 0 | **finder - leg reads nothing** |
| **TNP** | 256 | 256 | 0/0/0/0 | 0 | **finder + leg reads nothing** |
| TS Adj Schmitt | 160 | 87 | 0/16/16/0 | 4240 | up: codes 160..255 = 96 x 16 = 1536; down: codes 87..255 = 169 x 16 = 2704; 4240 |
| TD $40 | 64 | 64 | 0/16/16/0 | 6144 | 192 x 16 x 2 |
| TD $80 | 128 | 128 | 0/16/16/0 | 4096 | 128 x 16 x 2 |
| TD $C0 | 192 | 192 | 0/16/16/0 | 2048 | 64 x 16 x 2 |

Three runs identical in every row. The bracket (TL ends 0/16/16/0), TD + leg (TF1: 8192) and TD - leg (TF0: 0), and the TS rails all hold from the values.
The finder legs TNP (needs U $A0, Dn $60) and TN (needs U = Dn = $80) read all zero (sum 0, U = Dn = 256, the "no trip in the sweep" value): both FAILED (L62, L63).
S:1655 and S:1686 require both finder legs for TS and TD, so **TS: NO VERDICT, TD: NO VERDICT. Reproduced** (L67, L68).

**This is the same failure as BV-15's TH arm** (finder legs TNP and TN, the digital stand-in, all zero over 512 steps in every run): a second program carries the same
stand-in (`W_OB`, S:1624-1625, A = OUT bit with the engine writing OUT each step) and it fails the same way, so the defect is in the stand-in construct, not in the pin
under test or this board's wiring. VOID for TS and TD, as the program says.

Sub-readings the program prints without gating (no support: the finder that would show the reader can resolve a known hysteresis failed): TS U 160, Dn 87 (H = 73 codes); TD
U = Dn = D exactly at $40, $80 and $C0; TL U = Dn = 121 = 474 per mille of VIO, inside DS:2163's 30 % to 70 % band (codes 77 .. 178 of 255: 0.3 x 255 = 76.5, 0.7 x 255 = 178.5;
121 x 1000 / 255 = 474.5, printed 474, truncated).

## 3. Arm Y (g1 delays): P_SYNC_IO on the ADJ input

Knee = first f reading 1 (L72-L75): w0 Adj Logic: f 9 (f 8 reads 0); w1 + P_SYNC_IO: f 9 (f 8 reads 0); w2 Adj Schmitt f 9; w3 Adj > $80 f 12 (11 reads 0). Both w0 and
w1 are exact knees (k >= 2), so `knee_pair` -> SAME-KNEE (S:1798). Legs: f 200 reads 1 in all three runs for w0 and w1 (L76), DRVL at f 27 reads 0 (L76);
controls (CAP-Y, stamps over the sweeps, P43 and P42 read 0 before every row) held. **Reproduced** (L81: SAME-KNEE, knees f 9 and f 9); sub-reading Schmitt less Logic = 0, Adj > $80
less Logic = 3 (L82), reproduced. The twin / release-twin steps (the program's gate for an exact knee) are not printed; the verdict line was not INCONCLUSIVE, so the program found
them as required: I could not re-derive them (NOT CHECKED).

Reading note: on a plain own-pad read-back (arm S, next) P_SYNC_IO adds one clock; on the ADJ input it adds none. Consistent with the arm S legs; not a contradiction.

## 4. Arms R and S (read-back of an own pad): P44

R TESTP: f 9 first high, f 8 reads 0, exact. R TESTB INB: f 10 first high (f 9 reads 0), exact. Sub-reading INB less TESTP = 1 (reproduced). S: TESTP knee without
P_SYNC_IO f 9, with it f 10 -> LATER-KNEE by 1. Sub-reading INB with less without = f 11 - f 10 = 1. Legs and controls (f 200 reads 1; DRVL reads 0; CAP-OWN; stamps) held.
**Reproduced** (L97-L101). The R figure for TESTP (f 9) is the same as BV-10's pad knee (f 9, P13 own TESTP) and the Y knee: three programs agree on f 9.
The INB-minus-TESTP difference of 1 equals the instruction timing difference the program cites (three clocks against two), so it is an instruction effect, not a pad effect, as printed.

## 5. Arm O (g1 other_output), D1, D2, H

**O1.** Bits (L103): 1 = P47, 2 = P46, 4 = P45 (= P46's pad), plus the constant bit 8. inv0 OUT0 = 9 (P47 1), inv0 OUT1 = 14 (P47 0, P46 1, P45 1), inv1 OUT1 = 8 (P47 0, P46 0), inv1 OUT0 = 15 (P47 1,
P46 1, P45 1). P47 follows NOT OUT at both inversion settings (OUT0 -> 1, OUT1 -> 0), not NOT of P46's pad (with inversion the pad is the opposite and P47 would differ). - leg 8 (P47 reads 0). **FROM-OUT, reproduced.**
**O2.** reset OUT1 = 9, reset OUT0 = 9 (P47 1: P46 low), smart-high OUT0 = 14, OUT1 = 14 (P47 0: P46 high): P47 = NOT P46's smart output (or pad) irrespective of OUT; SH 1, SY0 0 =
FROM-SMART-OUTPUT, as printed. Reproduced. The program's text includes "(or P46's pad)": smart output and pad are not told apart (no inversion in O2).
Pre and post triples are equal (L103-L104). VOID: no.
**D1** (per mode: first IN high, f): P 16 f 21, P 24 f 29, P 40 f 45 (modes 1 and 2); P 256 f 261, P 512 f 517 (mode 3): f - P = 5 in all 8 rows; each sweep starts at P - 8 and has an adjacent predecessor reading 0.
Legs: f 2P+40 reads 1; held in reset reads 0. TRACKS-PERIOD, knee - P = 5 for all three modes. **Reproduced.** The 5 is a constant of the configuration (DIRH to the
TESTP read point of a smart pin's IN); it is not calibrated against the plain-pad knee (f 9), and the program does not claim it as a delay.
**D2** (Z after DIRL): flags 15 in every run (both IN rises arrive, IN 1 before DIRL, IN 1 right after, bit 16 clear: IN 0 just before z2); z1b = z2 = z3 = 129, 128, 129 in runs 1, 2, 3 (the `*` marks the run-to-run
variation); OUT low: z1b = z2 = z3 = 0. S:2327: z2 = z1b and z3 = z1b in every run -> KEPT. Legs: z1b in 1..255 (+), z1b = 0 with OUT low (-). **Reproduced.** Note that Z is equal to z1a and z1b too (z1a = z1b in each run),
so Z changes only at IN events; equality after DIRL therefore says DIRL did not clear Z (nothing else could have changed it). VOID: no.
**H1:** HA mid A 1, mid B 0, after B 0; HB mid A 1, mid B 1, after B 0; HNA 0/0/0: CLEARED-AT-HANDOVER from HA's mid B = 0 with HB's mid B = 1 as the + leg and HNA's zeros as the - leg. Reproduced.
**H2:** HX1 sd 8 (bit 16 clear), mid 1, post 0; HX2 sd 24 (bit 16 set), mid 0, post 1; HXN mid 0; HXE mid 1, post 0: XSTOP restores the SETDACS level (post = sd level in both). RESTORES-SETDACS reproduced.
**H3:** stop row r0/r1/r2/COGCHK = 0/1/0/0; no-stop row 0/1/1/-1: R2-LOW in all three runs; r2 on the no-stop row reads 1; r3 (50 ms later) 0. The program says an undriven pad is not excluded; I agree: R2-LOW is
"reads low", which a driven-low and an undriven pad both give.

## 6. Reference frames

- Analog values are in DAC codes of P40's own DAC, "N = 1, Rev C, codes, not volts" (L70). The sweep compares P40's DAC code against a threshold on another pin: a code-to-code comparison, so there is no external
  gain or midpoint to get wrong. TL's per-mille figure (474) is `code / 255`, nominal, tested only against a 30 to 70 % band; 255 steps against a 256-level DAC changes the figure by 0.4 %, well inside the band's margin.
  BV-15 DO measured the DAC at $80 against the run's own ADC and read 50.2 % of the ADC's span, so the nominal scale is not contradicted at midscale. **No concern**; TD's `U - D` is exact zero and is not reported as a gain-dependent figure.
- Timing knees: every knee is read in one frame (DRVH or DIRH at frame 0, TESTP at f). Y and S compare two sweeps taken in the same frame (same instruction), so their differences are not frame-shifted. R's TESTP-to-INB difference
  is an instruction-length difference. D1's constant 5 compares a smart pin's IN to its own period and is not a delay claim.
- The D2 and H readings are equalities and levels, not times.

## 7. Summary table

| Arm | My verdict | Printed reproduced | VOID | Reference-frame concern |
|---|---|---|---|---|
| CAP (Y, OWN, O, T, H) | held | yes | no | no |
| TS Adj Schmitt | NO VERDICT (finder legs TNP, TN FAILED) | yes | **yes** | no |
| TD Adj > D | NO VERDICT (same) | yes | **yes** | no |
| TL bracket / TF0 / TF1 / TS control | held | yes | no | no |
| Y P_SYNC_IO on ADJ | SAME-KNEE (f 9, f 9) | yes | no | no |
| R TESTP | KNEE f 9 | yes | no | no |
| R INB | KNEE f 10 | yes | no | no |
| S P_SYNC_IO on a plain pad read | LATER-KNEE by 1 | yes | no | no |
| O1 | FROM-OUT | yes | no | no |
| O2 | FROM-SMART-OUTPUT (or P46's pad) | yes | no | no |
| D1 %00001 | TRACKS-PERIOD (5) | yes | no | no |
| D1 %00010 | TRACKS-PERIOD (5) | yes | no | no |
| D1 %00011 | TRACKS-PERIOD (5) | yes | no | no |
| D2 | KEPT | yes | no | no |
| H1 | CLEARED-AT-HANDOVER | yes | no | no |
| H2 | RESTORES-SETDACS | yes | no | no |
| H3 | R2-LOW (undriven pad not excluded) | yes | no | no |

VOID list: TS and TD. Cause: the digital stand-in finder legs TNP and TN read all zero over 512 steps in every run (the same defect as BV-15 TH), so the finder that would show the reader can resolve a known hysteresis
is not demonstrated. Points I could not reproduce: none from the printed values.

## NOT CHECKED

- The twin / release-twin step gates of the knees (not printed); the INB bit 8 meaning in CAP's pre-bit triples (section 1).
- The cause of the stand-in failure (a rig defect, already open from BV-15).
- The binary hash and the build.
