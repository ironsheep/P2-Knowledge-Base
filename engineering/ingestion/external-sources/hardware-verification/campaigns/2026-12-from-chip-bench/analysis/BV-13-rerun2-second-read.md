# BV-13 re-run 2 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-181450.log` (L = log file line), program `tests/test-bv-13-pad-and-dac-no-wire.spin2` at
HEAD f47e9e69 (S = program line; `tests/` clean, file's last commit 17:50, run 18:14). Pins P4..P11, nothing attached, no wires,
N = 1 board, Rev C. **The earlier run (P40..P47) is void by rule, so every arm below is read from this log alone, nothing
carried over.** Second reader: every verdict re-derived from the raw log lines with the program's own gates (CAP S:1569-1612,
T S:1625-1781, `sw_an` S:1172-1229, `bin_scan` S:1018-1063, Y S:1906-1965, R/S S:1991-2075, O S:2080-2196, D1 S:2217-2307,
D2 S:2312-2377, H S:2462-2620, header S:16-405).

**Order kept.** Written without opening any `CF/analysis/BV-*-rerun2.md` (none existed when I listed the folder) or the older
`BV-13*.md` analysis files. Script: `/tmp/claude-1000/s/525132025012/scratchpad/r2f/bv13.py`; integrity in `integrity.py`.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line (L166) | `--- end of report: 145 lines above ---`, whole |
| Report lines from the `=== BV-13` title (L21) to the line before L166 | L21..L165 = 145, all `Cog0`, no foreign line |
| N against count | 145 = 145, matches |
| `[CUT]` | 0; longest line 302 characters against LINE_MAX |
| End marker / timestamps | `=== END ===` L167; monotone; no non-ASCII |
| `*` / `~` marks | none in any sweep, so no twin differs and no sweep row's runs differ; the only starred values are D2's z values (L142), which differ by run by design and are compared per run |
| Binary named | `build/test-bv-13-pad-and-dac-no-wire.bin` (L12, L19) |
| Words | L42-43: "equal to the hand-decoded words: yes" (includes the re-decoded streamer words $4094_0190 / $4014_0190 for pin 10) |
| Pins | every pin the program names is P4..P11 (P15 is read only through INA); P0..P3 and P16 up not touched (program, S:622-660 and the `PSPAN` use) |

LOG TAIL LOST does not apply. VOID: no.

---

## 1. CAP (capture routes)

