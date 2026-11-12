# P-P event premises: design (PAT and XMT event flags)

Rig: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2`
Specification: `event-premise-design.md` §3 (this folder). Why the probe exists: that file's §1 and §2.
SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`.
Rig standard: `engineering/ingestion/AUTHORITATIVE-SOURCES.md` §1.5.2.

## 0. Pins, safety, budget
- Pins: **P0, P1 (INA bits 0, 1) and P32 (INB bit 0) only**, all on the bench free list. The worker drives
  every pin it reads (DIR = 1). In PA11, cog 0 drives P0 and the worker never sets DIRA/OUTA bit 0.
- Guards: `pins_ok()` checks the pin constants, the PAT table (start/toggle masks within OUTA[1:0] and
  OUTB[0], PA11 never names OUTA bit 0), the streamer mode words (mode %0100, D[27:23] = 0, so no DAC and no pin
  output; SD:1327, :1421, :1439) and the record/register layout. If any check fails, nothing runs. At run time the
  worker ANDs the start and toggle masks, clears OUTA bit 0 when cog 0 drives P0, and ANDNs D[27:23] off
  every mode word.
- Restore: cog 0 runs PINCLEAR (DIR 0, WRPIN 0) on P0, P1 and P32 before and after every run and at the end.
  The worker also writes DIRA = DIRB = 0 and runs `XINIT #0,#0` before it reports.
- Clock: `_clkfreq = 200_000_000` and never changed. Bare board, nothing attached.
- DEBUG: every line is formatted in a hub buffer and printed by a single `debug(zstr_(@lbuf))`.
  **DEBUG data: 8 of 15 872 bytes** (the `DEBUG data:` line of the `pnut-ts -d -l` listing). `DEBUG_COGS = %0000_0001`.
- Banner `=== test-evidence-trust-pp-event-premises ===`. The last lines are `PINS: …`, then **`=== END ===`**,
  then `DEBUG_END_SESSION`.
- Run time: 23 arms × 3 repeats = 69 worker runs. The longest arm is XG, about 7 000 clocks (35 µs). PA11
  waits on cog 0's Spin2 service loop (tens of µs). Test time is well under 50 ms. About 105 output lines
  (about 15 KB) follow at 2 Mbaud. **Total: under 1 s.** Worst case, every run HUNG: 69 × 20 ms ≈ 1.4 s.
- Code: all worker code runs from cog RAM, loaded by `COGINIT COGEXEC_NEW` (image $000-$1B5, 438 longs).
  **No hub-executed case exists**, so the hub-phase rule has nothing to pair. No timed span contains a hub
  access: the RDLONG/WRLONG calls come before the preamble, in PA11's request/ack wait (outside the
  measured spans) and after the measurements.

## 1. Harness
- Supervisor (cog 0, Spin2). For each arm and repeat (`NREP = 3`, controls first):
  1. Fill the 32-long record with `$5E5E_5E5E` and write the arm and its PAT parameters.
  2. Clear `done` and PINCLEAR the pins (PA11: then `pinlow(0)`).
  3. Start the worker with `coginit(COGEXEC_NEW, @w_ent, @rec)`.
  4. Wait for `done` = `$0D0E_0D0E` with a **20 ms step limit** (`getct`). During PA11 the same wait loop
     serves REQ 1 → `pinhigh(0)`, ACK 1 and REQ 2 → `pinlow(0)`, ACK 2.
  5. On a timeout print `HUNG <arm> <rep>`; that arm is then NO READING.
  6. COGSTOP the worker, PINCLEAR, store the record.

  All verdicts are computed after all runs. The worker records raw values only.
- Worker preamble, the same for every arm. Flags other than INT, XRL, ATN and QMT survive a COGINIT.
  `XINIT #0,#0` (clears XMT XFI XRO, SD:1405, :2172-2189) · `SETXFRQ $8000_0000` (explicit, SD:1296) ·
  `MODCZ _clr,_clr` · `SETPAT #0,#0` (park: never true) · `POLLPAT` · `POLLSE1` · pin arms (controls, PA, PG)
  `DRVL` P0 P1 P32 (PA11: P1, P32) · `WAITX #32` · `GETBRK g0 WC` (CLEAN) · `JMPREL` on the arm.
