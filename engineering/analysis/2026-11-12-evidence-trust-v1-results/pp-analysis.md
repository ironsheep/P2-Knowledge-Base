# P-P first read: PAT and XMT event-flag premises (Visit-1B re-run)

Reader: first reader (re-derivation from the raw lines; no printed verdict was trusted).
Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2`
Binary: `tests/test-evidence-trust-pp-event-premises.bin`, 19,322 bytes, SHA-256
`f83850ce7bae25487f9a7c5b53abf8b45dd642b23ad7a0bf439aba5eda18aa20` (`sha256sum` of the file on disk matches the
dispatch; the log's download line says "Size: 19322 bytes", line 14, with the P2 checksum SUCCESS, line 16).
Log: `tests/logs/debug_261112-153208.log` (125 lines, `grep -a` not needed, it reads as text). `L:N` below = line N of that log.
Design: `pp-design.md` (PD §), `event-premise-design.md` (EPD §). SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`.
Run is complete: the log ends `=== END ===` (L:122) and `<END_SESSION>` (L:123); no `HUNG` line anywhere.

Class windows with the measured loop period p = 28 (every XMT row, e.g. L:84): "<=40" = [0, 96]; "~256" = [236, 352];
"~1024" = [1004, 1120]; "~1280" = [1260, 1376].

## 1. Summary

| Item | Raw lines | Re-derived result | Agrees with printed |
|---|---|---|---|
| CTL-PIN | 26-28 | lo %000, hi %111 in 3 of 3 | yes (29) |
| CTL-SE | 30-32 | gA `$0E` (bit 4 = 0), gB `$1E` (bit 4 = 1), cS 1, 3 of 3 | yes (33) |
| CLEAN | every `g0` | `$0000_000E` in all 36 PAT/PG repeats, bit 8 = 0 | yes (no RIG FAIL printed) |
| PIN premise | `pins` fields | PA3-PA10 and PA11 equal their table rows (PA1, PA2 read `%000` throughout), `ackto 0` | yes |
| PA1 INA ==, mask 0, true throughout | 34-36 | sig `%00000000`: excludes H-P1 | yes |
| PA2 INA !=, mask 0, false throughout | 38-40 | sig `%00000000`: excludes nothing (every column is `$00`) | yes |
| PA3, PA5, PA7, PA10, PA11 (F T F) | 42-44, 50-52, 58-60, 70-72, 74-76 | sig `%00011000`: excludes H-P1, H-P3r, H-P6; leaves H-P3, H-P7 | yes |
| PA4, PA6, PA8 (T F T) | 46-48, 54-56, 62-64 | sig `%00000011`: excludes H-P1, H-P3r, H-P6; leaves H-P3, H-P7 | yes |
| PA9 INA !=, %11/%00, P1 toggled, condition true throughout | 66-68 | sig `%00000000`: excludes H-P1, H-P7; leaves H-P3, H-P3r, H-P6 | yes |
| PG | 78-80 | sum `%11001001`, dt 4 (6 - 2): excludes H-P1, H-P6; leaves H-P3, H-P7 | yes |
| **PAT verdict** | | AND of 12 arms = `%01000` = **H-P3** | yes (82) |
| CTL-XFI | 88-94 | XA f11 12 f12 12 (<= 96); XB f11 1048 (in [1004,1120]) | yes (83) |
| CTL-NCO0 | 104-106 | gE1 `$0E` (bits 11, 12 = 0); f11 1046 | yes (no gate printed) |
| X-C f11 arm control | 96-98 | 1306 in [1260,1376] | yes |
| XN | 84-86 | f10 none, g0.10 0 -> `%0111` | yes |
| XA | 88-90 | f10 none -> `%0110` | yes |
| XB | 92-94 | f10 none -> `%0110` | yes |
| XC | 96-98 | f10 270 (~256), gX.10 0 -> `%1101` | yes |
| XE | 104-106 | f10 10 (<=40), gE1.10 0 -> `%1101` | yes |
| **XMT verdict** | | `%0111 & %0110 & %0110 & %1101 & %1101` = `%0100` = **H-X1** | yes (120) |
| XD, XF, XF2, XG | 100-103, 108-119 | characterisation, §5; XG sum `%11001001`, dt 4 | yes |
| Repeats | every arm | the three RAW lines of every arm are identical field for field (no REP gate fired) | yes |

Both pre-registered verdicts re-derive. The rig's consistent-set maps match the design tables (PD §3, §4) on every arm.

## 2. Controls, from the raw values

