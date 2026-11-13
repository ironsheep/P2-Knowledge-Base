# P-G USB smart-pin mode %11011: design (Visit 2 and Visit 3)

Programs, both built with `pnut-ts -d` v1.55.12 (exit 0):

| Visit | Program (`engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/`) | `.bin` bytes | SHA-256 |
|---|---|---|---|
| V2 | `test-evidence-trust-pg-usb-status-start.spin2` | 30,138 | `400a8b7efc3d4c50e0beeb1f171a995a9d1a7d5a75250b7f0c3326767b98a1e0` |
| V3 | `test-evidence-trust-pg3-usb-d14.spin2` | 22,746 | `eef10240264095d8f2fb91bcecf03d9b0f3969c7a38f2c23ede8ef67c0e5edb4` |

(V2 round-3 build; V3 round-2 build, unchanged in round 3. Round-1 changes §8, round 2 §9, round 3 §10.)

Listings were built only in the builder's scratch directory; each `.bin` next to its source is byte-identical
to the listing build. The listings report 2 DEBUG records and 8 bytes of DEBUG data in each program.

## 0. Questions

| VO | Screen id (`need-screen.md`) | Question | Visit |
|---|---|---|---|
| VO-J-087 | G1 | Does error bit [6] set at an EOP SE0 of more than 2 or more than 3 bit periods? | V2 |
| VO-J-087 | G2 | Do status bits [3]..[0] set and clear at the documented J/K/SE0 durations? | V2 |
| VO-J-087 | G3 | Is one WRPIN covering both pins the same as one WRPIN per pin? | V2 |
| VO-J-088 | G5 | What does WXPIN D[14] do with the baud fixed (full/low-speed levels)? | V3; transmit levels also V2 (second observer, §5A; arbiter decision 2026-11-12) |
| — | G4 | SE1 arms | **CUT, not built** (screen: HM:1510 names SE1 illegal) |

## 1. Sources

SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; HM =
`engineering/ingestion/sources/p2-hardware-manual/p2-hardware-manual-text.txt`.

- **The conflicts.** G1: SD:4623 "[6] error … set on bit-unstuff error or EOP SE0 > 2 bit periods or SE1"; HM:1507
  "… EOP SE0 > 3 bits". G2: SD:4626-4629 ([3] steady state, set on 7 bit periods of no change; [2]/[1]/[0] "high
  when DP/DM state is" SE0/K/J); HM:1510-1513 ([3] SE1 in; [2] set on 1+ bits of SE0; [1]/[0] set on 7+ bits of
  K/J). G3: SD:4579 and SD:4593 (one WRPIN, both pins) against HM:1488 and HM:1493 ("configure them each via
  WRPIN"). G5: SD:4583 (D15 affects only the IDLE drive; host = 15k pull-downs), SD:4585 (D14 FS/LS IDLE levels,
  "exact opposite"; "the DP/DM electrical designations can actually be switched by swapping"), SD:4587 (D[13:0]
  baud), HM:1489, HM:1492.
- **What the rigs rely on.** WYPIN codes SD:4597-4605; one bit per state when followed by another, else the last
  state remains, SD:4610; DP IN high = buffer room, SD:4589, SD:4595, HM:1490, HM:1501; the receiver hears local
  output, SD:4614; the start sequence SD:4593; acknowledge takes two clocks to drop IN, SD:3847; RQPIN does not
  acknowledge, SD:3721, SD:3725; A selector relative −2 = %x110, SD:3742; 'A' drives IN in a non-smart mode,
  SD:3767; smart-mode TT %x0 = output disabled regardless of DIR, SD:3796; sniffer %0_11011_0, SD:4579, HM:1488.
- **Base results, rigs read before design.** EF-093 (`campaigns/2026-10-p2kb-close-out/tests/test-vo-f372-usb-wrpin-on-running-pair.spin2`):
  P0/P1 self-sensing, WXPIN `$CF5C`; a driven J reads `%001`, K `%010`; its packet routine wrote SOP and bytes when
  the DP IN was high, after a WYPIN J and a 4,000-clock settle, and got `$A5 $5A $3C $C3` in 5 of 5. EF-102
  (`…/test-vo-j-035-usb-wxpin-on-running-pair.spin2`): `$CF5C` and `$81EB` packets GOOD; IDLE with nothing attached
  reads SE0, so packets must start from a driven J; the DP IN did not rise after a fresh DIRH (70 of 75) and did
  after a packet; "D[14] is not observable on a self-sensing pair". **Reused:** EF-102's two words, its start
  (DIRL, WRPIN `$76`, WXPIN, DIRH, 20,000 clocks, WYPIN J, 4,000 clocks), its packet bytes, its decode (SOP-in
  rising opens; toggle change = byte; first EOP-in rising closes); EF-093's DP-IN-paced writing; both rigs'
  one-measuring-cog / mailbox pattern, here split into feeder + sampler.

## 2. Pins and directions

| Pin | V2 | V3 |
|---|---|---|
| P0 DM, P1 DP | **drive**: USB host pair; plain high/low in MON | **drive**: USB host pair; plain high/low in CONT |
| P2, P3 | **read only**: mode off, TT %00, DIR low always, A = relative −2 (`CFG_MON $6000_0000`), so P2 IN = P0 pad, P3 IN = P1 pad. Routing reaches P0, P1 only. | **read only**: plain input (WRPIN 0, own read state, DIR low) in CONT and PAD; USB sniffer `$36` (TT %00) with DIR high in SNIFF only |
| Wiring | none (if the V3 jumpers are still on, nothing fights: P2/P3 stay inputs) | jumpers P0→P2, P1→P3 |