- XMT GETBRK loop sample: GETBRK WC, GETCT, elapsed from t0, then `if_z FLE f_k,e` for bits 10, 11, 12, the
  first-sample time, the sample count and a compare against the window. Thirteen instructions, about 26 clocks.
  The loop period `p` = ⌈(e_last − e_first)/(n − 1)⌉ is computed and printed per run.
- Time classes: "<=40" = [0, 40+2p]; "~N" = [N−20, N+40+2p]; none = never seen.

## 2. Controls (each can fail) and what each can show

| Id | Construction | Pass | On fail | Shows |
|---|---|---|---|---|
| CTL-PIN | P0, P1, P32 each: DRVL/WAITX 32/TESTP, DRVH/WAITX 32/TESTP | lo %000, hi %111, all repeats | PAT family RIG FAIL | The pins are free and driven, and IN follows OUT within 32 clocks |
| CTL-SE | DRVL P0; SETSE1 %001_000000 (P0 rises, SD:2255); WAITX 16; POLLSE1; GETBRK gA; DRVH P0; WAITX 32; GETBRK gB; POLLSE1 WC → cS | gA.4 = 0, gB.4 = 1, cS = 1, all repeats | PAT family RIG FAIL | A pin transition reaches this cog's event logic. GETBRK WC shows an event bit before a POLL consumes it, and the POLL sees the same flag |
| CLEAN | g0 of every PAT/PG repeat | bit 8 = 0 | that arm RIG FAIL | No PAT flag survives the preamble into the arm |
| PIN premise | PAT: P32:P1:P0 at start, after toggle 1 and after toggle 2, equal to the table (PA11: no ack timeout). PG: %001 after the drive high, %000 in the keep-low build | all repeats | that arm RIG FAIL | The condition sequence (a, b, c) the column assumes really happened |
| PG/XG premise | g1 bit 8 (PG) / bit 10 (XG) = 1 | all repeats | that arm NO READING | The build raised the flag, so the consumer test has something to consume |
| CTL-XFI | X-A: f11 and f12 <= 40+2p; X-B: f11 ~1024 | all repeats, none hung | XMT family RIG FAIL | The streamer ran each command for its count at one rollover per clock, and GETBRK's bits 11 and 12 are as assumed |
| X-C f11 | f11 ~1280 | all repeats | X-C RIG FAIL | Both commands ran their counts (every hypothesis predicts this) |
| CTL-NCO0 | X-E: gE1 bits 11 and 12 = 0; f11 ~1024 after the SETXFRQ | all repeats | X-E NO READING | NCO 0 held the perpetual command, and the queued 1024 ran once the NCO started |
| REP | 3 repeats | PAT: signatures equal. PG/XG: summary and dt class equal. XMT: f10/f11/f12 within 2p of repeat 1 (none = none), the same f10/f11 classes, the same consistent set and the gated bit (X-N g0.10, X-E gE1.10, the rest gX.10) | that arm NO READING | The reading is stable and does not sit on a class edge |

A hung repeat makes its arm NO READING. A gated arm (RIG FAIL or NO READING) is left out of the verdict:
NO READING never counts toward a hypothesis.

### Flag-consumer traces (every path from the step that sets a control's flag to its read)
- **CTL-SE, SE1:** the preamble's POLLSE1 clears it, and SETSE1 clears it again while it configures. The WAITX and
  POLLSE1 then clear anything the arming raised, and gA must read 0. DRVH raises the flag, WAITX passes, gB is a
  GETBRK (no clear) and must read 1. The POLLSE1 WC is the first consumer after the rise. Nothing else on the path
  is an SE instruction.