L45: pre bits per route, low then high, 3 runs each: Y 8/8/8 and 15/15/15, OWN 0/0/0 and 15/15/15, O 8/8/8 and 15/15/15, T 8/8/8 and 13/13/13, H 8/8/8 and 13/13/13.
Masks the program checks: Y (P7 and P6 own) bits 1|2: low 0, high 3 yes; OWN bits 2|8: 0 then 10: yes (bit 8 is P8's INA read); O bits 1|2|4: 0, then 7: yes;
T and H bit 1 (P5 / P9 Adj Logic): 0 then 1 (13 & 1 = 1): yes. All five held (L46-50). Reproduced.

Note on bit 8 in the non-OWN rows: it is P15's INA bit (`NO_BIT` 15). It reads 1 in **every** non-OWN row, low and high, pre and post. No gate reads it (masks above exclude 8 for those routes), so
no verdict depends on it, but a pin with nothing attached reading a constant 1 is worth a line in the bench notes (the bench note says P0..P15 are free); I did not investigate (unexplained, recorded here).

---

## 2. Arm T, g1 pad thresholds (P4 DAC swept, P5 reads through ADJ)

Raw L52-60. For every row each of the 3 runs prints identical U, Dn, ends, band, cross and sum. `sum` re-derives from U and Dn: sum = (4096 - 16 U) + (4096 - 16 Dn) in all nine rows (my script), e.g. TS
(4096 - 2576) + (4096 - 1376) = 1520 + 2720 = 4240 (printed 4240).

| Row | U / Dn (codes) | ends | band | sum |
|---|---|---|---|---|
| TL Adj Logic | 121.00 / 121.00 | 0/16/16/0 | 0/0 | 4320 |
| TF0 (DAC $00, Adj > $80) | 256.00 / 256.00 | 0/0/0/0 | 0/0 | 0 |
| TF1 (DAC $FF) | 0.00 / 0.00 | 16/16/16/16 | 0/0 | 8192 |
| SN (finder, K $80) | 128.00 / 128.00 | 0/16/16/0 | 0/0 | 4096 |
| SNP (finder, K $A0 up / $60 down) | 160.00 / 96.00 | 0/16/16/0 | 0/0 | 4096 |
| TS Adj Schmitt | 161.00 / 86.00 | 0/16/16/0 | 0/0 | 4240 |
| TD Adj > $40 / $80 / $C0 | 64 / 64, 128 / 128, 192 / 192 | 0/16/16/0 each | 0/0 each | 6144, 4096, 2048 |

Legs and controls (S:1675-1689):
- Bracket (TL inside both halves, every run, CAP-T, words): held. TL's U = Dn = 121.00 (475 per mille; the program prints 474 by truncating 474.5) lies in the DS:2163 band (77..178).
- Finder + leg SNP: U $A0 = 160.00, Dn $60 = 96.00, ends inside, every run: held (H = 64 exactly). Finder - leg SN: U = Dn = 128.00 = $80: held (H = 0). **The re-run's replacement finder (P6 plain driver, P5 A = +1) resolves a known hysteresis and a known zero; the earlier VOID cause is gone.**
- TD + leg TF1: sum 8192 = 512 x 16: held. TD - leg TF0: sum 0: held. TS control (inside, both halves): held.

**TS.** H = U - Dn = 161.00 - 86.00 = 75.00 codes >= 2, bands 0 + 0 <= 2 (resolved), every run: **HYSTERESIS** (L67). Reproduced, with H 75.00 in all three runs.
**TD.** All nine halves inside (no TRIP-OUTSIDE-SWEEP), bands sum 0 <= 2, U - D = 0.00 at all three D, spread 0 <= 2 codes in every run: **OFFSET-CONSTANT** (L68). Reproduced.

Alternative routes: (1) The finder is a digital stand-in on the same sweep machinery; it shows the sweep, the 16-read count and the area arithmetic resolve H = 64 and H = 0, but it
is not an analog leg on the Adj Schmitt path (the header and the verdict text say so). (2) The three runs are identical to 1/16 code, so there is no run-to-run noise to hide a split; the
verdict does not depend on a vote. (3) TD's U = D exactly means the trip, in DAC codes, lies at the code equal to D; it says nothing about volts (header: DAC linearity and offset unstated).
(4) TS's U 161 / Dn 86 sit either side of TL's logic trip (121) as a Schmitt would; the arm's NO-HYSTERESIS and OTHER branches were reachable (S:1708-1717) and were not taken.

Verdicts: TS **HYSTERESIS (H 75)**, TD **OFFSET-CONSTANT**. Reproduced. VOID: no.

---

## 3. Arm Y, g1 pad input delays (ADJ, Adj Logic without / with P_SYNC_IO)

Raw L75-79. w0: first 1 at f 9 (f 8 reads 0): knee 9, exact. w1 (+ P_SYNC_IO): knee 9, exact. w2 (Adj Schmitt) knee 9; w3 (Adj > $80) knee 12 (f 11 reads 0, f 12 reads 1).
Legs: f 200 reads 1 and DRVL f 27 reads 0 on all four words, all runs (L79). Control (stamps paths 2, CAP-Y, pads before / after): held. `knee_pair`: both SW_KNEE, k >= 2, equal f -> **SAME-KNEE (knees f 9 and f 9)** (L84). Reproduced.
Sub-readings (not gates): Schmitt less Logic 0; Adj > $80 less Logic 3 (L85): reproduced.

Alternative routes: the verdict is for the ADJ input at this frame, one-clock resolution; an extra clock from P_SYNC_IO that the TESTP read does not show would be invisible (the header names "driver-side effect" as not excluded). The same
P_SYNC_IO shift **does** show on the own-pin read in arm S (section 4), so the instrument can see one clock of it, which supports reading SAME-KNEE here as "no shift visible on the ADJ read".

Verdict: **SAME-KNEE**. VOID: no.

---

## 4. Arms R and S, own-pin read-back and P_SYNC_IO (P8)

Raw L87-104. TESTP P8 (w0): knee f 9 (f 8 reads 0). TESTB INA (w1): knee f 10 (f 9 reads 0). TESTP with P_SYNC_IO (w2): knee f 10. INA with P_SYNC_IO (w3): knee f 11. All four exact, no `~`.
Legs on every word: f 200 1, DRVL f 27 0 (L91). R and S controls (CAP-OWN, stamps paths 4 and 2, P8 read 0 before and the section's level after): held.

- **R:** TESTP **KNEE at f 9 (exact)**; TESTB INA **KNEE at f 10 (exact)** (L100-101). Sub-reading INA less TESTP = 1 (knees 9 and 10), beside SD's three clocks against two: reproduced (L102).
- **S:** w2 knee 10 less w0 knee 9 = 1 -> **LATER-KNEE by 1 (knees f 9 and f 10)** (L103). Sub-reading INA with P_SYNC_IO less without = 11 - 10 = 1 (L104). Both reproduced.

Alternative routes: S's difference is the sum of any output and input clocking on one pin (header, and the verdict text, say so); it does not say which side. The INA bit is P8's (bit 8, `OWN_BIT`); CAP-OWN reads 0 / 10 at the two levels, so the bit read is
P8 and not the constant-1 P15 bit (section 1).

Verdicts: R TESTP **KNEE 9**, R INA **KNEE 10**, S **LATER-KNEE by 1**. Reproduced. VOID: no.

---

## 5. Arm O, g1 other output (P11 TT %10 against P10)

Raw L106-107 (pre = post in every row), L108-109 (O3). Bits: 1 = P11, 2 = P10 (pad if plain, IN if smart), 4 = P9 reading P10's pad, 8 = P15.

| Row | pre | P11 | P10 | P9 |
|---|---|---|---|---|
| O1 inv0 OUT0 | 9 | 1 | 0 | 0 |
| O1 inv0 OUT1 | 14 | 0 | 1 | 1 |
| O1 inv1 OUT1 | 8 | **0** | 0 (pad) | 0 |
| O1 inv1 OUT0 | 15 | **1** | 1 (pad) | 1 |
| O1 - leg (TT %00) | 8 | 0 | | |
| O2 reset OUT1 (SH) | 9 | **1** | 0 | 0 |
| O2 reset OUT0 (SL) | 9 | 1 | 0 | 0 |
| O2 smart-high OUT0 (SY0) | 14 | **0** | 1 (IN) | 1 |
| O2 smart-high OUT1 (SY1) | 14 | 0 | 1 | 1 |
| O2 - leg | 8 | 0 | | |

- **O1:** + leg (inv 0: OUT 0 gives P11 1, OUT 1 gives P11 0) held; - leg (P11 reads 0) held; control (P9 reads P10's pad as OUT inverted by P_INVERT_OUTPUT on every O1 row: bit 4 = 0 / 4 / 0 / 4 / 0 as required) held.
  On the inverted rows P11 = 0 with OUT 1 and 1 with OUT 0, while P10's pad (and P9) is the opposite: P11 = NOT OUT, not NOT pad. `a == 0 and b == PB_B` -> **FROM-OUT** (L113). Reproduced.
- **O2:** + leg (SL gives P11 1, SY1 gives P11 0) held; - leg held; control (P9 reads P10's pad, P10's IN 0 on reset rows and 1 on both smart-high rows, pre and post) held. SH (OUT 1) gives P11 1 and SY0 (OUT 0) gives P11 0,
  the reverse of what NOT OUT would give: **FROM-SMART-OUTPUT** (L117). Reproduced.
- Steady (pre = post) on both deciding pairs; no sentinel. O3 sub-reading: P10 rise knee f 9, P11 fall knee f 9 (read inverted): difference 0 (L119). Reproduced.

Alternative routes: O1 and O2 together say P11 follows OUT for a plain P10 (before the invert stage) and the smart output (or P10's pad) for a smart P10; the pad level is the same in O2's two deciding rows, which the verdict text
states ("or P10's pad"). They do not separate the smart output from the pad (header "not excluded").

Verdicts: O1 **FROM-OUT**, O2 **FROM-SMART-OUTPUT**. VOID: no.

---

## 6. Arm D1, g3-20 (smart DAC mode IN timing)

Raw L121-129. Knees (first 1 in the sweep P-8..P+16) and f - P:

| Mode | P | knee f | f - P |
|---|---|---|---|
| %00001 | 16, 24, 40 | 21, 29, 45 | 5, 5, 5 |
| %00010 | 16, 24, 40 | 21, 29, 45 | 5, 5, 5 |
| %00011 | 256, 512 | 261, 517 | 5, 5 |

Each knee is preceded by a 0 one clock earlier (exact) and no `~`. + leg (f 2P+40 reads 1) in all eight configurations, all runs; - leg (held in reset) 0 in all eight (L129). Control (stamps paths 1, IN 0 in reset before every row) held.
`cls = 1` (same offset at every P of the mode): **TRACKS-PERIOD, knee f - P = 5** for each of the three modes (L134, L137, L140). Reproduced.

Alternative route: "TRACKS-PERIOD" is a statement that f - P is constant (here 5, which includes the read's own latency); it does not say IN rises at P.

Verdicts: D1 %00001, %00010, %00011 **TRACKS-PERIOD (5)**. VOID: no.

---

## 7. Arm D2, g3-20 (Z after DIRL)

Raw L142. OUT high: flags 15/15/15 (rises 1 and 2 seen, IN 1 before DIRL, IN 1 right after, IN **0** before z2: bit 16 clear), z1a = z1b = z2 = z3 in each run (127, 126, 128; the starred values differ by run, by design). OUT low: flags 15, z1b 0, z2 0, z3 0.
+ leg: both rises, z1b in 1..255 every run: held. - leg: both rises, z1b = 0: held. Control: IN 0 before DIRH, IN 1 before DIRL and 0 before z2 (flags & %10100 = %00100): held.
Per run z2 = z3 = z1b -> nK = 3: **KEPT (z2 = z3 = z1b in every run, read with IN low after DIRL)** (L146). Reproduced.

Alternative routes: (1) A re-measured Z after DIRL would equal z1b only by chance in all three runs, and in reset the pin does not run (IN low at the read, the program's gate). (2) The read right after DIRL shows IN still 1 (flag 8): reset does not lower IN
at once; the gate reads IN at about 206 clocks, where it is 0, so a slow reset cannot give a false KEPT (header). (3) The - leg's zeros show the OUT-low (ADC off) case reads 0 through the same path.

Verdict: **KEPT**. VOID: no.

---

## 8. Arm H, g3-23 (streamer hand-over, XSTOP, stopped cog's DAC channel)

Raw L148-165 (each triple is the three runs).

- **H1:** HA mid A 1/1/1, mid B 0/0/0, after B 0/0/0; HNA 0/0/0 x3; HB mid A 1, mid B 1, after B 0; XCONT less XINIT 10/10/10 (< 100). + leg (HA mid A 1) held; - leg (HNA mid A and mid B 0) held; control (CAP-O, HB mid B 1, every after-B 0,
  XCONT < 100, stamps) held. HA mid B = 0 in every run: **CLEARED-AT-HANDOVER** (L153). Reproduced.
- **H2:** pre (bit 16 = sd): HX1 8 (sd 0), HX2 24 (sd 1); mid HX1 1, HX2 0, HXN 0, HXE 1; post HX1 0, HX2 1, HXE 0. + leg (HX1 mid 1, HX2 mid 0, HXE post 0) held; - leg (HXN mid 0) held; control (bracket sd bits, HXE mid 1, CAP-H, stamps) held.
  HX1 post 0 and HX2 post 1: **RESTORES-SETDACS** (L159). Reproduced.
- **H3:** stop row r0 / r1 / r2 / COGCHK = 0 1 0 0 in all three runs; no-stop row 0 1 1 -1 in all three. + leg (r0 0, r1 1 on both rows) held; - leg (no-stop r2 1) held; control (COGCHK 0 on the stop row, nonzero -1 on the no-stop row) held.
  r2 = 0 after the stop in every run: **R2-LOW** (L164). Sub-reading r3 (50 ms later) 0 0 0 (L165). Reproduced.

Alternative routes: H1's 0 is a level after a no-pin command; HB reads 1 in the same window, so the B window is read. H2's post levels are the opposite of the streamer's own, with the + leg on the same rows. H3 is named by the reading
and the verdict text keeps "an undriven pad is not excluded"; a pad that reads 0 after the stop could be a driven 0 or an undriven pad, and nothing in this log separates them. (The one undriven-pad datum in the log, P15, reads 1, but it is a different pin and
mechanism, so I do not use it.)

Verdicts: H1 **CLEARED-AT-HANDOVER**, H2 **RESTORES-SETDACS**, H3 **R2-LOW**. VOID: no.

---

## 9. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| CAP (5 routes) | held | yes | no |
| T TS (Adj Schmitt) | HYSTERESIS (H 75.00, every run) | yes | no |
| T TD (Adj > D) | OFFSET-CONSTANT (U - D = 0 at $40, $80, $C0) | yes | no |
| Y | SAME-KNEE (f 9, f 9) | yes | no |
| R TESTP | KNEE f 9 (exact) | yes | no |
| R TESTB INA | KNEE f 10 (exact) | yes | no |
| S | LATER-KNEE by 1 (f 9, f 10) | yes | no |
| O1 | FROM-OUT | yes | no |
| O2 | FROM-SMART-OUTPUT | yes | no |
| D1 %00001 | TRACKS-PERIOD (5) | yes | no |
| D1 %00010 | TRACKS-PERIOD (5) | yes | no |
| D1 %00011 | TRACKS-PERIOD (5) | yes | no |
| D2 | KEPT | yes | no |
| H1 | CLEARED-AT-HANDOVER | yes | no |
| H2 | RESTORES-SETDACS | yes | no |
| H3 | R2-LOW | yes | no |

**VOID list:** none. The earlier run's void status does not carry: this log is a complete run on P4..P11 with every leg and control held.

**Points where I could not reproduce a printed value:** none. Every U, Dn, H, sum, knee, difference, class and flag decomposition recomputes from the printed raw values (per-mille 474 is a truncation of 474.5, section 2).

## 10. NOT CHECKED

- Per-row stamp and pad before / after values behind the printed `held` and the sweep rows' pad bits (only the CAP and O static rows print them).
- The raw 512-step count buffers of arm T (only U, Dn, ends, band, cross and sum are printed); the area arithmetic is checked, not the steps.
- That the P4..P11 pins are the ones attached to the intended board (the log names the bin and port only; no hash).
- The nature of P15 reading 1 with nothing attached (section 1).
- Whether H3's r2 = 0 is a driven or undriven pad (stated by the program as not excluded).