V3 fight guard (no two outputs through a jumper): P0/P1 are the only drivers. The only `DIRH` of P2/P3 is in the
SNIFF set-up, after a run-time `TEST q_,#$C0 WZ` (TT must be %00) and `CMP q_,#$36 WZ`, each branching to
`f_abort` (listing: both branches target cog $56 = `F_ABORT`); `consts_ok()` checks the same word at start (and that
the hub image's `sncfg_` equals it). Every teardown (`f_off`) does `DIRL #SNPAIR` before `WRPIN #0,#SNPAIR`
(listing `$FD648440` then `$FC0C0042`), so P2/P3 are never a plain pin with DIR high. No instruction writes OUT of
P2/P3. Cog 0's `PINCLEAR(P0 addpins 3)` (DIR 0, then WRPIN 0) runs before and after every run. A stopped worker
no longer drives (its DIR contribution goes). The samplers execute only RQPIN and read INA.

## 3. Engine (both programs)

- **Two fresh cogs per run.** Cog 0 writes the record, sets `T_GO = CT + 100,000`, starts the sampler, then the
  feeder (both `COGEXEC_NEW`), and waits 20 ms for both DONE marks; otherwise HUNG (both stopped, pins cleared).
- **Images.** Each image is exactly $1F0 longs (listing: `F_END`/`S_END` cog $1F0; `consts_ok()` checks
  `@f_end-@f_ent` and `@s_end-@s_ent`): code, data, explicit `long 0` registers (no `res`), then a fill of
  `$FD80_0001` = `JMP #\1` (verified in the listing), cog address 1 being a trap that writes `TRAPMARK` to the
  record and stops. Nothing but the image is loaded (COGINIT loads $000..$1EF); the LUT is data only.
- **Sampler.** Waits for `T_GO` (late → `LATE-S`), `GETCT st0`, a REP of 512 samples into LUT via `WRLUT
  ss_,PTRA++` (the documented PTRA form), `GETCT st1`, `SETQ2 #511` + `WRLONG 0,addr`. Bodies (listing): V2 /
  V3-PAD `RQPIN ss_,#0; SETBYTE ss_,INA,#2; WRLUT` = 6 clocks, + `WAITX #18` = 26; V3-SNIFF `RQPIN ss_,#2; RQPIN
  su_,#0; SETBYTE ss_,su_,#2; SETNIB ss_,INA,#6; WRLUT` = 10, + `WAITX #18` = 30.
- **Feeder.** Start, record A, WYPIN J, 4,000 clocks, record B (V2), wait `T_GO + LEAD` (300 / 1,600 clocks;
  late → `LATE-F`), `GETCT tw0`, then SYNC and STREAM:
  - Pacing (round 1, §8 B3): a selectable event, `SETSE1 #%001_000001` = "P1's IN rises" (SD:2255, listing
    `$FD64_8220`; SETSE1 clears the flag, SD:2242); WAITSE1 releases on the latched flag and clears it. EF-020
    measured which way a SETQ + WAITSE1 WC releases (C = 0 event first, C = 1 timeout first), not how many clocks
    the release takes.
  - SYNC (round 2, §9 B4): `SETSE1`, `WYPIN #3` (J on a J line), `GETCT sy_; MOV; ADD sb_; SETQ; WAITSE1 WC`
    (`$FD70_2824`), `sb_` = 70 clocks at baud 3932 / 540 at 491 (about 4 bits; chosen by the cadence word); a
    timeout (C = 1: the rise lost to the acknowledge, or none) retries, up to 3 tries, else `SYNC FAIL`. On release
    the first stream value is written 2 clocks later (`IF_C JMP` not taken, then `WYPIN`), then `GETCT srel_`;
    the release clocks (`srel_ − sy_`) are recorded per run.
  - STREAM (V2 listing cog $48..$4C, V3 $45..$49, each followed by `JMP #fe_hold`): `WAITSE1` (`$FD60_2824`); `WYPIN v_,#$40`; `ALTS`; `MOV`;
    `DJNZ n_,#.p` — 12 clocks per value with the flag already set. Rise to the end of the write = L1 (IN → event)
    + the WAITSE1 release + 2; the write reaches the transmitter after L2. None of L1, the release or L2 is
    documented or measured; the bit is 16 or 17 clocks at 3932 (133 or 134 at 491). A lost rise leaves WAITSE1
    waiting → HUNG; a late write stretches the previous state → STREAM (G1/G2) or STRT (G5/PAD) → unread.
    Stated non-result path: if the full-speed margin is short, FS G1/G2 read NO READING and the line
    `FS PACING: STREAM failures k of 75 …` names the cause; LS carries G1/G2 alone.
  - Then the line holds the last state (SD:4610) to `T_GO + 512 × cadence + 400`, record C (V2), pins off,
    results as one block, DONE last.

## 4. V2 arms (183 runs: 61 cells × NREP 3; the G5 cells are §5A)

Speeds: FS `$0000_CF5C` (16.667 clk/bit, cadence 6, window 3,072 clocks); LS `$0000_81EB` (133.476 clk/bit,
cadence 26, window 13,312). Streams (one value per bit; J 3, K 2, SE0 1):

| Cell(s) | Stream | Role |
|---|---|---|
| MON | — (P0/P1 plain, 8 patterns) | control: monitor routing |
| HWP ×2 speeds | `$80 $A5 $5A $3C $C3` (hardware packet, automatic EOP) | control: pair runs, trace decodes; prints auto-EOP SE0 length and [6] |
| UNSTUFF ×2 | J×12, sync KJKJKJKK, K×8 (unstuffed `$FF`), SE0×2, J×12 | control: [6] visible (bit-unstuff error, both documents) |
| G1 n ×2 | J×12, sync, `$A5` NRZI (K J J K J J K K), SE0×n, J×12; n = 1,2,3,4,5,8 | G1 |
| G2 K/SE0 n ×2 | J×12, X×n, J×12; n = 1,2,6,7,8,12 | G2 |
| G2 J n ×2 | K×12, J×n, K×12 | G2 |
| G3 BOTH / EACH-LU / EACH-UL / LOWER (FS) | hardware packet; start variant: one WRPIN on the pair / P0 then P1 / P1 then P0 / P0 only | G3 (LOWER = sensitivity control) |

The four start variants run the **same instructions** (conditional WRPINs not taken still cost 2 clocks), so timing
is identical.

### 4.1 Per-run measurements (cog 0, from the trace)

Sample = status[15:0] | INA[7:0]<<16 (bit 17 = DP IN, 18 = DM pad, 19 = DP pad). Pad runs: a one-sample %00/%11
between a J and a K run is a switching glitch merged into the next run (`glt`). J pad code `jc` = sample 0,
self-calibrated, same for every run of a speed.

- **G2**: `tin`/`tout` = first / after-last sample of the X run; `dS` = clocks to the bit's first set sample in
  `[tin, tout + 3 bits]`; `dC` = clocks from `tout` to its clear; `s3` = [3] at `tin−1`; `d3h` = clocks from `tin` to
  [3] set again inside the hold after a clear; `d3p` = the same from `tout`, within 12 bits. Classes, bits =
  clocks × baud / 65536: IMM ≤ 2.0, AT7 5.5..8.5, NEV none, OTH else.
- **G1/UNSTUFF**: `eSet` = [6] seen set at any sample from the SE0 start (UNSTUFF: from the first [6] = 0 after
  SOP-in) to the window end — the reading; `eFirst`; `eLast` = [6] at the last sample (printed: SD says only SOP
  clears it); EOP-in after the SE0; SE0 hold clocks.
- **HWP/G3**: bytes, EOP-in, auto-EOP SE0 clocks, [6] at the J after it and at the end; G3 adds records A
  (after DIRH + 20,000), B (after J + 4,000), C (end) as status + INA[3:0], and sync success.

### 4.2 Controls, premises and gates

| Gate | Pass condition | Fail → |
|---|---|---|
| MON | INA[3:2] and INA[1:0] = each of 8 patterns, every repeat | RIG FAIL, NO VERDICT for everything |
| RUN | cogs started and reported; no LATE, TRAP; `|tw0 − st0 − LEAD| ≤ 64`; `st1 − st0 − 512×cad ∈ [0,24]`; sync ok (G3: sync result is a field) | run unread (status printed) |
| PRE | sample 0 pad code %10/%01 and status bits 4, 5 clear (G3: bits 4, 5 only); `jc` = the speed's reference | run unread |
| STREAM | measured pad runs = intended runs (count, codes, inner runs round to their bit count, last ≥ its count) — the in-run proof of SD:4610 and of DP-IN pacing | run unread |
| HWP | `$A5 $5A $3C $C3` decoded, every repeat, per speed | that speed's G1/G2: NO VERDICT |
| G1-SOP | SOP-in before the SE0; first byte `$A5` (G1); [6] = 0 at the sample before the SE0 (G1) / at some sample after SOP-in (UNSTUFF) | run unread |
| G1-VIS | UNSTUFF SET, or some n ∈ {4,5,8} SET | G1 NO READING |
| G2-BIT0 | the cell's bit = 0 two samples before `tin` | run unread |
| CTL G2 | n = 12 cells: [2:0] = held bit alone at `tout−1`, = following state's bit alone at the last sample, all 9 runs | that speed's G2 RIG FAIL (count of unread runs printed) |
| G3-POS | BOTH decodes 4 bytes every repeat | G3 RIG FAIL |
| REP | a cell reads only when all 3 repeats read and agree; else NO READING (VARIES), with seen counts printed first | cell not counted |

### 4.3 Pre-registered readings and discriminators

| Question | Reading | Condition |
|---|---|---|
| G1 (per speed; n2, n3, n4 needed; n5, n8 must agree or be unread) | SD (> 2 BIT PERIODS) | n2 CLEAR, n3 n4 n5 n8 SET |
| | HM (> 3 BIT PERIODS) | n2 n3 CLEAR, n4 n5 n8 SET |
| | NONE UP TO 8 | n2..n8 CLEAR, UNSTUFF SET |
| G1 n1 (characterisation, round 1 SF1) | SET / CLEAR / NO READING | both allowed by both documents (a 1-bit SE0 then J×12 may be an unstuff error) |
| | OTHER / NO READING | anything else / a needed cell unread or G1-VIS failed |
| G2 [0] (J cells), [1] (K cells) | SD (FOLLOWS LINE) | IMM in every read cell |
| | HM (7+ BITS) | NEV at n1 n2 n6, AT7 at n8 n12, n7 AT7 or NEV |
| | OTHER / NO READING | else / no read cell among n1 n2 n6 or among n8 n12 |
| G2 [2] (SE0 cells) | SET WITHIN 2 BITS (SD and HM agree) | IMM everywhere, n1 read |
| | NEEDS MORE THAN 1 BIT | n1 NEV, n ≥ 2 IMM |
| | OTHER / NO READING | else / n1 unread |
| G2 [3] (all 18 cells) | SD (STEADY STATE) | every read cell: s3 = 1, d3p AT7, d3h AT7 (n ≥ 8) / NEV (n ≤ 6) / either (n = 7) |
| | HM-CONSISTENT (not steady state; SE1 not driven, SE1-in not shown) | every read cell: s3 = 0, d3h NEV, d3p NEV |
| | OTHER / NO READING | mixed / none read |
| G3 | SAME / DIFFERENT (fields and arm named on the verdict line) / NO READING (VARIES) | per arm, a field's value is used only when its 3 repeats read and agree. SAME: every field BOTH reproduces is reproduced and equal on both EACH arms (a field left out only for an unread EACH run stays "not compared"). DIFFERENT: an EACH arm's agreeing value differs from BOTH's. NO READING (VARIES: EACH-x field f varies while BOTH reproduces it): all EACH runs read, BOTH reproduces f, the arm does not, nothing DIFFERENT. NO READING (VARIES): an EACH arm has no comparable field (rounds 2, 3). Field 13, auto-EOP clocks, printed only |
| | + SENSITIVITY SHOWN / NOT SHOWN → NOT SEPARABLE | LOWER differs from BOTH in a read run / does not |
| | NOT COMPARABLE (field list) | a field that varies among BOTH's own repeats |
| Pad code at a driven J, per speed (characterisation) | SD:4585 AGREE / DISAGREE | FS J = %10, LS J = %01 |

Alternatives named per question: G1 SD vs HM vs neither; G2 instantaneous vs 7-bit-set (and SE1 vs steady for
[3]); G3 equal vs not, with a control that shows the observables can see a configuration difference.

### 4.4 Gate flags: every TRUE and FALSE assignment (lesson 4)

| Flag (method) | TRUE / set | FALSE / clear |
|---|---|---|
| `ok` (`mon_judge`) | `ok := TRUE` at entry | status not OK; a pattern mismatch |
| `monok` (`judge`) | `:= mon_judge()` | same |
| `hok` (`speed_judge`) | `hok := TRUE` | an HWP repeat unread or bytes wrong |
| `ctl` (`speed_judge`) | `ctl := TRUE` | an n = 12 run unread, or `F_CTL <> 1` |
| `F_CTL` (`analyse`) | `-(…both conditions…)` = 1 | = 0 |
| `vis`, `need`, `sd`, `hm` (`g1_verdict`) | the expressions | the expressions |
| `allclr` (`g1_verdict`) | `allclr := TRUE` | a cell not 0 |
| `sd`, `hm`, `shortr`, `longr` (`g2_bit_verdict`) | init / expressions | a read cell outside the model |
| `pos` (`g3_judge`) | `pos := TRUE` | a BOTH repeat unread or bytes wrong |
| `same` / `sens` / `comp` / `bad` (`g3_judge`) | `TRUE` / set on a LOWER difference / `TRUE` / set on an EACH unread | set on an EACH difference / `FALSE` init / a BOTH repeat differs / `FALSE` init |
| `st` (`run1`, `analyse`) | `ST_OK` | HUNG, NOCOG, TRAP, LATE-F, LATE-S, ORDER, CAD, SYNC FAIL |
| `prm` (`analyse`) | `prm := 0` per run | `|=` PB_PRE0, PB_JC, PB_STRM, PB_BITPRE, PB_SOP, PB_BYTE, PB_ECLR, PB_ROVF |
| `jref[sp]` | `-1` at start | the first valid run's code |
| feeder `flate_`, `sfail_` | `long 0` in the fresh image | `MOV …,#1` on late / 3 failed tries |
| sampler `slate_` | `long 0` | `MOV slate_,#1` on late |

### 4.5 Lessons 1–8 as applied

1. No hub-timed case is subtracted against another; not applicable.
2. Consumable flags: the DP IN. Traced: record B leaves it high (J taken, nothing acknowledged); SYNC's WYPIN
   acknowledges it; the first poll is 4 clocks later (SD:3847); a high seen then means a take after the
   acknowledge, i.e. just after a boundary. In the stream every WYPIN acknowledges and the next TESTP is 8
   clocks later. The sampler never acknowledges (RQPIN only). The status-change flag (P0 IN) is not used.
3. Premises proven in-run: monitor routing (MON), one bit per state and DP-IN pacing (STREAM, SYNC, HUNG), sampler
   cadence (CAD), cross-cog order (ORDER), receiver decode (HWP), [6] cleared by SOP (G1-SOP), the line-state bits
   at a 12-bit hold (CTL G2, where both documents agree).
4. Table 4.4.
5. Run-time comparisons: `tw0` and `st0` are CT values of one counter; `st1 − st0` against a clock count;
   `consts_ok()` compares hub addresses with hub addresses. No listing offset is compared at run time.
6. Section 3, *Images*.
7. Two cogs, structural: both wait on CT targets; ORDER fails a run whose stream start is not LEAD ± 64 after
   the sampler start; PRE fails a trace that does not start in the settled J; STREAM fails one that does not
   contain the whole stream through its last run.
8. No review text yet.

### 4.6 Hand traces (constructed records)

- **G2 FS K n6, SD.** Pads `%10`×105, `%01`×17, `%10`×390 → runs (2,0,105) (1,105,17) (2,122,390); intended
  [2,(1:6),(2:12)]; `nbits(102,3932)` = 6, `nbits(2340)` = 140 ≥ 12 → STREAM ok. `tin` 105, `tout` 122; K-in at
  103 = 0. K-in set at 106 → dS 6 → `d10` = 3 tenths → IMM. [3]: s3 1, cleared at 106, no set before 122 → d3h NEV;
  set at 142 → d3p 120 clocks → `d10` = 71 tenths → AT7. Code 121 = SD-like. HM version: K-in never set → NEV; [3]
  always 0 → s3 0, NEV, NEV → code 22 = HM-like.
- **G2 verdicts.** [0] v = IMM×6 → SD. v = NEV NEV NEV AT7 AT7 AT7 → HM. v = IMM NEV … → OTHER. v = NR NR NR
  IMM IMM IMM → NO READING. [2] v = NEV IMM×5 → NEEDS MORE THAN 1 BIT; v[0] NR → NO READING. [3]: 18 cells of
  121/111 → SD; 18 of 22 → HM; one of each → OTHER; all unread → NO READING.
- **G1.** e = 0 0 1 1 1 1 → SD; 0 0 0 1 1 1 → HM; all 0 with UNSTUFF 1 → NONE UP TO 8; 0 1 1 1 1 1 → OTHER;
  n3 repeats 1 0 1 → VARIES → cell line "seen SET in 2 of 3 read; VARIES -> NO READING", verdict NO READING
  (need fails). Repeated-identical record: three identical runs → cell value = that value. All-zero with UNSTUFF 0
  and n4..n8 0 → vis FALSE → NO READING.
- **G3.** All fields equal, LOWER F_NB 0 → SAME; SENSITIVITY SHOWN. EACH-UL F_BST differs → DIFFERENT. BOTH F_EJ
  differs between its repeats → field 14 NOT COMPARABLE, others compared. LOWER HUNG in all repeats → NOT SHOWN →
  NOT SEPARABLE. BOTH 0 bytes in one repeat → G3 RIG FAIL.
- **Controls.** MON repeat 2 pattern %10 read `%0110` → `(m>>2)&3` = 1 ≠ 2 → RIG FAIL, NO VERDICT. HWP-LS one
  repeat 3 bytes → LS NO VERDICT, FS still judged.

## 5. V3 arms (39 runs: 13 cells × NREP 3)

Driver words, baud field fixed within a pair: W0 `$CF5C` (D14 1, 3932, EF-102), W1 `$8F5C` (D14 0, 3932), W2
`$C1EB` (D14 1, 491), W3 `$81EB` (D14 0, 491, EF-102). Stream S5: J×12, K×12, SE0×12, J×12, `$80 $A5 $5A`.

| Cell | Set-up | Measured |
|---|---|---|
| CONT (first) | P0/P1 plain, 8 patterns; P2/P3 plain inputs | INA[3:0]; any miss → RIG FAIL, **nothing else runs** |
| PAD W0..W3 | P2/P3 plain inputs (the line through the jumpers) | `c0` (J code), STRUCT (J, K = c0^3, SE0, J), bit time = the hardware-timed SOP + `$A5 $5A` span (24 bits, half-samples) × cad / 48 (round 1; the written holds' figure prints as `bt10(holds)` only), IDLE code at the last sample, SOP 1-bit runs, driver self [2:0] 10 bits into its K and J holds |
| SNIFF W0..W3 × sniffer D14 1/0 | guarded sniffer on P2/P3, host, the driver's baud | sniffer [2:0] 9–10 bits into the driver's K and J holds and mid-SE0 (located from the sniffer's own SE0-in, which both documents agree follows SE0); sniffer decode of `$A5 $5A`; driver self [2:0] at J |

The 9–10-bit read points are where SD and HM both have the J/K bit set, so V2's open question (G2) cannot move a
V3 reading.

### 5.1 Gates (TRUE/FALSE: `cont_judge` `ok := TRUE` / FALSE on a status or pattern miss; `pk` expression;
`sniff_ok` `ok := TRUE` / FALSE on any condition; idle `ok := TRUE` / FALSE on a non-zero code; feeder `abort_`
`long 0` / `MOV abort_,#1` in `f_abort`; `F_STR` = `-(…)` 1 / 0)

| Gate | Pass | Fail → |
|---|---|---|
| CONT | P2 = P0, P3 = P1, each of 8 patterns (both polarities per pin, crossed jumpers caught by %01/%10), every repeat | RIG FAIL, stop |
| RUN | as V2, plus ABORT (sniffer guard) | run unread |
| STRT (round 1) | the written K, SE0, J holds equal within 2 half-samples | run unread (prm 8) |
| SOPS (round 1) | the 15 SOP + `$A5 $5A` runs and then the EOP SE0, each run's share of the span rounding to 1 1 1 1 1 1 3 2 1 2 2 2 3 2 1 bits | run unread (prm 16) |
| PADKNOWN | W0 and W3 PAD cells STRUCT = 1 | G5 RIG FAIL |
| SNIFFOK (round 1, D14-agnostic) | for W0 and for W3, some sniffer setting reads SE0 `%100` with J/K complementary (either way round) every repeat; and some SNIFF cell decodes `$A5 $5A` every repeat | every receive reading NO READING |
| SE0FOUND | sniffer SE0-in run ≥ 8 bits found, read points inside the window | run unread |

### 5.2 Pre-registered readings

| Reading | Condition |
|---|---|
| TRANSMIT per baud: EXCHANGED | c0(D14 0) = c0(D14 1) xor %11 (the SD:4585 reading) |
| UNCHANGED | c0 equal |
| OTHER / NO READING | STRUCT failed for a word / a cell unread |
| BIT TIME per word: BAUD FIELD / MOVED | measured within 3 % of 65536/baud / not (ratio ×1000 printed) |
| IDLE: %00 every word / OTHER | host pull-downs, D14 no effect (SD:4583) |
| KNOWN WORDS: SD:4585 AGREE / DISAGREE | c0(W0) = %10 and c0(W3) = %01 |
| RECEIVE per sniffer D14: the code it calls J; FOLLOWS D14 / IGNORES D14 / OTHER / NO READING | D14s 1 → %10 and D14s 0 → %01 / the same code for both / a read cell inconsistent, the words disagreeing, or the reverse of FOLLOWS / a word unread (or its c0 not a complementary J), or SNIFFOK failed |
| printed per SNIFF cell | DECODED / NOT DECODED; SELF J / SELF K / other |

Discriminator (VO-J-088): driven J/K levels with D14 = 1 vs 0 at a fixed baud — unchanged, or exchanged between DP
and DM — and whether the bit time also moves; the receive side shows whether D14 also sets the receiver's J/K
convention.

### 5.3 Hand traces

- PAD W0: runs (2) (1,33) (0,33) (2,34) then SOP 1-bit runs → STRUCT 1; bit time from the SOP span (round 1:
  the trace is in §8.3, 166 vs 166 → BAUD FIELD; the holds' 100×6×10/36 = 166 is now `bt10(holds)`, printed only). W1 c0 = 1 → EXCHANGED; c0 = 2 → UNCHANGED; c0 = 0 → STRUCT 0 → OTHER. W1 bt10 1334 vs 166 → MOVED,
  ratio 8036.
- SNIFF W0 s1: J `%001`, K `%010`, SE0 `%100` → `sconv` = c0 = %10. W0 s0: J `%010`, K `%001` → c0^3 = %01. W1 (c0
  %01) s1: J `%010` → %10. Four words agree → `rconv(1)` = %10, `rconv(0)` = %01 → FOLLOWS D14. Both %10 →
  IGNORES. One word disagrees → −4 → OTHER. SNIFFOK false → NO READING lines.
- CONT one read `%0110` at pattern %10 → RIG FAIL, program ends after `NO VERDICT`.

## 5A. G5 in Visit 2 (second observer of Visit 3's PAD)

**Why.** EF-102's statement that D[14] is not observable was scoped to a self-sensing pair with no other observer.
V2's relative −2 monitors read P0/P1's pads with no wiring, so V2 can read G5's transmit levels by a second,
jumper-free route. Any result is a new entry; EF-102 is not touched.

**Cells** `G5 W0..W3` (cells 57–60, run after G3): WXPIN W0 `$CF5C` (D14 1, baud 3932), W1 `$8F5C` (D14 0, 3932),
W2 `$C1EB` (D14 1, 491), W3 `$81EB` (D14 0, 491), the same words as V3's PAD. Start variant BOTH, the V2 engine
unchanged (cog layout identical; the stream loop is still cog $43..$49). Stream = V3's S5: J×12, K×12, SE0×12, J×12,
`$80 $A5 $5A`. Cadence, LEAD and window follow the baud field (6 / 300 / 3,072 at 3932; 26 / 1,600 / 13,312 at
491; at 491 the stream ends near 11,750 clocks, leaving about 60 IDLE samples).

**Measured per run** (pad codes %DP_DM from P2/P3, samples bits 19:18): `c0` = sample 0 (the driven J); STRUCT =
runs J, K = c0 xor %11, SE0 %00, J = c0, with c0 complementary; bit time = the hardware-timed SOP + `$A5 $5A` span
(24 bits, half-samples) × cadence × 10 / 48 (tenths of a clock; round 1, §8 B2), premises STRT (prm 256) and SOPS
(prm 512) as in V3; `bt10(holds)` = (K + SE0 + J run lengths) × cadence × 10 / 36, printed only; IDLE = pad code at the last sample (after the automatic EOP); one-bit SOP runs; own receiver
[2:0] 10 bits into the K and the second J hold; pad codes at record A (after DIRH + 20,000 clocks, before any WYPIN)
and record B (after the J write + 4,000). G5 runs have no PRE or JC premise — the J code is the reading — and a
failed sync makes the run unread (SYNC FAIL).

**Gates.** MON (as for every V2 reading; `judge` returns before G5 if it fails). **G5 CTL IDLE CHANGE**: on EF-102's
words W0 and W3, every repeat reads record A pad %00 (host IDLE: two 15k pull-downs, SD:4583; EF-102 read IDLE as
SE0) and record B a complementary code (%10 or %01): the monitors see a known idle level change. Fail → "VERDICT
G5-V2 … RIG FAIL (G5 CTL IDLE CHANGE) -- NO VERDICT". TRUE/FALSE: `gok := TRUE` at entry; `gok := FALSE` when a
W0/W3 repeat is unread, A ≠ %00, or B not %10/%01. `F_5STR` = `-(…)` 1 / 0. Idle `ok := TRUE` / FALSE on a non-zero
code. The D14-alone words' A and B pads are printed, not gated.

**Pre-registered readings** (printed at start; the same as V3's PAD):

| Reading | Condition |
|---|---|
| VERDICT G5-V2 TRANSMIT per baud: EXCHANGED | c0(D14 0) = c0(D14 1) xor %11 (the SD:4585 reading) |
| UNCHANGED | c0 equal |
| OTHER | a STRUCT failed for a word, or any other pair of codes |
| NO READING | a cell unread or VARIES |
| BIT TIME per word: BAUD FIELD / MOVED | within 3 % of 655360/baud tenths / not (ratio ×1000) |
| IDLE: %00 every word / OTHER | |
| KNOWN WORDS: SD:4585 AGREE / DISAGREE | c0(W0) = %10 and c0(W3) = %01 |

**Cross-check reading (analysis only, not a gate in either program).** For each of: TRANSMIT at 3932, TRANSMIT
at 491, c0 of each word, BIT TIME class of each word, IDLE, KNOWN WORDS — **V2 AND V3 AGREE** when V2's G5-V2
line and V3's G5 line give the same reading; **V2 AND V3 DISAGREE** (name the line) when both read and differ;
**NOT CROSS-CHECKED** when either side is a non-result. An AGREE means two observers (internal routing, and the
jumpered pads) give one answer; a DISAGREE is a finding to be explained before any entry is written, and neither
program's reading is accepted on its own for that line until it is.

**Hand traces.**
- *EXCHANGED.* W0 runs (2,0,52) (1,52,33) (0,85,33) (2,118,34) then SOP 1-bit runs …; c0 = %10, STRUCT = 1,
  bit time from the SOP span (§8.3) 166 vs 655360/3932 = 166 → BAUD FIELD. W1 runs (1,…) (2,…) (0,…) (1,…): c0 = %01,
  STRUCT = 1 (rc1 = %10 = %01 xor %11). Three equal repeats each → `cread` = %10 and %01 → cb = ca xor 3 →
  "EXCHANGED". IDLE %00 in all four → "IDLE %00 for every word". c0(W0) %10, c0(W3) %01 → AGREE. Gate: W0 and
  W3 A = %00, B = %10 / %01 → PASS.
- *UNCHANGED.* W1 reads c0 = %10 like W0 (D14 ignored on transmit) → cb = ca → "UNCHANGED".
- *OTHER.* W1 c0 = %00 (a driven J read as SE0) → STRUCT 0 → "OTHER (STRUCT failed for a word …)".
- *MOVED.* W1 bt10 = 1,334 (the bit time of baud 491 at baud field 3932) → |1334 − 166| × 100 > 166 × 3 →
  "MOVED ratio x1000 8036".
- *Gate fail.* W3 repeat 2 record A reads %01 (a level at host IDLE) → `gok` FALSE → RIG FAIL, no G5-V2 verdict;
  G1–G3 unaffected.
- *Cross-check.* V2 TRANSMIT 3932 EXCHANGED, V3 TRANSMIT 3932 EXCHANGED → AGREE. V2 UNCHANGED, V3 EXCHANGED →
  DISAGREE (TRANSMIT 3932). V3 stopped at CONT → NOT CROSS-CHECKED.

## 6. Hand-over facts for the run sheets

| | V2 | V3 |
|---|---|---|
| File | `tests/test-evidence-trust-pg-usb-status-start.spin2` | `tests/test-evidence-trust-pg3-usb-d14.spin2` |
| Bin | 30,138 bytes, SHA-256 `400a8b7e…7b98a1e0` | 22,746 bytes, SHA-256 `eef10240…c0e5edb4` |
| Pins | P0–P3; P0/P1 driven; P2/P3 read only (routing) | P0–P3; P0/P1 driven; P2/P3 read only |
| Wiring | nothing attached | jumpers P0→P2 and P1→P3, nothing else |
| Runs / output | 183 runs; about 750 lines (RAWP/RAWS/RAWD per run, then CTL, CELL, VERDICT lines, G5-V2 last) | 39 runs; about 150 lines |
| Run time | under 10 s including output | under 5 s |
| Hang limit | 20 ms per run (HUNG printed); no `=== END ===` within 60 s = a hang: power-cycle, send the last line | same |
| End | `=== END ===` then `DEBUG_END_SESSION` | same |
| Order | any; power-cycle not required | after V2 or alone; CONT first inside the program |

Output volume: Visit 1's largest log was 1,351 lines / 266 KB (`tests/logs/debug_261112-153305.log`); V2's
estimate is inside that.

## 7. Open risks for the reviewer

1. **FS stream margin (round 1, §8 B3).** The round-0 TESTP loop's worst case was 14 clocks from the rise to the
   WYPIN end, plus pin age and L1/L2, in 16/17-clock bits (the reviewer's figure, confirmed from the listing). The
   WAITSE1 loop ends the write 2 clocks after the release: rise to write end = L1 + release + 2, then L2 — all
   unmeasured. A shortfall stretches a state: STREAM (G1/G2) or STRT (G5/PAD) fails, the run is unread, the
   PACING lines count it; LS (133/134-clock bit) unaffected. Never a false reading; at FS a stated non-result path.
2. **DP IN per state write** (HM:1501) is documented, not measured. A lost rise → HUNG. Byte-level pacing is
   EF-093's measured method.
3. **Synthetic SOP.** G1 needs the receiver to accept a state-synthesised sync and byte (G1-SOP). If it does not,
   G1 at that speed is NO READING; G2 does not depend on it.
4. **UNSTUFF** holds K for 10 bits, which also clears SOP-in (SD:4625); if the receiver leaves the packet before
   flagging, G1-VIS rests on n4/n5/n8.
5. **Class boundaries.** A bit that sets after 3–5 bits reads OTH → OTHER (raw dS printed). The IMM class (≤ 2 bits)
   cannot separate "instant" from "after 1 bit" for [2]; both documents' [2] readings fall there.
6. **Pad-monitor vs status latency** is not calibrated; the BIT0 premise looks two samples back, and the classes
   leave ≥ 3.5 bits between IMM and AT7.
7. **G3 first-start effect.** EF-102 run 1 read `$4C` on its very first USB start only; G3 runs after 150+ starts,
   and a field varying among BOTH's repeats is NOT COMPARABLE.
8. **G3 LOWER** drives P1 low as a plain pin (OUT 0, DIR high, nothing attached); its sync is expected to fail.
9. **V3 sniffer pull-downs.** Whether a TT %00 USB pin applies the host 15k pull-downs is undocumented; at most two
   15k pull-downs in parallel on IDLE (PAD cells use plain inputs, so the IDLE reading is unaffected).
10. **V2 MON proves routing with plain pins**; in USB mode the routed pad view is confirmed only by PRE and STREAM
    (complementary codes that follow the stream).
11. **Two observers of G5's transmit levels.** V2 reads them through relative −2 routing (§5A), V3 through the
    jumpers. The routed view in USB mode rests on MON (plain pins) plus G5 CTL IDLE CHANGE and STRUCT; a routed
    path that inverted or delayed one pad would show as a V2/V3 DISAGREE in the cross-check, not as a gate failure.
12. **Coverage added beyond the VO text:** LS as a second speed in G1/G2; n = 8 (G1) and n = 12 (G2, the
    controls); G3's reverse order and LOWER; V3's second baud (491) and the sniffer D14 matrix; V2's G5 arm
    (arbiter decision).
13. **(Superseded by round 2, SF8.)** Round 1 made a stretched hold or a missing SOP pattern void the whole run, so
    one on W0/W3 could void PADKNOWN / the G5 gate. Since round 2 neither is a premise: a stretch is counted and voids
    only selfK/selfJ; a missing SOP pattern voids only that run's BIT TIME. PADKNOWN, the G5 gate, TRANSMIT, IDLE,
    KNOWN WORDS and RECEIVE do not depend on them. What remains: a SOPS miss in one repeat makes that word's BIT TIME
    VARIES → NO READING.

## 8. Round-1 changes (review `pg-review-1.md`)

Each finding was checked against the source and the listing before any change. Backups:
`.backups/…/test-evidence-trust-pg-usb-status-start.spin2.20261113-000619`, `…/test-evidence-trust-pg3-usb-d14.spin2.20261113-000618`,
`…/pg-design.md.20261113-000620`.

### 8.1 Dispositions

| Item | Verified | Disposition |
|---|---|---|
| B1 (V3 layout check) | yes: `R_FLATE` 11 + `NFRES` 13 = 24 ≠ `R_FTRAP` 29, so `consts_ok()` fails and nothing runs | **Accepted.** Tail renumbered from `R_FLATE + NFRES` (`R_FTRAP` 24 … `R_STRM` 29). New like-with-like checks in both programs: the record block bounds against each other, and each cog-register block's hub-address difference against its record-index difference × 4 (byte offset vs byte offset). Proof in §8.3. |
| B2 (G5 bit time from written holds) | yes: `F_5BT`/`F_BT10` came from `rl[1]+rl[2]+rl[3]`; STRUCT checks codes only | **Accepted** in V2 and V3. Bit time = the hardware-timed SOP + `$A5 $5A` span (24 bits) only; premise SOPS checks that span's 15-run pattern by shares (no baud assumed); premise STRT checks the written K/SE0/J holds equal within 2 half-samples. Lengths use boundary estimates (half-samples; a merged glitch sample is the boundary) — with plain sample counts a glitch-started 12-bit run reads 2 samples off its neighbours and would fail a 1-sample tolerance falsely. The holds' figure prints as `bt10(holds)`, never judged. No G5 reading now depends on a written hold's length, so V2 and V3 cannot agree on a stretch artefact. |
| B3 (FS write margin) | yes: TESTP loop worst case 6 (miss) + 2 + 2 = 14 clocks rise-to-write-end, plus pin age and L1/L2 | **Accepted, option changed.** The JNP loop is **rejected**: no ingested source documents JP/JNP (the v35 CSV lists encodings `1011110 1LI` / `1011111 0LI` as "<empty>"; the served KB has no key), so it would be an unproven premise. The event wait was the reviewer's alternative and is used: SETSE1 pin-rise (SD:2255) + WAITSE1; SYNC uses SETQ + WAITSE1 WC, whose release direction (C = 0 / C = 1) EF-020 measured — not its release latency (corrected in round 2, N14). Steady loop 12 clocks, write ends 2 clocks after release. A per-speed `PACING` line (STREAM failures k of 75, HUNG count, record-B DP IN high count) and a G5/PAD PACING line (STRT, SOPS counts) are printed. The header states the FS non-result path. |
| SF1 (G1 n1) | yes: a 1-bit SE0 then J×12 can be 12 NRZI 1s in-packet → unstuff error under both SD:4623 and HM:1507 | **Accepted.** n1 removed from `sd`, `hm` and `allclr`; printed as `G1 n1 (characterisation …): SET / CLEAR / NO READING`. |
| SF2 (KNOWN WORDS on a non-result) | yes: `cread` VARIES/NOREAD printed DISAGREE | **Accepted** (V2, V3): either cell negative → NO READING. |
| SF3 (IDLE on a non-result) | yes | **Accepted** (V2, V3): negative → NO READING; OTHER only for a read code ≠ %00. |
| SF4 (V3 RECEIVE codes) | yes: −1/−4 conflated | **Accepted.** `SX_NR` (−1: a cell unread or varying, or the word's c0 not a complementary J) and `SX_INC` (−4: read but not SE0 %100 with complementary J/K, or the words disagree), printed as NO READING / OTHER separately; pre-registered in the header. |
| SF5 (SNIFFOK presupposes the answer) | yes: matched cells had to read J as %001 | **Accepted, gate shape modified.** The reviewer's example requires a decode per word; a D14-blind sniffer may not decode the reversed-polarity SOP of one of the two words, which would again make a reading unreachable. The gate is: for W0 and for W3, some sniffer setting reads SE0 %100 with J/K complementary (either way round) every repeat; and some SNIFF cell anywhere decodes `$A5 $5A` every repeat (the receiver works). Trace in §8.3. |
| SF6 (G3 field not named) | yes | **Accepted**: the verdict line lists the differing field numbers per arm (EACH-LU / EACH-UL) with a field legend. |
| SF7 (`HM (SE1 IN)`) | yes: SE1 never driven | **Accepted**: `HM-CONSISTENT (not steady state; SE1 not driven, SE1-in not shown)` in the header, the printed predictions and the verdict. |
| N1 (TRAP unreachable) | yes | **Adopted**: on a timeout, a set trap mark makes the status TRAP (both programs). |
| N2 (G3-POS bytes 0, 3 only) | yes | **Adopted**: all four bytes. |
| N6 (V3 read-point comments) | yes: integer `spb10` 16 / 44 | **Adopted**: comments and header say ≥ 9.6 / 9.1 bits into K, ≥ 8.4 / 8.8 into J. |
| N7 (dead locals) | yes | **Adopted.** |
| N10 (record B DP IN) | yes | **Adopted** on the PACING line. |
| N4 (MON vs jumpers left fitted), N5 (closing CONT), N12 (`jref` from one run) | — | **Not adopted.** N4: no reading changes either way (pad levels are pad levels; P2/P3 never drive in V2); the run sheet carries "no jumpers in Visit 2". N5: STRUCT/PADKNOWN catch a lost jumper on the readings that matter. N12: a bad first run only voids later runs (PB_JC), never makes a reading. Recorded for the reviewer. |
| N3, N8, N9, N11, N13 | — | Notes; no change. |

### 8.2 Run time and output

Run counts unchanged: V2 183 runs, V3 39. Per run the feeder hold windows are unchanged and the new analysis is a
few loops over ≤ 20 runs, so the run time is unchanged (V2 under 10 s, V3 under 5 s). Output: V2 +5 lines
(a `PACING` and a `G1 n1` line per speed, and one `G5 PACING` line), V3 +1 (`PAD PACING`).

### 8.3 Hand traces (round 1)

**Superseded in part (round 3, N19).** The B1 and SF1 traces still hold. The B2 traces' outcomes ("`PB_STRT` → the
run is unread → … NO READING" and "`PB_SOPS` → unread") describe round-1 behaviour: since round 2 there is no
`PB_STRT`/`PB_SOPS`; a stretch sets `F_STRF`/`F_5STRF` (counted, selfK/selfJ voided) and a missing pattern sets
`F_SOPF`/`F_5SOPF` (that run's BIT TIME NONE). The current traces are §9.3 (SF8) and §10.3. The half-sample and
span arithmetic below is unchanged. The SF5 trace still holds.

- **B1, V3 `consts_ok()` passes** (values from the `pnut-ts -d -l` listing of the round-1 build):
  `R_BUF` $5D + `NSAMP` $200 = $25D = `REC_N`; `R_FLATE` 11 + `NFRES` 13 = 24 = `R_FTRAP` ($18); `R_KIND` 2 + `NHDR` 9
  = 11 = `R_FLATE`; `R_M0` 16 + `NMON` 8 = 24; `R_FTRAP` + 2 = 26 = `R_SLATE` ($1A); `R_SLATE` + 3 = 29 = `R_STRM`
  ($1D); `R_BUF`×4 = 372 < 512. Registers (hub offsets): `p_hold_` $31C − `p_kind_` $2FC = $20 = (10 − 2)×4;
  `m0_` $334 − `flate_` $320 = $14 = (16 − 11)×4; `abort_` $330 − `flate_` = $10 = (15 − 11)×4; `strm_` $354 − `m0_`
  = $20 = 8×4; `st1_` $9DC − `slate_` $9D4 = 8 = (28 − 26)×4. Images: $888 − $C8 = $7C0 and $1048 − $888 = $7C0 =
  $1F0×4; `F_ENT` $C8 and `S_ENT` $888 are long-aligned; `sncfg_` holds $36. The other terms were evaluated by the
  reviewer and are unchanged. Every term TRUE → CONT runs. (V2, same build round: 10 + 18 = 28 = `R_FTRAP`;
  20 + 8 = 28; 28 + 2 = 30 = `R_SLATE`; 30 + 3 = 33 = `R_STRM`; $61 + $200 = $261 = `REC_N`; `p_hold_` − `p_kind_` =
  $1C = 7×4; `m0_` − `flate_` = $28 = 10×4; `c_in_` − `flate_` = $24 = 9×4; `strm_` − `m0_` = $20; `st1_` − `slate_` =
  8 = 2×4; images $7C0 each.)
- **B2, a stretched bit at baud 3932, cadence 6.** W1 runs (2,0,52) (1,52,36) (0,88,33) (2,121,34) …, no glitch
  flags: `hlen(1)` = (2·88 − 1) − (2·52 − 1) = 72, `hlen(2)` = (2·121 − 1) − 175 = 66 → |72 − 66| = 6 > 2 → `PB_STRT`
  → the run is unread → W1's cell NO READING → `TRANSMIT 3932 … NO READING`, `BIT TIME W1 = NO READING`, and
  `G5 PACING: … stretched hold 1`. Round 0 would have printed bt10 = (36 + 33 + 34)×60/36 = 171 → `MOVED ratio
  x1000 1030`. **No stretch, with a glitch:** (1,52,34, rg 1) (0,86,33) (2,119,34) (1,153,…): `bnd` 104, 171, 237, 305
  → `hlen` 67, 66, 68 → differences 1, 2 → passes. **SOP span:** `bnd(4)` = 305, `bnd(19)` = 439 → s = 134
  half-samples; a 3-bit run of 17 half → (17·48 + 134)/268 = 3; a 1-bit run of 6 → 1; a 2-bit run of 11 → 2; all 15
  match → bt10 = 134·6·10/48 = 167 vs 166 → BAUD FIELD. **Early EOP** ($5A late, EOP after $A5): sync + $A5 are runs 4..14,
  so run 15 is SE0 where the pattern needs J (k = 11) → `sopspan` returns NONE → `PB_SOPS` → unread, never a
  16-bit span read as MOVED.
- **SF1.** FS e = n1 1, n2 0, n3 1, n4 1, n5 1, n8 1: round 0 `sd` needed `agree(e[0], 0)` → OTHER. Now `sd` = n2 0,
  n3 1, n4 1, n5/n8 agree → **SD (> 2 BIT PERIODS)**, and the line `FS G1 n1 (characterisation …): SET (an unstuff
  error after a non-EOP 1-bit SE0, or an EOP error)`.
- **SF5, transmit EXCHANGED with a D14-blind receiver.** c0: W0 %10, W1 %01, W2 %10, W3 %01. Every sniffer calls %10
  J. W3 s0 reads J `%010`, K `%001`, SE0 `%100`: round 0's SNIFFOK required `%001` → FAIL → NO READING. Now
  `sline_ok(W3 s0)` is TRUE (complementary), `sline_ok(W0 s1)` TRUE, W0 s1 decodes → PASS. `sconv`: W0 s1 → c0 =
  %10; W1 s1 (J `%010`) → c0 xor %11 = %10; W2 → %10; W3 → %10; the same for s0 → `rconv(1)` = `rconv(0)` = %10 →
  **IGNORES D14**. Mirror world, transmit UNCHANGED (W2 = W3 = %10) with a receiver that follows D14: s1 calls %10 J
  in all four, s0 calls %01 J (reads `%010` at %10 pads) → **FOLLOWS D14**. Both are reachable in either transmit
  world. A read cell with SE0 not %100 → `SX_INC` → OTHER; an unread cell → `SX_NR` → NO READING.

### 8.4 Lesson 2 under the new pacing

The SE1 flag is the consumable. Traced: `SETSE1` clears it while the DP IN is high (record B's J take, nothing
acknowledged), so no rise is pending; `WYPIN` J acknowledges, IN drops 2 clocks later (SD:3847), and the J's take
raises IN → the flag → `WAITSE1 WC` releases with C = 0 and clears the flag. If the take coincides with the
acknowledge and no rising edge forms, the SETQ timeout releases with C = 1 → retry from `SETSE1`. In the stream each
release clears the flag; the WYPIN puts a value in the empty buffer so IN stays low until that value's take, which is
the next rising edge. The sampler still executes only RQPIN and INA reads.

## 9. Round-2 changes (review `pg-review-2.md`)

Each finding was checked against the round-1 source and listing first. Backups:
`.backups/…/test-evidence-trust-pg-usb-status-start.spin2.20261113-003134`, `…/test-evidence-trust-pg3-usb-d14.spin2.20261113-003135`,
`…/pg-design.md.20261113-003136`. The reviewer's rulings are taken as given: SETSE1 clearing a pending flag is
documented (SD:2242) and needs no in-run proof; the SF5 gate stands; the V3 jumper guard is unchanged (re-read in the
round-2 listing: `TEST q_,#$C0 WZ` and `CMP q_,#$36 WZ` each `IF_NZ JMP` to cog $61 = `F_ABORT`, then `DIRL`/`WRPIN`/
`WXPIN`/`DIRH #$42`; `f_off` untouched).

### 9.1 Dispositions

| Item | Verified | Disposition |
|---|---|---|
| B4 (SYNC timeout 2,000 clocks) | yes: a timed-out first try starts the stream ≥ 2,000 clocks late; FS G1 n4's 44 bits then end near 3,033 of 3,072, so its last J run is short → STREAM fails | **Accepted.** Bound per baud, from the listing timing: after the SYNC `WYPIN` come `GETCT sy_` (+2), `MOV`, `ADD sb_`, `SETQ` (6), so the wait starts 8 clocks after the WYPIN and times out at `sy_ + sb_`. A take is due at the next NCO boundary (≤ 1 bit after the WYPIN) plus L1/L2. `sb_` = 70 (4.2 bits of 16.67) at 3932, 540 (4.05 bits of 133.48) at 491, selected by the cadence word (`MOV sb_,##540; TJNZ p_cad_; MOV sb_,#70`, listing `$FF00_0001 $F605_E81C`, `$FB9D_3801`, `$F605_E846`). Two failed tries cost about 2 × (70 + ~18) ≈ 176 clocks at 3932 and 2 × (540 + ~18) ≈ 1,116 at 491 (corrected in round 3, N17: the try-to-try path is `sb_` + 16 + the WAITSE1 exit). Tightest window: LS G5 — first state by about T_GO + 3,001 + L2, EOP J ends by about T_GO + 13,012 + L2, the last sample reflects about T_GO + 13,287, so about 275 clocks (≈ 10 samples) of IDLE remain, ≈ 5 samples if L2 costs a boundary (round 3, N17; the round-2 "≈ 12,850, 17 samples" left out the ~16 clocks before SYNC and the bit between the J's take and the first state). 540 at 491 is 4.05 bits and 70 at 3932 is 4.2 bits; a genuine take is due within 1 bit (2 if L2 misses a boundary), so both bounds leave ≥ 2 bits of slack. The PACING lines now print, per speed (V2) or baud (G5, G3, V3 PAD+SNIFF): runs retried and released, SYNC FAILs, release clocks min..max. |
| N15 (release time) | — | **Adopted.** `GETCT srel_` after the v0 WYPIN, `SUB srel_,sy_` at `fe_hold` (`TJZ` skips it when nothing was released); record long `R_SREL` (V2 28, V3 24) at the end of the feeder block, checked like the others (`@srel_ − @m0_ = NMON×4`, `@strm_ − @srel_ = 4`). Corrected in round 3 (N18): by the instruction path (`MOV`, `ADD`, `SETQ`, `WAITSE1`, `IF_C JMP` not taken, `WYPIN`, `GETCT srel_`) a release reads at least about 14 clocks plus L1 and the release; a genuine take adds 0..1 bit (0..17 at 3932, 0..134 at 491). An early release (the unmeasured premise) would sit at that floor in every run, so the telling sign is the spread at 491, not the minimum. (V3's header still says "a constant few"; V3 is frozen in round 3, so this note carries the correction.) |
| B5 (G3 single-repeat DIFFERENT) | yes: each read EACH run was compared with BOTH's agreeing value | **Accepted.** `armval(c, f)` is a field's value only when all 3 repeats of that arm read and agree, else `AV_NC`. A field is compared only between arm values; one not comparable for an arm is listed per arm (`G3 fields NOT COMPARABLE for …`). DIFFERENT only when an EACH arm's agreeing value differs from BOTH's; SENSITIVITY SHOWN likewise for LOWER; NO READING (VARIES) when an EACH arm has no comparable field. |
| SF8 (STRT/SOPS void too much) | yes: both set `prm`, so the whole run was unread | **Accepted** (V2, V3). SOPS: `F_5SOPF`/`F_SOPF` = 1 and only `F_5BT`/`F_BT10` stay NONE (BIT TIME unread for that run; a repeat that differs makes the cell VARIES → NO READING for BIT TIME only). STRT: `F_5STRF`/`F_STRF` = 1, counted on the PACING line; it voids only selfK/selfJ. TRANSMIT, IDLE, KNOWN WORDS, V2's G5 gate, V3's PADKNOWN and RECEIVE no longer depend on either. `PB_STRT`/`PB_SOPS` are removed. |
| N14 (EF-020 wording) | yes | **Adopted** in both headers, §3 and §8.1: EF-020 measured which way the wait releases (C = 0 / 1), not the release latency. Both headers now name the unmeasured premise that configuring "rises" while the DP IN is already high registers no rise, and what catches it if false: STREAM (G2 J cells, v0 = K), HWP / G3-POS (v0 = `$80`), harmless where v0 is J, and visible as constant-few release clocks on the PACING lines. |
| N16 | — | No change (a lost mid-stream rise is HUNG, counted). |

### 9.2 Run time and output

Run counts unchanged (V2 183, V3 39). A retried run is now at most about 170 (3932) / 1,110 (491) clocks longer
inside the same window, so the run time is unchanged (V2 under 10 s, V3 under 5 s). Output: V2 +1 line (`G3
PACING`) and four `G3 fields NOT COMPARABLE for …` lines in place of one; V3 unchanged in line count.

### 9.3 Hand traces (round 2)

- **B4, a retried SYNC that still reads (V2 FS G1 n4).** Try 1: SYNC `WYPIN` at t, `sy_` = t + 2, the J's take falls
  in the acknowledge's 2 clocks and no edge forms → `WAITSE1 WC` times out at t + 72 with C = 1 → `.rf` (`CMP`,
  `IF_C JMP` 6) → `.rs` (`ADD`, `SETSE1`, 4) → try 2's `WYPIN` at t + 84, `sy_` = t + 86; the take lands ≤ 17 clocks
  later, the release follows, v0 is written and `srel_` − `sy_` reads about 14 + (0..17) + L1 + the release
  (corrected in round 3, N18). The stream starts about 5 bits
  later than an untried run: T_GO + 300 + ~100. Its 44 values end near T_GO + 1,135, and the final J (12 written
  + held) runs to sample 511: ≈ 1,940 clocks ≫ 12 bits → `cmpruns` passes, the run reads. `F_TRIES` = 2 →
  `FS PACING: … SYNC retried and released 1, SYNC FAIL 0, release clocks a..b`. With the round-1 bound the same
  run started at ≥ T_GO + 2,384 and failed STREAM.
- **B4, worst case (V3 PAD W3, two failed tries at 491).** Corrected in round 3 (N17): first state by about
  T_GO + 3,001 + L2; the EOP J ends by about T_GO + 13,012 + L2; the last sample reflects about T_GO + 13,287 →
  ≈ 10 IDLE samples (≈ 5 if L2 costs a boundary); the IDLE code is still the last sample's %00, and the SOP span
  (EOP SE0 at bit 72, ≈ T_GO + 12,612) is whole → BIT TIME reads.
- **B5, one EACH repeat disagreeing.** EACH-LU F_HEOP (field 12) = 1, 0, 1 (r2's packet disturbed); every other
  EACH-LU field and every EACH-UL field agrees with BOTH. `armval(EACH-LU, 12)` = `AV_NC` → `nc[1]` bit 12 →
  `G3 fields NOT COMPARABLE for G3-EACH-LU (…): 12`. Round 2 then printed **SAME** (EACH-LU 14, EACH-UL 15
  fields compared); **superseded by round 3 (SF10)**: every EACH-LU run read and BOTH reproduces field 12, so
  `armvar` = TRUE → `vr[0]` bit 12 → **NO READING (VARIES: EACH-LU field 12 varies while BOTH reproduces it)** (§10.3).
  Round 1 printed `DIFFERENT … EACH-LU: 12`. Contrast: EACH-UL's three
  repeats agree on B status (field 18) = `$0019` against BOTH's `$0009` → `dm[1]` bit 18 → **DIFFERENT … EACH-UL: 18**.
  If every EACH-LU field were `AV_NC` (e.g. one EACH-LU repeat HUNG), `ncmp[0]` = 0 → **NO READING (VARIES …)**.
- **SF8, SOPS failing (V3 PAD W1, repeat 2).** `sopspan` returns NONE → `F_SOPF` = 1, `F_BT10` NONE; `F_C0` = %01,
  `F_IDLE` = %00, STRUCT 1, and the run reads. `cread(F_C0)` = %01 for all three → `TRANSMIT 3932 … EXCHANGED` (with
  W0 %10); `cread(F_BT10)` = 166, NONE, 166 → VARIES → `BIT TIME … W1=NO READING`; IDLE and KNOWN WORDS read;
  PADKNOWN (W0, W3) and RECEIVE are untouched; `PAD PACING: … SOP pattern missing … 1 of 12`. Round 1 made the run
  unread, so W1's TRANSMIT was NO READING. The §8.3 stretch trace now ends: "W1 stretched → `F_STRF` 1, selfK/selfJ
  none, TRANSMIT and BIT TIME (SOP span) unaffected, `… stretched written hold 1 of 12`".

## 10. Round-3 changes (review `pg-review-3.md`)

Both programs were READY. **Visit 3 is not touched** (bin 22,746 bytes, SHA-256 `eef10240…c0e5edb4`, unchanged).
Visit 2 takes the two SHOULD FIX items; the notes change this file only. Each item was checked against the round-2
source first. Backups: `.backups/…/test-evidence-trust-pg-usb-status-start.spin2.20261113-004751`,
`…/pg-design.md.20261113-004752`.

### 10.1 Dispositions

| Item | Verified | Disposition |
|---|---|---|
| SF9 (PACING after the HWP return) | yes: `speed_judge` returned on `not hok` before the PACING block | **Accepted.** The PACING block (STREAM failures, HUNG, record-B DP IN, SYNC retried / SYNC FAIL / release clocks) now prints after the HWP and pad-code lines and before the HWP verdict's `return`, so a failed HWP still shows its release clocks. G3's and G5's PACING lines were already before their gates. |
| SF10 (SAME over a field an EACH arm fails to reproduce) | yes: an `AV_NC` EACH field was set aside and SAME printed over the rest | **Accepted.** `armvar(c, f)` = every repeat of the arm read and the values differ. When BOTH reproduces f and `armvar` holds for an EACH arm, f is recorded in `vr[]`. Verdict order: DIFFERENT (agreeing values differ; varying fields named alongside) → else NO READING (VARIES: EACH-x field f varies while BOTH reproduces it) → else NO READING (VARIES: an EACH arm has no comparable field) → else SAME. A field left out only because an EACH run did not read stays "not compared". Pre-registered in the V2 header and §4.3. |
| N17 (worst-case figures) | yes, re-derived as the reviewer did | **Adopted** in §9.1 and §9.3: about T_GO + 13,012 (+ L2) against about 13,287, about 10 IDLE samples (5 if L2 costs a boundary); 540 = 4.05 bits at 491, 70 = 4.2 bits at 3932; two failed tries ≈ 176 / 1,116 clocks. |
| N18 (release-clocks figure) | yes: the instruction path alone is about 14 clocks | **Adopted** in the V2 header and §9.1/§9.3: floor about 14 + L1 + the release; a genuine take adds 0..1 bit; the telling sign is the spread at 491. V3's header keeps its round-2 wording ("a constant few") because V3 is frozen; this note carries the correction. |
| N19 (stale round-1 text) | yes | **Adopted**: §7 risk 13 rewritten as superseded; §8.3 marked superseded in part (the B2 outcomes), pointing to §9.3 and §10.3. |

### 10.2 Run time and output

Unchanged: 183 runs, under 10 s. The per-speed PACING line moves ahead of the HWP verdict; no line is added except
in the rare VARIES case.

### 10.3 Hand trace (SF10, §9.3 re-run)

EACH-LU field 12 (F_HEOP) = 1, 0, 1; every other EACH-LU field and every EACH-UL field agrees with BOTH; every run
read. BOTH's field 12 = 1, 1, 1 → `v0` = 1. `armval(EACH-LU, 12)` = `AV_NC` → `nc[1]` bit 12; `armvar(EACH-LU, 12)`:
all three read, values differ → TRUE → `vr[0]` bit 12. `dm` = 0. Verdict: `dm` empty → `vr[0]` set → **VERDICT G3 …:
NO READING (VARIES: EACH-LU field 12 varies while BOTH reproduces it)**; the line `G3 fields NOT COMPARABLE for
G3-EACH-LU …: 12` prints as before. Variant: EACH-LU repeat 2 HUNG instead → `armvar` FALSE for every field (a run did
not read), every EACH-LU field `AV_NC` → `ncmp[0]` = 0 → **NO READING (VARIES: an EACH arm has no field whose three
repeats read and agree)**. Variant: EACH-UL field 18 = `$0019` ×3 against BOTH's `$0009` ×3, plus EACH-LU field 12 =
1, 0, 1 → **DIFFERENT … EACH-UL: 18; also varying while BOTH reproduces them: EACH-LU 12**.