- **CLEAN, PAT:** the preamble runs SETPAT #0,#0 and POLLPAT, then DRVLs under the park configuration (never true),
  then WAITX and GETBRK. No SETPAT, POLLPAT, WAITPAT, JPAT or JNPAT runs between the arm's SETPAT and r1. In
  each arm the only consumers are the step-2, step-4 and step-6 POLLPATs, and they are part of the signature.
  W_PINS (MOV, AND, TESTB INB, BITC) and W_TOG (XOR, or PA11's WRLONG/RDLONG/GETCT/CMP) touch no event.
- **PG, PAT:** each build starts with its own SETPAT (a clear) after the DRVL. Build 1 runs DRVH, W_PINS, then g1;
  nothing in between consumes. Build 2: JPAT is the consumer under test, then WAITX 32 and g3. Build 3: SETQ and
  WAITPAT. Build 4: JNPAT.
- **CTL-XFI, XFI/XRO:** X-A's and X-B's XINIT clears both (SD:2179-2189). After it only GETBRK, GETCT, TESTB, FLE,
  ADD, CMP and JMP run until the window ends. POLLXMT comes after the window and does not touch XFI/XRO.
- **X-C f11 / CTL-NCO0:** the XCONT is the last streamer instruction before the loop (X-E: then the SETXFRQ, which
  is not a clear of XFI per SD:2179-2182). Nothing consumes XFI inside the window.
- **XG, XMT:** each build starts with an XINIT (a clear). In build 1, POLLXMT c1 is the first consumer after the
  1500-clock wait; build 2 JXMT; build 3 WAITXMT; build 4 (lone XINIT) a GETBRK gn, then JNXMT.
- **XMT window, f10:** between the arm's last command and the end of the window, only GETBRK, GETCT, SUB, TESTB,
  FLE, ADD, CMP, JMP and CALL/RET run. The step-7 POLLXMTs come after the window, so the first consumer of bit
  10 is after every f10 sample.

## 3. PAT arms and pre-registered readings

Common sequence (PA1-PA11):
- 0: preamble; start levels; WAITX 32; pins0
- 1: TESTB sel WC; TESTB zsel WZ; SETPAT mask,match; WAITX 32; r1
- 2: POLLPAT → c1; WAITX 32; r2
- 3: toggle 1 (PA11: REQ 1, ack); WAITX 32; r3; pins1
- 4: POLLPAT → c2; WAITX 32; r4
- 5: toggle 2 (PA11: REQ 2); WAITX 32; r5; pins2
- 6: POLLPAT → c3

Signature (MSB first) = r1.8 c1 r2.8 r3.8 c2 r4.8 r5.8 c3.

| Arm | Port C Z, mask/match | Pins start→t1→t2 | Doc cond | H-P1 | H-P3 | H-P3r | H-P7 | H-P6 |
|---|---|---|---|---|---|---|---|---|
| PA1 | INA 0 1, 0/0 | none | T T T | `$FF` | `$00` | `$00` | `$00` | `$00` |
| PA2 | INA 0 0, 0/0 | none | F F F | `$00` | `$00` | `$00` | `$00` | `$00` |
| PA3 | INA 0 1, %1/%1 | P0 L→H→L | F T F | `$1F` | `$18` | `$03` | `$18` | `$00` |
| PA4 | INA 0 1, %1/%1 | P0 H→L→H | T F T | `$FB` | `$03` | `$18` | `$03` | `$00` |
| PA5 | INA 0 0, %1/%1 | P0 H→L→H | F T F | `$1F` | `$18` | `$03` | `$18` | `$00` |
| PA6 | INA 0 0, %1/%1 | P0 L→H→L | T F T | `$FB` | `$03` | `$18` | `$03` | `$00` |
| PA7 | INB 1 1, %1/%1 | P32 L→H→L, P0 L | F T F | `$1F` | `$18` | `$03` | `$18` | `$00` |
| PA8 | INB 1 1, %1/%1 | P32 H→L→H, P0 L | T F T | `$FB` | `$03` | `$18` | `$03` | `$00` |
| PA9 | INA 0 0, %11/%00 | P1:P0 %01→%11→%01 | T T T | `$FF` | `$00` | `$00` | `$1B` | `$00` |
| PA10 | INB 1 0, %1/%1 | P32 H→L→H, P0 L | F T F | `$1F` | `$18` | `$03` | `$18` | `$00` |
| PA11 | as PA3, cog 0 drives P0 | P0 L→H→L | F T F | `$1F` | `$18` | `$03` | `$18` | `$00` |

An arm's consistent set is the columns whose signature equals the reading. A signature in no column has an
empty set, so the verdict reads OTHER, see raw.

**PG.** The build is DRVL P0, WAITX 32, MODCZ _clr,_set, SETPAT #1,#1, WAITX 32, DRVH P0, WAITX 32. The steps:
- 1: g1 / POLLPAT c1 / WAITX 32 / g2 / POLLPAT c2
- 2: JPAT → jp / WAITX 32 / g3
- 3: SETQ CT+200 / WAITPAT WC → cw, dt = GETCT-to-GETCT minus the measured GETCT pair
- 4: keep-low build / JNPAT → jn

Summary = g1.8 c1 g2.8 c2 jp g3.8 cw jn.

| Reading | Summary, dt | Consistent set |
|---|---|---|
| LEVEL (H-P1 row) | `%11111101`, dt <= 10 | {P1} |
| CONSUMED, NOT RE-SET (H-P3/H-P7 row) | `%11001001`, dt <= 10 | {P3, P7} |
| NO READING (premise) | g1.8 = 0 (expected under H-P6, H-P3r) | excluded |
| OTHER | anything else | {} |

**PAT verdict:** the AND of the consistent sets of every arm read (PA1-PA11, PG), printed as `%P1 P3 P3r P7 P6`.
One bit → `READING H-Px`; zero → `OTHER, see raw`; several → `UNRESOLVED`. No arm read → `NO READING`.
CTL-PIN or CTL-SE failed → `RIG FAIL`.

## 4. XMT arms and pre-registered readings

All arms use mode `$4000`, with no DAC and no pin. Common sequence: GETCT pair; t0; the arm's commands, each
XCONT/XZERO between GETCT s0 and GETCT s1 (stall = s1 − s0 − pair); gX; the loop; then gF, POLLXMT cP1, WAITX
32, gP, POLLXMT cP2, XINIT #0,#0.

| Arm | Commands | Window |
|---|---|---|
| X-N | none | 2000 |
| X-A | XINIT `$4000_0004` | 2000 |
| X-B | XINIT `$4000_0400` | 3000 |
| X-C | XINIT `$4000_0100`, XCONT `$4000_0400` | 3000 |
| X-D | X-C + XCONT `$4000_0004` | 3000 |
| X-E | SETXFRQ #0, XINIT `$4000_FFFF`, XCONT `$4000_0400`; WAITX 200, gE1, t0, SETXFRQ `$8000_0000` | 2000 |
| X-F | lone XCONT `$4000_0400` | 2000 |
| X-F2 | lone XZERO `$4000_0400` | 2000 |

| Arm, quantity | H-X0 | H-X1 | H-X2 | H-X4 | Consistent-set map |
|---|---|---|---|---|---|
| X-N f10 / g0.10 | <=40 / 1 | none / 0 | none / 0 | none / 0 | <=40 & 1 → %1000; none & 0 → %0111 |
| X-A f10 | <=40 | none | none | <=40 | <=40 → %1001; none → %0110 |
| X-B f10 | <=40 or ~1024 | none | none | <=40 | <=40 → %1001; ~1024 → %1000; none → %0110 |
| X-C f10 (gX.10 = 0) | ~256 | ~256 | ~1280 | ~256 | ~256 → %1101; ~1280 → %0010 |
| X-E f10 (gE1.10 = 0) | <=40 | <=40 | ~1024 | <=40 | <=40 → %1101; ~1024 → %0010 |

The sets are printed `%X0 X1 X2 X4`. Any other class, or a gated bit set where the table needs 0, gives an
empty set.

**XMT verdict:** the AND over X-N, X-A, X-B, X-C and X-E as read: `READING H-Xn` / `OTHER, see raw` / `UNRESOLVED` /
`NO READING`. CTL-XFI failed → `RIG FAIL`.

**Characterization (not in the verdict), pre-registered readings:**
- **X-D.** f10: `~stall-end` = [tend−20, tend+40+2p] with tend = s3 − t0 / `~1280` / none / other. f11 class.
  stall2 and stall3: IMMEDIATE (<= 4) or WAITED, with clocks. Expected: stall2 IMMEDIATE, stall3 WAITED (≈250).
- **X-F, X-F2.** f10: none / <=40 / ~1024 / other. f11: <=40 / ~1024 / none / other. stall IMMEDIATE/WAITED.
- **X-C stall2 and X-E stall:** printed with the class. Expected IMMEDIATE.

**XG.** The build is XINIT `$4000_0100`, XCONT `$4000_0400`, WAITX 1500. The steps:
- 1: g1 / POLLXMT c1 / WAITX 32 / g2 / POLLXMT c2
- 2: JXMT → jx / WAITX 32 / g3
- 3: SETQ CT+200 / WAITXMT WC → cw, dt
- 4: lone XINIT `$4000_0100`, WAITX 1500, gn (printed), JNXMT → jn

Summary = g1.10 c1 g2.10 c2 jx g3.10 cw jn. `%11001001` with dt <= 10 → AS PREDICTED; g1.10 = 0 → NO READING;
else OTHER. XG is not in the verdict.

## 5. Hand traces of the analysis code (constructed records; p = 26 unless stated, so <=40 = [0,92], ~256 = [236,348], ~1024 = [1004,1116], ~1280 = [1260,1372])
- PA3 under H-P3: r1 `$0000_0070`, c1 0, r2 `$0070`, r3 `$0170`, c2 1, r4 `$0070`, r5 `$0070`, c3 0, giving
  sig `%00011000`. The table row is (`$1F`,`$18`,`$03`,`$18`,`$00`), so cm = `%01010`. pins %000 %001 %000
  against e0 = 0 and e1 = 0 ^ %001: pass. g0 bit 8 = 0. All three equal: READING.
- PA9 under H-P7: r3, c2, r5, c3 set, giving `%00011011` = `$1B` and cm `%00010`. AND with PA3's `%01010` gives
  `%00010`: **READING H-P7**. PA9 under H-P3 reads `$00`, so cm = `%01101`; AND `%01010` gives `%01000`:
  **READING H-P3**.
- H-P1 everywhere: PA1 `$FF` → `%10000`, PA3 `$1F` → `%10000`, PG `%11111101` → `%10000`: **READING H-P1**.
- H-P6 everywhere: PA2 `$00` → `%11111`; PA3 `$00` → `%00001`; PG g1.8 = 0 → NO READING (left out):
  **READING H-P6** from the PA arms alone.
- Varying: PA3 repeat 2 sig `$1F` gives agree 2 → NO READING (repeats disagree), and the arm is left out.
  Every arm left out → `VERDICT PAT: NO READING`.
- CLEAN fail: g0 `$0000_0170` → RIG FAIL (CLEAN). PIN fail: PA3 pins1 %000 → RIG FAIL (PIN premise). PA11 ackto 1 →
  the same.
- Family: CPIN hi %110 → `CTL PIN: FAIL` → every PA and PG line `RIG FAIL (family control failed)`, and the
  verdict `RIG FAIL`.
- PG with cw = 1: sum `%11001011`, cm 0 → `OTHER, see raw`, so the PAT verdict is `OTHER, see raw`. PG dtraw 6,
  pair 2 → dt 4, dt<=10 1.
- H-X1: X-N none/0 → `%0111`; X-A none → `%0110`; X-B none → `%0110`; X-C f10 262, gX.10 0 → `%1101`; X-E f10 10 →
  `%1101`. AND = `%0100`: **READING H-X1**.
- H-X2: X-C 1286 → `%0010`; X-E 1030 → `%0010`; AND = `%0010`: **H-X2**. H-X0: X-N f10 8, g0.10 1 → `%1000`, and
  the rest include X0, giving **H-X0**. H-X4: X-N `%0111`, X-A `%1001`, X-B `%1001`, X-C `%1101`, X-E `%1101`, giving
  `%0001`: **H-X4**.
- X-C f10 700 (other) or gX.10 = 1 → cm 0 → `OTHER, see raw`.
- CTL-XFI: X-A f11 none → `CTL XFI: FAIL` → every XMT arm `RIG FAIL (family control failed)`, verdict `RIG FAIL`.
- X-E gE1 `$0000_0800` → NO READING (premise / CTL-NCO0). X-C f11 900 → RIG FAIL (arm control).
- REP: repeat 2 f10 differs by 60 > 2p → NO READING. Class edge: repeat 1 f10 345 (~256), repeat 2 352 (other;
  differs by 7) → classes differ → NO READING.
- p: n 115, e1 10, eN 2998 → (2988 + 113)/114 = 27.
- X-D: tend 262, f10 270 → `~stall-end`; f10 1290 → `~1280`. ds1 4, pair 2 → stall2 2 IMMEDIATE; ds2 252 → 250 WAITED.
- XG: g1 `$0000_1C70`, c1 1, g2 `$0000_1870`, c2 0, jx 1, g3 `$1870`, cw 0, dtraw 6, pair 2, jn 1 → `%11001001`,
  dt 4 → AS PREDICTED. g1.10 = 0 → NO READING.

## 6. Where this build departs from §3 as written
1. **PA11 request points.** §3 says "writes req=1 after step 1". The rig issues REQ 1 at the step-3 toggle and
   REQ 2 at the step-5 toggle, which is where PA3 toggles. PA11's pre-registered signatures equal PA3's, and
   that holds only if the rise comes after c1 and r2.
2. **Record of 32 longs, not 24:** 4 header, 9 PAT parameters and 19 data longs.
3. **One RAW line per repeat**, not only repeat 1's raw values, so every repeat and every REP verdict can be
   re-derived. DEBUG data is unaffected (hub-formatted lines).
4. **WAITX 32 added** before PG g3, XG g3 and the XMT gP, each after a consuming JPAT/JXMT/POLLXMT. This matches the
   common PAT sequence's POLL/WAITX 32/GETBRK, so that a level sensor has time to re-set the flag before it is
   read.
5. **X-C f11 ~1280 is an arm control** (RIG FAIL), because every hypothesis predicts it.
6. **PG enters the PAT verdict** through the row map in §3. §3.3 gives PG hypothesis rows but does not say
   whether PG joins "every non-gated arm". XG stays out of the XMT verdict, as §3.4 lists the verdict arms.
7. **PIN premise covers all three pins**, not only the masked ones, because all three are driven to known levels.
8. **XMT REP is stricter:** the f10/f11 classes and the consistent set must also equal repeat 1's (the class-edge
   case in §5).
9. **CTL-XFI with a hung X-A or X-B repeat fails** (the control is not shown).
10. **X-D, X-F and X-F2 readings** are the classes in §4. The design gives expectations, not reading names.
11. **dt** = GETCT-to-GETCT minus the in-run GETCT pair (SETQ plus WAITxxx). **XG step 4** adds a
    non-consuming GETBRK gn before the JNXMT; it is printed only.
12. **File name:** the dispatch's `test-evidence-trust-pp-event-premises.spin2`, not §3's suggested
    `-event-premise-probe`.

## 7. Not checked
- Nothing was run. No hardware here.
- Whether a SETSE1 configuration survives a COGINIT. CTL-SE leaves SE1 = "P0 rises" in whichever cog it ran.
  Later arms' preambles clear the SE1 flag, and no reading other than CTL-SE's uses bit 4.
- The ≈26-clock loop period is from the instruction count. The rig measures and prints p in every run.
- H-P2 and H-P5 (refuted in `event-premise-design.md` §2.1) are not verdict columns, as in §3.3.

## 8. Run sheet
Load to RAM with DEBUG (`pnut-term-ts`, or PNut "Run with DEBUG"), with nothing attached. The run takes under 1 s.
Save the log; the run is complete when it ends with `=== END ===`.