- **CTL-PIN** (L:26-28): `lo %000 hi %111` in repeats 1-3. P0, P1 and P32 are free, driven, and IN follows OUT within 32 clocks.
- **CTL-SE** (L:30-32): `gA $0000_000E` (bit 4 clear), `gB $0000_001E` (bit 4 set), `cS 1`. A pin transition reaches this cog's
  event logic and GETBRK shows the flag before a POLL consumes it. This control proves bit 4, not bit 8 (the review
  note's item 3); bit 8 is proved by the positive arms below.
- **Bit 8 is alive and is the flag the consumers read** (answers the review note that a dead GETBRK bit 8 would read as H-P6).
  Every GETBRK bit-8 reading is followed by a POLLPAT with the same value: r1 0 -> c1 0 in all 11 arms; r3 1 -> c2 1 in
  PA3, PA5, PA7, PA10, PA11 (L:42, 50, 58, 70, 74); r3 0 -> c2 0 in PA4, PA6, PA8, PA9; r5 1 -> c3 1 in PA4, PA6, PA8 (L:46, 54, 62); PG g1.8 1 -> c1 1,
  g2.8 0 -> c2 0 (L:78). JPAT is taken in PG after a build that raised it (jp 1), WAITPAT returns in 4 clocks with no timeout
  (cw 0, dtraw 6 - pair 2), JNPAT is taken in the keep-low build (jn 1, pins %000). So GETBRK bit 8, POLLPAT, JPAT, WAITPAT and
  JNPAT all see one flag, and H-P6 ("no consumer saw the flag", rerun-reviews P-P row) is refuted by the data, not by assumption.
- **CLEAN**: `g0 $0000_000E` in every PAT/PG/XMT repeat. Bit 8 = 0, bit 10 = 0, bit 4 = 0. (Bits 1-3 are the CT-passed flags,
  SD:2581-2583; they are constant in every row and no reading uses them.)
- **PIN premise** (`pins` = P32 P1 P0, start / after toggle 1 / after toggle 2):
  PA3 `%000 %001 %000` (L:42); PA4 `%001 %000 %001` (46); PA5 `%001 %000 %001` (50); PA6 `%000 %001 %000` (54);
  PA7 `%000 %100 %000` (58); PA8 `%100 %000 %100` (62); PA9 `%001 %011 %001` (66); PA10 `%100 %000 %100` (70);
  PA11 `%000 %001 %000`, `ackto 0` (74). PG: `%001` after the drive high, `%000` in the keep-low build (78). All equal the table.
  PA7, PA8 and PA10 also show `C=1` selects INB: P0 is held low and only P32 moves, and the flag follows P32.
- **PG premise**: g1 `$0000_011E`, bit 8 = 1 in 3 of 3. **XG premise**: g1 `$0000_1C0E`, bit 10 = 1 in 3 of 3 (L:116-118).
- **CTL-XFI**: XA f11 12, f12 12 (L:88); XB f11 1048, f12 12 (L:92). The 4-rollover command finished before the first
  sample (e1 12); the 1,024-rollover command finished at 1048, which is 1024 plus the issue offset and a sample.
- **X-C f11**: 1306 (L:96), arm control passes. **CTL-NCO0**: gE1 `$0000_000E` before the SETXFRQ, f11 1046 after it (L:104).
- **REP**: PAT signatures equal in 3 of 3 for every arm (agree 3, L:37 ... 81). XMT f10, f11, f12, gX, gF, gP, n, e1, eN and p
  are equal in the three rows of every arm (L:84-118). The readings are deterministic to the clock; none sits on a class
  edge (XC f10 270 is 34 above the ~256 lower edge; XE 10 is well inside <=40).
- **Mode/pin guards**: the run printed no guard failure and the `PINS:` restore line (L:121). Not re-checkable from the log alone: the worker's
  run-time `AND`/`ANDN` guards (they are in the source, w_ent L:1370-1380 and w_xi).

## 3. Arm readings and what each excludes

### 3.1 PAT (H-P1 level, H-P3 transition into the condition, H-P3r reversed Z, H-P7 change-qualified level, H-P6 never)

Signature = r1.8 c1 r2.8 r3.8 c2 r4.8 r5.8 c3.

| Arm | Doc condition (start, t1, t2) | Raw | sig | Excludes | Leaves |
|---|---|---|---|---|---|
| PA1 | T T T (mask 0, ==) | r all `$0E`, c 0 (34-36) | `$00` | H-P1 (`$FF`) | P3 P3r P7 P6 |
| PA2 | F F F | all `$0E` (38-40) | `$00` | none | all |
| PA3 | F T F, P0 L H L, INA == | r3 `$011E`, c2 1, r4 `$1E`, r5 `$1E`, c3 0 (42) | `$18` | P1, P3r, P6 | P3 P7 |
| PA4 | T F T, P0 H L H, INA == | r1 `$1E`, r3 `$1E`, r5 `$011E`, c3 1 (46) | `$03` | P1, P3r, P6 | P3 P7 |
| PA5 | F T F, P0 H L H, INA != | r3 `$011E`, c2 1 (50) | `$18` | P1, P3r, P6 | P3 P7 |
| PA6 | T F T, P0 L H L, INA != | r5 `$011E`, c3 1 (54) | `$03` | P1, P3r, P6 | P3 P7 |
| PA7 | F T F, P32 L H L, INB == | r3 `$010E`, c2 1 (58) | `$18` | P1, P3r, P6 | P3 P7 |
| PA8 | T F T, P32 H L H, INB == | r5 `$010E`, c3 1 (62) | `$03` | P1, P3r, P6 | P3 P7 |
| PA9 | T T T, mask %11 match %00, INA !=, P1 toggled | r all `$1E`, c 0 (66) | `$00` | P1, P7 (`$1B`) | P3 P3r P6 |
| PA10 | F T F, P32 H L H, INB != | r3 `$010E`, c2 1 (70) | `$18` | P1, P3r, P6 | P3 P7 |
| PA11 | as PA3, P0 driven by cog 0 | r3 `$011E`, c2 1, ackto 0 (74) | `$18` | P1, P3r, P6 | P3 P7 |
| PG | build: SETPAT with P0 low, DRVH | g1 `$011E` c1 1 g2 `$1E` c2 0 jp 1 g3 `$1E` cw 0 dt 4 jn 1 (78) | `%11001001` | P1 (`%11111101`), P6 (premise) | P3 P7 |

What the data show, arm by arm, without the hypothesis names:

1. **A condition true at SETPAT and still true later raises nothing** (PA1: ~100 clocks of true condition and a POLLPAT in the middle; PA4/PA6/PA8
   r1 and r2, 64+ clocks after the SETPAT with the condition true; PA9 throughout). This excludes "set whenever it holds", and also
   "set at SETPAT if it holds" (r1 is read 32 clocks after the SETPAT).
2. **A transition into the condition raises it, from either pin direction and from either sense.** PA3 (pin rises, `==`) and PA5 (pin falls,
   `!=`) both raise at the false-to-true point. So the trigger is the condition, not a pin edge direction. H-P3r (Z reversed) would have raised PA3
   at the second toggle ($03) and PA5 at the first; observed the opposite.
3. **A condition true at SETPAT that goes false and true again raises it on the second entry** (PA4: P0 high at SETPAT, low, high: r3 clear, r5 and c3 set). So a true condition at SETPAT does not
   prevent a later entry from raising the flag.
4. **After the flag is consumed, a condition that stays true does not raise it again** (PA3 r4 `$001E`, 32 clocks after c2 consumed it with P0 still high, pins1 %001;
   PG g2 and g3 clear after POLLPAT / JPAT consumed it with P0 high). Level behaviour would show 1.
5. **A change of a masked input while the condition holds true raises nothing** (PA9: P1 toggles inside mask %11; the `!=` condition is true before and after).
   This excludes H-P7, which predicted `$1B`. H-P7 is excluded by this one arm only.
6. **The falling-away direction raises nothing**: c3 is 0 in every F-T-F arm and r3, r4 are clear in the T-F-T arms.
7. **The source of the transition does not matter**: PA11 (cog 0 drives P0; the worker only reads) equals PA3.

The verdict `H-P3` is correct as pre-registered: the AND of the sets is {P3} and no other column survives. It rests on the
fact that H-P3 is the only column that predicted `$00` for PA9, `$18` for the F-T-F arms and `$03` for the T-F-T arms.

### 3.2 XMT (H-X0 documented level, H-X1 taken from buffer, H-X2 a taken command ends, H-X4 active-and-empty level)

| Arm | Raw | Quantity | Excludes | Leaves |
|---|---|---|---|---|
| XN idle after `XINIT #0,#0` | gX gF gP `$0E` (84) | f10 none over 2026 clocks (n 73), gF.10 0, cP 0 0 | H-X0 | X1 X2 X4 |
| XA lone `XINIT $4000_0004` | gX `$0E`, gF `$180E` (88) | f10 none; XFI and XRO set (gF), XMT not | H-X0, H-X4 | X1 X2 |
| XB lone `XINIT $4000_0400` | gX `$0E`, gF `$180E` (92) | f10 none over 3008 clocks while a 1024-clock command ran with an empty buffer, and after it finished | H-X0, H-X4 | X1 X2 |
| XC `XINIT $4000_0100` + `XCONT $4000_0400` | gX `$100E` (bit 10 = 0 right after the XCONT), f10 270, gF `$1C0E`, cP 1 0, gP `$180E` (96) | rise at ~256 (the first command's end / the handover), not ~1280 | H-X2 | X0 X1 X4 |
| XE perpetual XINIT at NCO 0, XCONT queued, then SETXFRQ `$8000_0000` | gX `$0E`, gE1 `$0E`, f10 10, f11 1046 (104) | no rise while queued behind a stopped NCO; rise within 10 clocks of the NCO start, not at ~1024 | H-X2 | X0 X1 X4 |
| XG | g1 `$1C0E` c1 1 g2 `$180E` c2 0 jx 1 g3 `$180E` cw 0 dt 4 gn `$180E` jn 1 (116) | bit 10 is the flag POLLXMT, JXMT, WAITXMT clear; a lone XINIT build 1,500 clocks later leaves it clear (gn, jn 1) | n/a (not in the verdict) | |

AND = `%0100` = H-X1. H-X0 and H-X4 are excluded by XN, XA, XB (levels); H-X2 by XC and XE; H-X1 is the only survivor.

Additional facts the arms give:

- **The flag is sticky and a second read does not re-set it with the streamer idle.** XC gF bit 10 set (`$1C0E`) 3,000 clocks after the rise; POLLXMT cP1 1,
  then 32 clocks later gP bit 10 clear and cP2 0 (L:96). The same in XE, XF, XF2, XG. Idle plus empty buffer, which the document calls "ready", raises nothing.
- **The rise in XC is at the handover.** XD's stalled third XCONT returned at tend 261 (L:100), which is the first command's end measured in the same frame. XC's samples
  are 28 apart (e1 18); the sample at 242 was clear and the one at 270 was set, so the rise is in (242, 270] and contains 261. This inference uses XD's tend
  (a different arm) as the handover time.
- **The XMT arms use one mode word class** (`$4000_xxxx`: no DAC, no pin; PD §4) and NCO `$8000_0000` (one rollover per clock) except XE's stopped NCO.

### 3.3 Does the conclusion follow, and how wide

**PAT claim**: "the PAT flag is set on a transition into the SETPAT condition after SETPAT, not while it merely holds."

Follows, with these qualifications:

- *Pins and ports*: INA bit 0 (P0), INB bit 0 (P32), and INA bit 1 (P1) only as a masked, always-true input (PA9). No other pin. No bit of INA above 1,
  no INB bit above 0.
- *Sense*: `==` and `!=`, on INA (C=0) and on INB (C=1). Z=0 with INB was run only F-T-F (PA10); Z=0 with INB T-F-T was not run.
- *Mask/match*: one-bit masks `%1/%1` (transitions) and a two-bit `%11/%00` (only with the condition true throughout, so no transition into a 2-bit condition was run). A
  condition that becomes true because two masked pins change together was not run.
- *Condition true at SETPAT, false, true again*: covered (PA4 INA `==`, PA6 INA `!=`, PA8 INB `==`): the second entry raises the flag. Not covered: INB `!=`.
- *Timing*: every step is separated by `WAITX 32` or more (PA11: tens of microseconds). The flag was always present at the read 32 clocks after the transition. A transition
  within the first clocks after SETPAT (arming latency) and a pulse shorter than 32 clocks were not run.
  The rig cannot say how soon after the transition the flag is raised, only that it is within 32 clocks.
- *Drive*: pins driven by a cog's DIR/OUT (this cog in PA3-PA10 and PG, another cog in PA11). No external drive, no smart-pin-driven pin, no analog level.
- *Re-SETPAT with the condition true*, *WAITPAT started before the transition*, and a transition that coincides with a POLLPAT were not run.
- *Clock*: 200 MHz only. The worker runs from cog RAM; no hub-phase case.
- *"Level wording" stays false for everything tested.* The claim "never as a level" needs "in the tested configurations": 12 arms, none showed a level raise.

**XMT claim**: "XMT is set when a buffered command moves to active (a queued XCONT taking over), not by a lone XINIT, nor at finish."

Follows for the first and second clauses; the wording needs two corrections and one limit:

1. **A lone XCONT or XZERO on an idle streamer also raises it** (XF, XF2: `gX $140E`, bit 10 set in the instruction right after the XCONT/XZERO,
   f10 16 = the first sample; the command ran 1024 as f11 1052). So the rise is not limited to "a queued XCONT taking over": a command issued by XCONT/XZERO
   raises it when it starts executing, behind a running command (XC, XE) or on an idle streamer (XF, XF2). `XINIT` never raised it (XA, XB, XG build 4, and
   every XINIT in the preamble). The clause "a queued XCONT" is too narrow; "an XCONT/XZERO command beginning to run" is what the arms show.
2. **"Nor at finish" holds for commands started by XINIT** (XA at 4 rollovers and XB at 1,024 rollovers: no rise at the finish, the flag stays clear through the finish and for >= 1,500 clocks after
   in XG build 4). For a command that came from the buffer the finish is **not tested**: in XC, XE, XF, XF2 the flag was already set when the buffered command ended and no read consumed it between the take-over and the end.
   XC/XE exclude the end of the buffered command as the first rise (H-X2 as the only cause), not as an additional rise. H-X1 and "H-X1 plus a rise at the end" both fit.
3. **XD (a third command waiting for a buffer slot)**: the handover at 261 left no flag at the first loop sample, 271 (f10 1307, with f11 1307; XC's flag was set 10 clocks after the same
   instant). The rise came at ~1280 (L:100). Two readings fit and the rig does not separate them: the stalled XCONT's own clear (SD:2174 "Cleared on XINIT/XZERO/XCONT") retires at the
   handover and removes it, or the flag is raised only when the buffer becomes **empty** after a take (here the third command refilled it). Do not state a mechanism.
   Also unresolved in XD: the end of the second command and the take-over of the third are within one sample (1279 clear, 1307 set), so XD alone cannot say which raised it.
4. *Limits of width*: mode `$4000` only (no DAC, no pin output, no hub-data modes); counts 4, 256, 1,024 and `$FFFF`; NCO full rate, and X-E's stopped NCO; XCONT as the second command (XZERO only on an idle streamer);
   one buffered command at a time (XD's third is a stall, not a buffer); no `SETQ`-set frequency; nothing about XRL.
   Time resolution is p = 28; XE's rise is "<= 10 clocks after the NCO start" (first sample at 10).

**Conclusion on the two together**: the pre-registered readings are right: PAT H-P3, XMT H-X1. Their stated widths above are what the entries below carry.

## 4. Documents relation (verbatim)

SD:2155-2162:
```
POLLPAT/WAITPAT event flag

Cleared on SETPAT
Set whenever (INA & D) != S after 'SETPAT D/#,S/#' with C=0 and Z=0.
Set whenever (INA & D) == S after 'SETPAT D/#,S/#' with C=0 and Z=1.
Set whenever (INB & D) != S after 'SETPAT D/#,S/#' with C=1 and Z=0.
Set whenever (INB & D) == S after 'SETPAT D/#,S/#' with C=1 and Z=1.
Also cleared on POLLPAT/WAITPAT/JPAT/JNPAT.
```
SD:2172-2176:
```
POLLXMT/WAITXMT event flag

Cleared on XINIT/XZERO/XCONT.
Set whenever the streamer is ready for a new command.
Also cleared on POLLXMT/WAITXMT/JXMT/JNXMT.
```
SD:2049: `Event 10 = Streamer command buffer is empty - it's ready to accept a new command`.

- PAT: contradicts SD:2158-2161 read as a level ("Set whenever ... after SETPAT"): conditions true at SETPAT (PA1, PA4/6/8 r1-r2) and held after a consume
  (PA3 r4, PG g2, g3) never raised the flag. SD:2157 and :2162 (clears) agree.
- XMT: contradicts SD:2175 as a level ("ready for a new command"): idle streamer, empty buffer and lone XINIT left it clear (XN, XA, XB, XG). SD:2049's "command buffer is empty" is
  contradicted as a level and is compatible with an event reading ("the buffer becomes empty by a take"), which the document does not state. SD:2174 "Cleared on XINIT/XZERO/XCONT" is
  not contradicted: XF's XCONT is followed by a rise after the clear. SD:1311 (single-level command buffer; "makes you wait for the first command to finish before accepting another") agrees with XD's 249-clock stall.

## 5. Characterisation arms (observations only; not in the verdict)

- **X-D** (L:100-103): `ds1 4` (stall2 = 4 - pair 2 = 2, IMMEDIATE); `ds2 251` (stall3 = 251 - 2 = 249 clocks, WAITED); `tend 261` (the third XCONT returned 261 clocks after t0);
  f10 1307, f11 1307, f12 271. The first command is 256 rollovers, so the third XCONT returned at the end of the first command plus a ~5-clock issue offset. A second command goes into the
  empty buffer without a stall; a third, with the buffer occupied, waits for the first command's last clock. The loop's first sample is 271 (e1), 10 clocks after tend.
- **X-F** lone `XCONT $4000_0400` on the idle streamer (L:108-111): stall 2 IMMEDIATE (ds1 4, pair 2); gX `$0000_140E` (bits 10 and 12 set, no XFI); f10 16 (first sample), f11 1052, f12 16; gF `$1C0E`;
  cP 1 0. The command ran its 1024 rollovers and XMT was set from the first sample on.
- **X-F2** lone `XZERO $4000_0400` (L:112-115): identical to X-F in every field.
- **X-C stall2** 2 IMMEDIATE (L:99). **X-E stall** 2 IMMEDIATE (L:107): an XCONT behind a perpetual XINIT at a stopped NCO did not block (review note item 2; no HUNG).
- **Bit 4 (SE1) in later arms**: r3 `$011E` (PA3), r1 `$001E` (PA4 etc.) carry bit 4 whenever P0 has risen since the preamble's POLLSE1. The SE1 "P0 rises" set-up made in CTL-SE survives into the
  worker runs that follow. The log does not print the cog id, so whether the same cog was reused is not shown. No reading uses bit 4 outside CTL-SE.

## 6. Draft EF records (placeholders EF-NNN; the ids come from the ledger header's `Next EF ID` line, which is `EF-193` as read now)

All `*KB:*` paths below were checked with `ls` under `/workspaces/P2-Knowledge-Base/deliverables/ai/P2/`: `architecture/event_system.yaml`,
`architecture/interrupts.yaml`, `architecture/streamer/overview.yaml`, `language/pasm2/{setpat,pollpat,waitpat,jpat,jnpat,pollxmt,waitxmt,jxmt,jnxmt,xinit,xcont,xzero,getbrk}.yaml`,
`language/pasm2/concepts/event_interrupt_config.yaml` all exist. Register entries are not yet numbered (`F-NNN`).

Common *Applicability* text: Rev C P2 per the campaign's other entries (the revision is not printed in this log); one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d` (the current tool version; the
log does not print the compiler version, so this is the campaign's recorded version, to be confirmed by the arbiter); PNut-Term-TS v1.1.2 (L:2); debug serial 2,000,000 baud (L:6); pins P0, P1 and P32 only,
each driven by a cog (nothing attached); `test-evidence-trust-pp-event-premises.bin` 19,322 bytes, SHA-256 `f83850ce7bae25487f9a7c5b53abf8b45dd642b23ad7a0bf439aba5eda18aa20`;
RAM download 2026-11-12; log `debug_261112-153208`.

### D1 · After `SETPAT`, the PAT flag is raised by the selected condition becoming true, from either pin direction and for `==` and `!=` on INA and INB; a condition that is already true when `SETPAT` executes raises nothing at the `SETPAT` and does not stop a later false-then-true entry from raising it — `CONFIRMED`
*KB:* `language/pasm2/setpat.yaml`; `language/pasm2/pollpat.yaml`; `language/pasm2/waitpat.yaml`; `architecture/event_system.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`; register entry F-NNN
*Kind:* characterization · conformance (of SD:2158-2161)
*Relation to the documents:* contradicts SD:2158-2161 read as a level: "Set whenever (INA & D) != S after 'SETPAT D/#,S/#' with C=0 and Z=0." (and the three other C/Z lines): the condition was true for 64 or more clocks after the SETPAT in PA1, PA4, PA6 and PA8 and the flag stayed clear. Agrees with SD:2157 "Cleared on SETPAT" and :2162 (the POLL/WAIT/J clears). The PASM2-page wording (`setpat.yaml:16-17`, `pollpat.yaml:10-11`, `waitpat.yaml:26-28`) restates the SD.
*Applicability:* common text above.
*Coverage:* PA3 (INA `==`, P0 L-H-L), PA4 (INA `==`, P0 H-L-H), PA5 (INA `!=`, P0 H-L-H), PA6 (INA `!=`, P0 L-H-L), PA7 (INB `==`, P32 L-H-L), PA8 (INB `==`, P32 H-L-H), PA10 (INB `!=`, P32 H-L-H), PA11 (as PA3 with P0 driven by another cog), PA1 (mask 0 `==`, true throughout), PA2 (mask 0 `!=`, false throughout); one-bit masks `%1/%1`; 32 clocks or more between every step; 3 repeats each; the three alternatives to the reading (level, Z reversed, any change) excluded by PA3-PA8. **not tested:** pins other than P0, P1 (as a masked bit) and P32; a transition within the first clocks after `SETPAT`; a pulse shorter than 32 clocks; masks of two or more bits with a transition into the condition; INB `!=` T-F-T; external or smart-pin drive; other clocks; whether the flag is raised sooner than the 32-clock read.
*Controls:* CTL-PIN (P0 P1 P32 low and high, 3 of 3); CLEAN (`g0 $0E`, bit 8 clear before every arm, 3 of 3); PIN premise (the pin sequence equals the table, every arm); PA2 (a false condition raises nothing); the PA1 mask-0 condition; GETBRK bit 8 and POLLPAT agree in every arm (r and c pairs); PA7, PA8, PA10 move only P32 with P0 held low, so INB is the port read; PA11 repeats PA3 with the transition made by another cog.
*Support:* single-run; repeated (3, identical in every arm); re-derived by the first reader (this analysis) 2026-11-12
*Verdicts:* execution completed · observation: the flag was set after the false-to-true transition in PA3, PA5, PA7, PA10, PA11 (sig `%00011000`) and after the second entry in PA4, PA6, PA8 (sig `%00000011`); clear while the condition held from the SETPAT (PA1 `%00000000`, r1 and r2 of PA4/6/8) · conformance violates SD:2158-2161 as a level reading
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2`, arms PA1-PA8, PA10, PA11; log `debug_261112-153208`, `RAW PA* n` lines (L:34-76)
*Result:* `RAW PA3 1 g0 $0000_000E r1 $0000_000E c1 0 r2 $0000_000E r3 $0000_011E c2 1 r4 $0000_001E r5 $0000_001E c3 0 pins %000 %001 %000 ackto 0 sig %00011000`; `RAW PA4 1 g0 $0000_000E r1 $0000_001E c1 0 r2 $0000_001E r3 $0000_001E c2 0 r4 $0000_001E r5 $0000_011E c3 1 pins %001 %000 %001 ackto 0 sig %00000011`; `RAW PA1 1 ... sig %00000000`; PA5, PA7, PA10, PA11 sig `%00011000`; PA6, PA8 sig `%00000011`; agree 3 each.

### D2 · After a POLLPAT consumes the PAT flag, a condition that stays true does not raise it again (POLLPAT, JPAT, WAITPAT and GETBRK bit 8 read the same flag), and a change of a masked input while the condition holds true raises nothing — `CONFIRMED`
*KB:* `language/pasm2/pollpat.yaml`; `language/pasm2/waitpat.yaml`; `language/pasm2/jpat.yaml`; `language/pasm2/jnpat.yaml`; `language/pasm2/getbrk.yaml`; `architecture/event_system.yaml`; register entry F-NNN
*Kind:* characterization · conformance (of SD:2158-2162)
*Relation to the documents:* contradicts SD:2158-2161 read as a level: after the POLLPAT in PG (or the JPAT) the condition (P0 high, `==` `%1`) held and the flag was clear 32 clocks later. Agrees with SD:2162 "Also cleared on POLLPAT/WAITPAT/JPAT/JNPAT" and with `getbrk.yaml:45` "D[08] pin pattern match occurred" (GETBRK bit 8 is the flag the consumers read). Silent on a masked-input change under a true condition (the SD gives no such case).
*Applicability:* common text above.
*Coverage:* PG: SETPAT with P0 low, `==` `%1`, DRVH, then `GETBRK`, POLLPAT, 32 clocks, `GETBRK`, POLLPAT; a rebuild with JPAT then 32 clocks then `GETBRK`; a rebuild with `SETQ` timeout 200 and WAITPAT; a keep-low rebuild with JNPAT. PA3 r4 (flag clear 32 clocks after the consume with P0 high). PA9: INA `!=`, mask `%11`, match `%00`, P1 toggled `%01 -> %11 -> %01`, the condition true before and after each change. 3 repeats. **not tested:** a hold longer than 32 clocks after the consume (so a slow level re-arm is not excluded), masks with a change into a multi-bit condition, `==` with a two-bit mask under a held condition, a toggle of a masked pin while a different pin holds the condition, JNPAT with the condition true.
*Controls:* GETBRK bit 8 against each consumer in every row (c1 = g1.8, c2 = g2.8, jp and dt 4 show the flag was set at the JPAT and WAITPAT); PG premise g1.8 = 1; P0 read as `%001` then `%000` (the keep-low build); CLEAN.
*Support:* single-run; repeated (3, identical); re-derived by the first reader (this analysis) 2026-11-12
*Verdicts:* execution completed · observation: PG sum `%11001001` (g1.8 1, c1 1, g2.8 0, c2 0, jp 1, g3.8 0, cw 0, jn 1, dt 4 clocks); PA9 sig `%00000000` · conformance violates SD:2158-2161 as a level reading
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2`, arms PG and PA9; log `debug_261112-153208`, L:66-68, 78-81
*Result:* `RAW PG 1 g0 $0000_000E g1 $0000_011E c1 1 g2 $0000_001E c2 0 jp 1 g3 $0000_001E cw 0 dtraw 6 pair 2 jn 1 pins %001 %000 sum %11001001`; `RAW PA9 1 g0 $0000_000E r1 $0000_001E c1 0 r2 $0000_001E r3 $0000_001E c2 0 r4 $0000_001E r5 $0000_001E c3 0 pins %001 %011 %001 ackto 0 sig %00000000`.

### D3 · The XMT flag is not raised by an idle streamer or an empty command buffer: nothing in 2,000 clocks after `XINIT #0,#0`, nothing at or after the end of a lone `XINIT` of 4 or 1,024 rollovers, and nothing re-set after a POLLXMT while the streamer is idle — `CONFIRMED`
*KB:* `language/pasm2/pollxmt.yaml`; `language/pasm2/waitxmt.yaml`; `language/pasm2/jxmt.yaml`; `language/pasm2/jnxmt.yaml`; `language/pasm2/xcont.yaml`; `language/pasm2/getbrk.yaml`; `architecture/event_system.yaml`; `architecture/interrupts.yaml`; `architecture/streamer/overview.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`; register entry F-NNN
*Kind:* characterization · conformance (of SD:2175, SD:2049)
*Relation to the documents:* contradicts SD:2175 "Set whenever the streamer is ready for a new command." and, read as a level, SD:2049 "Event 10 = Streamer command buffer is empty - it's ready to accept a new command": the streamer was idle with an empty buffer for 2,000 clocks (XN), after a 4-rollover XINIT (XA) and a 1,024-rollover XINIT (XB), and the flag stayed clear. SD:2049's wording is compatible with an event reading ("the buffer becomes empty by a take", D4), which the document does not state. Agrees with SD:2174 "Cleared on XINIT/XZERO/XCONT" and :2176 (POLL/WAIT/J clears).
*Applicability:* common text above.
*Coverage:* XN (idle after the preamble's `XINIT #0,#0`, window 2,000), XA (`XINIT $4000_0004`, window 2,000), XB (`XINIT $4000_0400`, window 3,000), XG build 4 (lone `XINIT $4000_0100` then 1,500 clocks then JNXMT taken), and the POLLXMT-then-32-clocks reads of XC/XE/XF/XF2/XG (cP2 0). Sampling every 28 clocks (p 28). Mode `$4000_xxxx` (no DAC, no pin output), NCO `$8000_0000`. 3 repeats. **not tested:** other mode words, other counts, a lone XINIT at a lower NCO, an idle streamer longer than 3,000 clocks, the state at cog start without a preceding `XINIT #0,#0`, a lone XINIT followed by another XINIT.
*Controls:* CTL-XFI (XA f11 12 f12 12, XB f11 1048: the streamer ran each command for its count); the XG and XC consumers show the flag is raised elsewhere (g1.10 1) so the GETBRK bit 10 and the POLLXMT/JXMT/WAITXMT agree; CLEAN (`g0 $0E`).
*Support:* single-run; repeated (3, identical); re-derived by the first reader (this analysis) 2026-11-12
*Verdicts:* execution completed · observation: f10 none and gF bit 10 clear in XN, XA, XB; cP 0 0 · conformance violates SD:2175 as a level reading
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2`, arms XN, XA, XB, XG; log `debug_261112-153208`, L:84-95, 116-119
*Result:* `RAW XN 1 ... f10 none f11 none f12 none n 73 e1 10 eN 2026 p 28 gF $0000_000E cP 0 0 gP $0000_000E`; `RAW XA 1 ... f10 none f11 12 f12 12 n 72 e1 12 eN 2000 p 28 gF $0000_180E cP 0 0 gP $0000_180E`; `RAW XB 1 ... f10 none f11 1048 f12 12 n 108 e1 12 eN 3008 p 28 gF $0000_180E cP 0 0`.

### D4 · The XMT flag is raised when a command issued by `XCONT` or `XZERO` begins to run: about 256 clocks after the start behind a 256-rollover `XINIT` (not at the end of the 1,024-rollover command), within 10 clocks of the NCO start behind a perpetual `XINIT` at a stopped NCO, and at once for a lone `XCONT` or `XZERO` on an idle streamer; it then stays set until a POLLXMT, JXMT or WAITXMT consumes it — `CONFIRMED`
*KB:* `language/pasm2/pollxmt.yaml`; `language/pasm2/waitxmt.yaml`; `language/pasm2/jxmt.yaml`; `language/pasm2/jnxmt.yaml`; `language/pasm2/xcont.yaml`; `language/pasm2/xzero.yaml`; `language/pasm2/xinit.yaml`; `architecture/event_system.yaml`; `architecture/streamer/overview.yaml`; register entry F-NNN
*Kind:* characterization · boundary-map (of D3)
*Relation to the documents:* contradicts SD:2175 "Set whenever the streamer is ready for a new command." (the flag rose at a take-over, not whenever the streamer was ready; D3). Silent on what raises it: the search is SD:2049, :2172-2176 and the STREAMER section (SD:1282-1311); none says the flag is raised by a buffered command beginning. Agrees with SD:2174 "Cleared on XINIT/XZERO/XCONT" (the rise in XF follows the XCONT's clear).
*Applicability:* common text above.
*Coverage:* XC (`XINIT $4000_0100`, `XCONT $4000_0400`: gX bit 10 clear right after the XCONT; first seen at 270, window 3,000; XFI at 1306), XE (`SETXFRQ #0`, perpetual `XINIT $4000_FFFF`, `XCONT $4000_0400`; gE1 clear after 200 clocks; `SETXFRQ $8000_0000`; flag seen at 10, XFI at 1046), XF (lone `XCONT $4000_0400` on the idle streamer: gX `$140E`, f10 16, XFI 1052), XF2 (lone `XZERO`, identical), XG builds 1-3 (the flag raised by the XC build is read by POLLXMT, JXMT and WAITXMT, which clear it). XD: no flag at the first sample (271) 10 clocks after the take-over at 261 when a third command was waiting; first seen at 1307. 3 repeats each. **not tested:** the end of a buffered command after its take-over flag was consumed (so a second rise at the end is not excluded); XZERO behind a running command; XCONT behind a buffered XCONT; modes other than `$4000_xxxx`; counts other than 4, 256, 1,024, `$FFFF`; NCO frequencies other than `$8000_0000` and stopped; a mechanism for the XD case (the stalled XCONT's own clear, or the buffer being refilled in the same clock, are both possible and not separated); the clock at which the flag rises inside the 28-clock sample interval.
*Controls:* CTL-XFI; X-C f11 1306 (both commands ran their counts); CTL-NCO0 (gE1 bits 11, 12 clear at the stopped NCO, f11 1046 once started); XC gX bit 10 clear (queueing raises nothing); XE gE1 bit 10 clear (queued behind a stopped NCO raises nothing); XG premise g1.10 1; XN/XA/XB as the negative controls (D3); cP 1 then cP2 0 in XC, XE, XF, XF2, XG (the consumer clears and the idle streamer does not re-set it).
*Support:* single-run; repeated (3, identical); re-derived by the first reader (this analysis) 2026-11-12
*Verdicts:* execution completed · observation: XC f10 270 (~256, not ~1280); XE f10 10 (not ~1024); XF and XF2 f10 16, gX bit 10 set · conformance violates SD:2175 as a level reading; silent on the raise condition
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2`, arms XC, XD, XE, XF, XF2, XG; log `debug_261112-153208`, L:96-119
*Result:* `RAW XC 1 ... gX $0000_100E f10 270 f11 1306 f12 18 n 108 e1 18 eN 3014 p 28 gF $0000_1C0E cP 1 0 gP $0000_180E ds1 4`; `RAW XE 1 ... gX $0000_000E gE1 $0000_000E f10 10 f11 1046 f12 10 ... gF $0000_1C0E cP 1 0`; `RAW XF 1 ... gX $0000_140E f10 16 f11 1052 f12 16 ...`; `RAW XF2 1` the same fields; `RAW XG 1 ... g1 $0000_1C0E c1 1 g2 $0000_180E c2 0 jx 1 g3 $0000_180E cw 0 dtraw 6 pair 2 gn $0000_180E jn 1 sum %11001001`.

### D5 · An `XCONT` or `XZERO` that goes into an empty command buffer returns in 2 clocks (behind a running `XINIT`, behind a perpetual `XINIT` at a stopped NCO, and on an idle streamer); a third command with the buffer occupied waited 249 clocks, until the first command finished — `CONFIRMED`
*KB:* `language/pasm2/xcont.yaml`; `language/pasm2/xzero.yaml`; `architecture/streamer/overview.yaml`; register entry F-NNN
*Kind:* characterization
*Relation to the documents:* agrees with SD:1311 "There is a single-level command buffer in the streamer, enabling you to give it two initial commands before it makes you wait for the first command to finish before accepting another." Contradicts the unqualified served wording `xcont.yaml:36` ("Waits for the prior command's last clock cycle; if the streamer count has already run down to 0 it proceeds at once. ..."), `xzero.yaml:32-37` and `streamer/overview.yaml:100,105` ("Issue command on final NCO rollover (waits)"), which say the instruction waits whenever a prior command runs.
*Applicability:* common text above.
*Coverage:* XC stall2 2 (XCONT behind a 256-rollover XINIT, about 250 clocks of the first command still to run); XE stall 2 (XCONT behind a perpetual XINIT at NCO 0); XF stall 2 (XCONT, idle streamer); XF2 stall 2 (XZERO, idle streamer); XD stall3 249 (third command after XINIT and XCONT; `tend 261`). Stall = the GETCT pair around the instruction minus the 2-clock pair. 3 repeats each. **not tested:** XZERO behind a running command; stall of an XINIT; the stall at other counts, modes or NCO rates; a third command behind a perpetual first command; the exact clock the stalled instruction ends (tend is relative to a GETCT taken before the XINIT).
*Controls:* the GETCT pair measured in the same run (`pair 2`); XD's stall3 repeats 249 in 3 of 3; XC's first command was proved to run (f11).
*Support:* single-run; repeated (3, identical); re-derived by the first reader (this analysis) 2026-11-12
*Verdicts:* execution completed · observation: IMMEDIATE (2) for the first three forms and XZERO on idle; WAITED 249 for the third command in XD · conformance agrees with SD:1311; violates the unqualified "waits" in the served pages
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2`, arms XC, XD, XE, XF, XF2; log `debug_261112-153208`, L:96-115
*Result:* `RAW XC 1 ... ds1 4`; `RAW XD 1 ... ds1 4 ds2 251 tend 261` (printed `stall2 2 IMMEDIATE stall3 249 WAITED tend 261`); `RAW XE 1 ... ds1 4`; `RAW XF 1 ... ds1 4`; `RAW XF2 1 ... ds1 4`; pair 2 in each.

## 7. Served YAML lines under `deliverables/ai/P2/` the results contradict (or would)

Class search run: the whole `deliverables/ai/P2` tree for `set whenever` (PAT and XMT sentences; the other hits, the CT, SE, INT, QMT, FBW, XFI, XRO, XRL
event pages, are not in scope), `ready for (a|another) (new) command`, `ready to accept`, `buffer empty`, `streamer.empty`, `streamer ready`, and every file naming SETPAT, WAITPAT, POLLPAT, JPAT, JNPAT, WAITXMT, POLLXMT, JXMT or JNXMT.
No WAITXMT, POLLXMT, JXMT or JNXMT code example exists in the served YAML. `deliverables/documents` has no example either (only a changelog line, p2-assembly-language-manual-changelog.md:48, :213, which are generic).

**PAT: level wording (contradicted by D1, D2)**
- `language/pasm2/setpat.yaml:16-17`: "is cleared on SETPAT and is then set whenever the selected condition holds - the four cases:"
- `language/pasm2/pollpat.yaml:10-13`: "After a SETPAT D,S the pin-pattern-detected event flag is set whenever the condition selected by the C and Z flag values when SETPAT executed holds: ..."
- `language/pasm2/pollpat.yaml:37`: source line quoting the manual, "the flag is set whenever the masked input pins match or don't match the pattern described by a previous SETPAT" (a provenance quotation, and the same class)
- `language/pasm2/waitpat.yaml:26-30`: the same sentence as pollpat.yaml
- `architecture/event_system.yaml:122`: `set_by: "After SETPAT: (INA & D) != S with C=0, Z=0; (INA & D) == S with C=0, Z=1; ..."` (a level reading by omission)
- `architecture/event_system.yaml:283-286`: "event set whenever (INA & D) != S" and the three other C/Z lines
- `language/pasm2/concepts/event_interrupt_config.yaml:127`: "the flag is then set whenever (INA & D) != S (C=0, Z=0), ..."
- **Examples relying on it**: `architecture/event_system.yaml:332-340` ("Wait for INA[7:0] == $A5" `SETPAT mask, pattern` then `WAITPAT`) and `:288-290` (`usage_example`): under D1, if INA already equals the pattern at SETPAT the WAITPAT does not return until the next entry into it (PA1, PA4 r1-r2 show the flag clear). Also `:340` "' Wait for (INA & mask) == pattern" and `:329-330` "SETPAT sets the pattern first, then WAITPAT waits for the match".
- Neutral wording, not contradicted: `jpat.yaml:6-8`, `jnpat.yaml:7-9`, their source lines `:59` ("set by SETPAT's match or mismatch condition"), `pollpat.yaml:38`, `waitpat.yaml:46`, `getbrk.yaml:45` ("D[08] pin pattern match occurred"), `architecture/interrupts.yaml:99-100,331`, `architecture/event_system.yaml:37,48`, `language/spin2/symbols/spin2-builtin-symbols-complete.yaml:1790`.

**XMT: "ready for a new command" (contradicted by D3, D4)**
- `language/pasm2/pollxmt.yaml:9-10`: "The streamer-empty event flag is set whenever the streamer is ready for a new command."; source lines `:35`, `:36`
- `language/pasm2/waitxmt.yaml:26-27`: the same sentence; source line `:45`
- `language/pasm2/jxmt.yaml:6-7`: "The flag is set whenever the streamer is ready for a new command."; source line `:59`
- `language/pasm2/jnxmt.yaml:8-9`: the same; source line `:59`
- `language/pasm2/xcont.yaml:46`: "WAITXMT: Wait for the streamer-empty event (set whenever the streamer is ready for a new command)"
- `architecture/event_system.yaml:39` ("streamer command buffer empty, ready for a new command"), `:131-132` (`name: "streamer command buffer empty"`, `set_by: "The streamer being ready for a new command"`)
- `language/pasm2/concepts/event_interrupt_config.yaml:98`: `10: "Streamer is ready for another command, established by XINIT/XZERO/XCONT"`: "established by XINIT" is contradicted (a lone XINIT raised nothing; XINIT is not an establisher of the flag)
- `architecture/interrupts.yaml:108` ("10 = streamer ready for another command"), `:338-339` (name `XMT-streamer-ready`, "Streamer ready for a new command (event 10)")
- `architecture/streamer/overview.yaml:200`: `EVENT_XMT: "Ready for new command (event 10)"`
- `language/pasm2/getbrk.yaml:43-44`: "D[10] streamer ready to accept a new command"
- `language/spin2/symbols/spin2-builtin-symbols-complete.yaml:1806`: "Streamer command-empty event": a name, not contradicted by D3, and compatible with D4 read as an event

**XCONT/XZERO "waits" (D5; X-C, X-E, X-F, X-F2 stall 2, X-D stall 249)**
- `language/pasm2/xcont.yaml:36`: "Waits for the prior command's last clock cycle; if the streamer count has already run down to 0 it proceeds at once. If the prior command used count $FFFF (perpetual), it waits only for the next NCO rollover, ..." contradicted as an instruction wait: behind a 256-rollover XINIT with ~250 clocks still to run the XCONT returned in 2 clocks (XC), as it did behind a perpetual XINIT at a stopped NCO (XE). Correct reading: the *command* is issued at the prior command's last clock; the cog waits only when the buffer is occupied (XD, 249 clocks).
- `language/pasm2/xzero.yaml:32-37`: the same wording for XZERO. XZERO was measured only on an idle streamer (XF2: 2 clocks), not behind a running command.
- `architecture/streamer/overview.yaml:100, 105` (`purpose: "Issue command on final NCO rollover (waits) ..."`), and `:129-133` (perpetual: "A new XZERO/XCONT command then waits only for the next NCO rollover", the NCO-0 case XE shows the instruction returned in 2 clocks, the command waiting in the buffer).
- `language/pasm2/xcont.yaml:12,44`, `xinit.yaml:72-73`, `xzero.yaml:12,47` ("Buffer new streamer command to be issued on final NCO rollover of current command"): not contradicted (it describes the buffered command).

## 8. Anything unexplained, and not checked

Unexplained (recorded, not chased):
1. **XD's missing handover flag**: no flag at the first loop sample (271), 10 clocks after the take-over at 261, then a rise at ~1280. Two mechanisms fit (see §3.3 point 3); the data separate neither.
2. **Constant `$0E` background** in every `g0`/`gX`/`gP` (bits 1-3 = CT-passed flags per SD:2581-2583): no `ADDCT` runs in this rig. P-I's snapshot was `$0070` (bits 4-6); the rigs differ, and the cause of the difference is not established. No reading here uses those bits.
3. **SE1 persistence** across worker runs (bit 4 follows P0 rises in PA3-PA8 and PG): the cog id is not printed.
4. **Rise time within a 28-clock sample interval** (XC, XE, XF, XF2): only "by the first sample" is known. The XC/XD cross-arm bound (242, 270] uses tend from a different arm.

Not checked:
- The `pnut-ts` version that built the `.bin` (the log prints none; v1.55.10 is the version installed now).
- That the downloaded bytes equal the file on disk (size 19,322 and checksum SUCCESS in the log, the on-disk SHA-256 equals the dispatch; no download hash).
- The worker's run-time guards (AND/ANDN of masks and mode words): in the source, not shown by the log.
- Whether the arms' repeat identity (all three repeats equal to the clock) means a deterministic rig or a shared state reused between runs: each worker is a fresh `COGINIT`, but the SE1 observation shows some state crosses runs.
- No project gate, `EF-INDEX.md` row, ledger entry or register entry was written. This file is the only change.
