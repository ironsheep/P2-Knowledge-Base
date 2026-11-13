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

## §V4 — Visit-4 amendment

This section re-runs P-G's held items (`pg-analysis.md` §3.1, `pg-second-read.md` Q1–Q3, B1(f)). It applies Stephen's
rule of 2026-11-13: every printed field gets a pre-registered reading or is no longer printed, and the run gathers
everything it cheaply can. Both programs are amended in place. Backups:
`.backups/…/test-evidence-trust-pg-usb-status-start.spin2.20261113-114758`,
`…/test-evidence-trust-pg3-usb-d14.spin2.20261113-114759`, `…/pg-design.md.20261113-114800`. Where this section
conflicts with §0–§10, this section governs the Visit-4 programs.

| Program (`…/2026-11-evidence-trust/tests/`) | `.bin` bytes | SHA-256 | Runs |
|---|---|---|---|
| `test-evidence-trust-pg-usb-status-start.spin2` (routed monitors, bare board) | 30,978 | `1fd8b16902b3784a1c60f47001aa8aacc33da0ae43eed638d2ae5ee62a4dc781` | 33 |
| `test-evidence-trust-pg3-usb-d14.spin2` (jumpers P0→P2, P1→P3) | 25,822 | `ff9e31131f292d654d74e735c0335661e8b66e4cc848daca61ea9893f6047511` | 45 |

These figures include the arbiter's ruling to add the rate cells (V4.1) and the review fixes of rounds 1 and 2
(V4.11). Built with
`pnut-ts -d` v1.55.12, exit 0. The listings were built with `-d -l` in the
builder's scratch directory, and each `.bin` beside its source is byte-identical to its listing build. Each listing
reports 2 DEBUG records and 8 bytes of DEBUG data. All output goes through `debug(zstr_(…))` of one hub buffer, far
inside the proven size.

### V4.1 What is kept, dropped and added

**Routed-monitor program (V2).**
- **Kept.**
  - MON: the routing control.
  - HWP FS and HWP LS. They are the decode control and the J-code reference for SOPF. They also serve as the
    positive control that a DP-IN-paced stream completes.
  - G5 W0..W3: the held bit time, and the second observer for the cross-check.
- **Dropped:** G1, G2, G3 and UNSTUFF.
  - Their results are accepted and frozen (EF-236, EF-237, EF-238).
  - A repeat of the same configuration adds no input coverage and cannot remove a shared interpretation error
    (§1.5.5).
  - Their printed-only fields (eFirst, eLast, dC, field 13, record C) would otherwise each need a reading of their own.
  - None of them is a control the held items need. The negative control for B is the new A window, not LOWER, because
    LOWER's upper pin is not in USB mode.
  - The pre-amendment source is in the backup if the arbiter wants them run again.
- **Added**, each at no new rig cost:
  - the **A window**: 4,000 clocks after record A with nothing written, waiting for a DP IN rise;
  - the **B window timing**: the clocks from the first J's write to the DP IN rise;
  - the **SOPF cells**: a SOP is the first write after DIRH, per speed;
  - an **OWN RECEIVER** reading, from selfK/selfJ;
  - the **rate cells** G5R W1 and G5R W2 (arbiter's ruling, 2026-11-13): W1 sampled at the 491 cadence, LEAD and
    window, and W2 at the 3932 ones. They make the "D14 sets the rate" alternative reachable as a reading (V4.5). No
    feeder change: cog 0 picks the cadence, and the SYNC bound is 540 clocks, over one bit at either rate.
- **Removed from the feeder:**
  - record C, which no reading used;
  - the start-variant WRPINs, which were G3's;
  - the cadence-word selection of the SYNC bound. Cog 0 now writes the SYNC value, tries and bound into the header.
- **Run count:** 183 → 33.

**Jumpered-pad program (V3).**
- Cog 0's judging only, plus two **RATE cells**: PAD-kind cells 13 and 14, with W1 sampled at the 491 cadence and W2
  at the 3932 one.
- The feeder takes any kind other than CONT or SNIFF down its PAD path, so it needs no change. Its SYNC bound follows
  the cadence word: 540 clocks for W1R, 70 for W2R.
- **Sampler image:** byte-identical to the Visit-3 build. The listing hex dumps were compared over 1,984 bytes (old
  hub `$88C`, new `$8C4`): 0 bytes differ.
- **Feeder image:** changed deliberately, by review-1 N1 (V4.11). Four longs are inserted at cog `$057–$05A` (GETCT,
  MOV, SUB, CMPS), and the hold's ADDCT1/WAITCT1 (`$05B/$05C`) become `IF_NC`.
  - A field-by-field dump of both feeders shows no other opcode, condition or flag-field change. Every other
    difference is a register or jump field moved by the 4 inserted longs.
  - The guard (`TEST q_,#$C0 WZ`, `CMP q_,#$36 WZ`, both `IF_NZ JMP` to `f_abort`), the only `DIRH #$42`, and
    `f_off`'s DIR-before-WRPIN order keep their opcodes. `sncfg_` (cog `$080`) holds `$36`.
- The record constants are unchanged, and the layout check is re-evaluated from the new listing in V4.9: every term
  holds.
- Run count: 39 → 45.

### V4.2 Every printed field: its reading, or why it is no longer printed

**Routed-monitor program**

| Printed item | Disposition |
|---|---|
| `RAWP` / `RAWS` / `RAWD` | Raw rows (§1.5.3), the re-derivation input. `RAWP` now carries `A=` and `B=` (status/INA); `RAWD` carries fields 7..21 (A-window and B-window rise clocks, record A/B INA, release clocks, SYNC result, then kind fields). |
| `CTL MON` | Gate, unchanged. |
| `CELL <FS/LS> HWP` (n, 4 bytes) + `CTL HWP` | Gate; its result `hok[sp]` now also gates the SOPF own-receiver reading. |
| `<FS/LS> pad code at a driven J` | Pre-registered characterisation, unchanged (SD:4585 AGREE / DISAGREE; `none read -> NO READING`). |
| `CELL AB …` (A dp, A rise, B dp, B rise, pads A/B) | Per-run data of readings A, B, B TIMING and FIRST J (V4.3). `B dp` (the record-B level) is judged by B together with the rise (review-1 B3). |
| `CTL DP IN RISE SEEN` | Positive control for B (V4.4). |
| `VERDICT A`, `VERDICT B`, `VERDICT B TIMING`, `VERDICT FIRST J ON THE PADS`, `VERDICT DP IN RULE` | **New readings** (V4.3). B TIMING prints the measured clocks min..max per baud as the data of its class. |
| `CELL <FS/LS> SOPF` + `VERDICT SOPF <FS/LS>` | **New readings** (V4.3). |
| `CELL G5 Wn` (c0, str, span, bt10, idle, selfK, selfJ, strf, sopf) | Data of the G5 readings. `strf` and `sopf` are per-run flags that name the one field the run lost (selfK/selfJ, BIT TIME). |
| `G5 CTL IDLE CHANGE` | Gate, unchanged (pads now from the common `F_AIN`/`F_BIN`). |
| `VERDICT G5-V2 TRANSMIT ×2 / IDLE / KNOWN WORDS` | Readings, unchanged. |
| `VERDICT G5-V2 BIT TIME` | **Rule changed** (V4.5): it prints the repeats' tenths, spans and classes first. |
| `VERDICT G5-V2 OWN RECEIVER` | **New reading**, from selfK/selfJ (previously printed only). |
| `CELL G5R W1 … @491`, `CELL G5R W2 … @3932` (str, span, bt10, sopf only) | Data of the RATE reading. The rate cells' c0, IDLE and selfK/selfJ are not printed, because no reading uses them; the raw rows keep them. |
| `VERDICT G5-V2 RATE` | **New reading** (V4.3, V4.5). |
| **No longer printed** | |
| `FS/LS PACING` | <ul><li>STREAM failures and HUNG counts: their arms are dropped, and HUNG shows per run in the cell lines.</li><li>Record-B DP IN count: replaced by VERDICT B.</li><li>SYNC retried / SYNC FAIL / release min..max: see the release-clocks row below.</li></ul> |
| `G5 PACING` | Replaced by the per-run `strf`/`sopf` flags in the cell line, which name the run and the field. |
| SYNC release clocks min..max (and their per-run "drift") | **Stopped**; the raw value stays in `RAWD`. <ul><li>It was a diagnostic of an unmeasured rig premise (a rise event configured while IN is high registers no rise).</li><li>No reading uses the release time.</li><li>An early release is harmless where v0 is J (G5) and is caught by CTL HWP where v0 is `$80`.</li><li>The drift (the phase step per run) depends on cog 0's per-run timing against the fractional bit. It is no P2 question, and no agent's code would differ.</li></ul> |
| `bt10(holds, printed only)` | **Stopped.** It was never judged by design. Written holds measure pacing, not the transmitter's bit time; the hardware-timed SOP span is the measure. |
| `sopa` (one-bit SOP runs) | **Stopped.** The SOPS check's 15-run pattern subsumes it. |
| HWP per-repeat line (`eop`, `autoEOP SE0 clk`, `[6]@J`, `[6]@end`) | **Stopped.** <ul><li>They were G1's context (EF-236, accepted).</li><li>The EOP sequence (SD:4603, HM:1499) and an error-free packet are stated alike by both documents, so no bench question exists (§1.5.1).</li></ul> |
| G1 `eFirst`, `eLast`, `eop`; G2 `hold`, `dC`; G3 fields, field 13, records C, LOWER | Arms dropped, so not printed. |
| Post-EOP J length (V2 5–6 samples, V3 7–16) | Never a printed field; it shows only inside the raw `RAWP` runs, which must stay. **Ruled not a reading, and excluded from the cross-check.** <ul><li>Its length beyond the driven bit is the undriven line falling through the host pull-downs and the observer's pad and jumper capacitance: a property of the rig.</li><li>The J's presence is SD:4603 (uncontested).</li></ul> |

**Jumpered-pad program**

| Printed item | Disposition |
|---|---|
| `RAWP` / `RAWS` / `RAWD` | Raw rows. `RAWD` now also carries `F_DK`, `F_DS` (SNIFF). |
| `CTL CONT`, `GATE PADKNOWN`, `GATE SNIFFOK` | Gates, unchanged. |
| `CELL PAD Wn` (c0, str, span, bt10, idle, selfK, selfJ, strf, sopf) | Data of the G5 readings; `bt10(holds)` and `sopa` **stopped**, as in V2. |
| `VERDICT G5 TRANSMIT ×2 / IDLE / KNOWN WORDS` | Readings, unchanged. |
| `VERDICT G5 BIT TIME` | **Rule changed** (V4.5). |
| `VERDICT G5 OWN RECEIVER` | **New reading** (as in V2). |
| `CELL SNIFF …` (sniffer K/SE0/J, `driver` K/SE0/J, n, dec → DECODED / NOT DECODED) | Data. The driver triple is the new premise **PLACE** (V4.4). The per-cell `SELF J / SELF K / self other` suffix is **stopped**: PLACE checks all three points. |
| `VERDICT G5 RECEIVE` ×3 | Readings, unchanged. |
| `VERDICT G5 SNIFFER DECODE` | **New reading**: "decoded only when D[14] matched" was printed per cell only. |
| `CELL RATE W1 … @491`, `CELL RATE W2 … @3932` (str, span, bt10, sopf only) + `VERDICT G5 RATE` | **New**, as in V2. |
| `PAD PACING` | **Stopped**: per-run flags in its place, and the release clocks stay raw (same reason as V2). |
| Header "a constant few" (release clocks) and "65536 / baud" | Corrected: release clocks are raw only, and the bound is 655360/baud in tenths. |

### V4.3 New and changed pre-registered readings

Sources for the DP IN questions:
- SD:4589: IN "goes high whenever the two-level FIFO output buffer … has room".
- SD:4595: "wait for the upper pin's IN to be high" before any write.
- HM:1490: IN "is raised whenever the output buffer empties".
- HM:1501: "first do a 'WYPIN #$80'. Then, after each IN rise …"; "state changes must wait for the next bit period
  before being implemented, at which time the output buffer empties".

The served text (`smart-pin-11011-usb-host-device.yaml:45`) says it is not documented whether IN rises after a J
written first after DIRH, or whether a SOP written before IN rises is accepted. F-715's ruling asks for exactly this
reading.

Rise classes, per run: WITHIN 4 BITS when `clk × baud × 10 / 65536 ≤ 40`. With integer truncation that is ≤ 68 clocks
at 3932 (4.1 bits) and ≤ 547 at 491 (4.1 bits); LATER otherwise; NONE when nothing rose in the window. Expected
floor, from the listing:
- B window: from the GETCT after the write, MOV, AUGS+ADD and SETQ (8 clocks), then the WAITSE1 release and the
  GETCT. That is about 12 clocks plus 0..1 bit to the take, plus L1.
- SOPF: the SYNC path, whose measured floor is 14.
- The boundary sits ≥ 3 bits above the latest take HM:1501 allows.

| Reading (program) | Outcomes | Condition | Controls |
|---|---|---|---|
| **A** (V2; all 8 USB cells) | STAYS LOW / HIGH AT RECORD A / RISES WITH NOTHING WRITTEN / OTHER / NO READING / RIG FAIL | <ul><li>Per run: AIN bit 1 set → HIGH; else ARISE ≠ 0 → RISE; else (SOPF only) BRISE ≠ 0 or BIN bit 1 → RISE; else LOW.</li><li>Cell = 3 agreeing repeats; all 8 cells the same class → that class.</li><li>All LOW with `CTL DP IN RISE SEEN` failed → RIG FAIL, not STAYS LOW (review-1 B4).</li></ul> | Uses runs whose feeder result block exists (not HUNG / NOCOG / TRAP). It is B's negative control. |
| **B** (V2; HWP ×2, G5 ×4) | RISES / DOES NOT RISE (4,000 clocks) / OTHER / NO READING / RIG FAIL | <ul><li>Per run, the B-window event and the record-B level (review-1 B3): 1 when BRISE ≠ 0 and BIN bit 1 set (rose, still high); 0 when neither; 2 when they disagree.</li><li>Nothing acknowledges P1 between the rise and record B: the sampler has not started, and RQPIN does not acknowledge (SD:3721).</li><li>All 6 cells 1 → RISES; all 0 → DOES NOT RISE; else OTHER.</li></ul> | <ul><li>Given only when A = STAYS LOW (else NO READING).</li><li>`CTL DP IN RISE SEEN` must pass (else RIG FAIL).</li><li>Runs as for A, so a SYNC FAIL does not hide DOES NOT RISE.</li></ul> |
| **B TIMING** (V2) | WITHIN 4 BITS OF THE WRITE / LATER THAN 4 BITS / OTHER / NO READING | Per-run class from BRISE; all 6 cells agree | Given only when B = RISES. |
| **FIRST J ON THE PADS** (V2; the B cells) | OUTPUT / NOT OUTPUT / OTHER / NO READING | <ul><li>Per run: A pads, B pads and sample-0 code.</li><li>OUTPUT when A pads = %00 and B pads = sample-0 code (complementary), every cell.</li><li>NOT OUTPUT when B pads = %00 everywhere.</li></ul> | <ul><li>MON.</li><li>Runs whose status is OK or SYNC FAIL, whatever their premise bits (review-1 B2). HWP's PRE0/JC serve the packet decode, not the pads, so a run whose sample 0 is not a J still counts and NOT OUTPUT is reachable.</li><li>HUNG / NOCOG / TRAP (no result block), LATE-S (no trace) and ORDER / CAD (sample 0 not assured before the SYNC) are excluded.</li><li>Extends the W0/W3-only gate to W1, W2 and both HWP cells.</li></ul> |
| **DP IN RULE** (V2) | RAISED BY THE FIRST TAKE (A STAYS LOW, B RISES, WITHIN 4 BITS) / HIGH FROM DIRH (A HIGH) / NOT RAISED BY A FIRST J (A STAYS LOW, B DOES NOT RISE) / OTHER / NO READING / RIG FAIL | From A, B and B TIMING. HIGH FROM DIRH is tested **before** the rise-seen control: it is an INA level and needs no rise (review-2 R2-B1). The RAISED text claims only what was tested (review-1 N4): no rise in the 24,000 clocks after DIRH with nothing written (SOPF 28,000), so a wait for IN before the first write did not end within them. | As A and B. |
| **SOPF** per speed (V2) | <ul><li>DP IN after the SOP: WITHIN 4 BITS / LATER / DOES NOT RISE (24 bits) / NO READING.</li><li>Pads: OUTPUT / NOT OUTPUT / OTHER / NO READING.</li><li>Own receiver: DECODED / NOT DECODED / NOT APPLICABLE (no rise, so the bytes were not written) / NO READING.</li></ul> | <ul><li>Rise: SYNC released → class of the release clocks; SYNC FAIL → DOES NOT RISE (not a void run in SOPF).</li><li>Pads OUTPUT: the IDLE run, then K J K J K J each rounding to 1 bit and a K of ≥ 2 bits, with K = jref xor %11.</li><li>Pads NOT OUTPUT: one %00 run only.</li><li>Decode: `$A5 $5A` from SOP-in.</li></ul> | <ul><li>Premises: PRE0 (sample 0 %00 with the DP IN low), SOPW (nothing raised the DP IN before the SOP: both windows NONE, records A and B low), JC (jref known).</li><li>DOES NOT RISE with `CTL DP IN RISE SEEN` failed → RIG FAIL; the own-receiver part is then NO READING (review-1 B4).</li><li>The own-receiver reading needs CTL HWP at the speed, else NO READING.</li><li>SOPF reports what a SOP written first after DIRH from host IDLE does. A non-result does not separate the missing J from the IDLE line; this is stated in the header, the section line and the predictions (review-1 N3).</li><li>The cell line no longer prints the first-run code (`F_SKC` removed, N5).</li></ul> |
| **G5 BIT TIME** (both) | Per word BAUD FIELD / MOVED ratio x1000 min..max / NO READING / NO READING (VARIES) | V4.5 | As before (STRUCT, SOPS per run). |
| **G5 OWN RECEIVER** (both) | FOLLOWS ITS OWN D14 / FIXED (code named) / NOT SEPARABLE / OTHER / NO READING | <ul><li>Per word class from selfK/selfJ: (%010, %001) its J, (%001, %010) its K, else other.</li><li>The code it calls J = c0, or c0 xor %11.</li><li>Every word "its J" with c0 differing → FOLLOWS.</li><li>One code for every word → FIXED.</li><li>c0 the same for every word → NOT SEPARABLE.</li></ul> | TRANSMIT's c0. A stretch voids selfK/selfJ for that run. |
| **G5 RATE** per D14-alone word (both) | D14 SETS THE RATE / THE BAUD FIELD SETS THE RATE / CONFLICT / OTHER / NO READING | <ul><li>The rate cell (W1 at the 491 cadence, W2 at the 3932 cadence) is classed by the BIT TIME rule against the **other** baud's bit time: 1334 for W1, 166 for W2.</li><li>`lrate`, in order (review-1 N2):<ol><li>rate cell BF and own cell BF or MOVED → CONFLICT (two bit times for one word);</li><li>rate cell BF → D14 SETS THE RATE;</li><li>own cell BF → THE BAUD FIELD SETS THE RATE;</li><li>either cell MOVED → OTHER (a bit time at neither rate);</li><li>else NO READING.</li></ol></li></ul> | <ul><li>A rate-cell NO READING is what the baud-field reading predicts, and it **proves nothing by itself**: the decision for the baud field rests on the own-cadence BAUD FIELD cell. This is stated in both headers and printed in the predictions.</li><li>The rate cell exists so that the alternative is a reachable reading (§1.5.2 rules 1 and 3).</li></ul> |
| **G5 SNIFFER DECODE** (V3) | ONLY WITH THE DRIVER'S D14 / WITH EITHER D14 / OTHER / NO READING | Per word: the matched cell (sniffer D14 = driver D14) DECODED and the other NOT, all 4 words → ONLY WITH | <ul><li>SNIFFOK.</li><li>Each word's matched cell decoding is its own positive control (the packet was sent and is decodable).</li></ul> |

Alternatives named:
- **A** separates SD:4589 read as a level (IN high once there is room) from the event readings.
- **B** separates HM:1490/1501 (raised at the first take) from "not raised by a first J".
- **SOPF** separates HM:1501 ("first WYPIN #$80", no wait) from SD:4595 (a wait first); the pads separate
  transmitter acceptance from the receiver's decode.
- **OWN RECEIVER** separates "follows its own D14" from a fixed pad convention.
- **SNIFFER DECODE** separates "must match the driver's D14" from "either".

### V4.4 Controls, premises and their TRUE/FALSE assignments (lesson 4)

| Flag (method) | TRUE / set | FALSE / clear |
|---|---|---|
| `hok[sp]` (`hwp_judge`) | `ok := TRUE` at entry | a repeat unread, `n` ≠ 4, or a byte ≠ `$A5 $5A $3C $C3` |
| `ok` / VAR `riseok` = CTL DP IN RISE SEEN (`ab_judge`) | some run with a result block in which any of these holds. Releases whose event was set while IN was high are not counted (review-1 N8).<ol><li>ARISE > 0 with AIN bit 1 = 0: the A-window event set while the DP IN was low (review-2 R2-B1).</li><li>BRISE > 0 with ARISE = 0 and AIN bit 1 = 0: the B-window event set while it was low.</li><li>`F_SOK` = 1, `F_SREL` > 0 and BIN bit 1 = 0: the SYNC event set while it was low.</li></ol> | `FALSE` init |
| `rf` (`sopf_judge`) | the SOPF cell reads RC_NONE while `riseok` is FALSE → RIG FAIL | `FALSE` per speed |
| `la0` (A) | 1 STAYS LOW (only with `ok`), 2 HIGH, 3 RISES, 4 OTHER | 0 NO READING, or RIG FAIL (all LOW without `ok`) |
| `lb0` (B) | 1 RISES, 2 DOES NOT RISE, 3 OTHER | 0 (RIG FAIL, A not STAYS LOW, a cell unread) |
| `rs0` (B TIMING) | 1 WITHIN 4 BITS, 2 LATER, 3 OTHER | 0 NO READING |
| `PB_PRE0` (SOPF, `analyse`) | sample-0 pad ≠ %00 or the sample-0 DP IN (bit 17) set | — |
| `PB_SOPW` (SOPF) | ARISE, BRISE, AIN bit 1 or BIN bit 1 non-zero | — |
| `PB_JC` (SOPF) | `jref[sp]` < 0 | — |
| `PB_PLACE` (V3 SNIFF) | driver DS ≠ %100, or (DK, DJ) not (%010, %001) or (%001, %010) | — |
| `abread` | status not HUNG / NOCOG / TRAP | otherwise (no result block) |
| feeder `arise_`, `brise_` | `IF_NC GETCT` / `IF_NC SUB` after the window's WAITSE1 WC | `long 0` in the fresh image (no rise) |
| `F_SOK` | `-(R_SFAIL == 0)` = 1 | 0 |
| `F_SDEC` (SOPF) | `-(nb ≥ 2 and $A5 $5A)` = 1 / 0 | NONE when the SYNC failed (bytes not written) |

**Feeder, from the listing** (V2 cog addresses; image hub `$104` in the final build):

| Cog | What |
|---|---|
| `$01A`/`$01B` | Record A. |
| `$01C` | `SETSE1 #$41` (`$FD64_8220`). |
| `$01D`–`$021` | `GETCT ta_`, MOV, AUGS+ADD (4,000), SETQ. |
| `$022` | `WAITSE1 WC` (`$FD70_2824`). |
| `$023`/`$024` | `IF_NC GETCT arise_` / `IF_NC SUB` (cond `%0011`). |
| `$025` | `CMP p_kind_,#2 WZ` (K_SOPF). |
| `$026` | `SETSE1`. |
| `$027` | **`IF_NZ WYPIN #3,#$40`** (`$5C2C_0640`), not taken in SOPF. |
| `$028`–`$02C` | `GETCT tb_`, MOV, AUGS+ADD, SETQ. |
| `$02D` | `WAITSE1 WC`. |
| `$02E`/`$02F` | `IF_NC GETCT/SUB brise_`. |
| `$030`/`$031` | `ADDCT1 t_,#64` (`$FA65_2E40`) / `WAITCT1`. Record B is taken at tb_ + 4,064. After a timeout the target is still at least about 56 clocks ahead, so no wait depends on CT1 firing for a target already passed (review-1 B1). |
| `$032`/`$033` | Record B. |
| `$05C`–`$065` | `fe_hold`: TJZ/SUB `srel_`, then MOV, ADD (the hold target), `GETCT n_`, MOV, SUB, `CMPS d_,#32 WC`, `IF_NC ADDCT1`, `IF_NC WAITCT1`. A hold target nearer than 32 clocks, or passed (a slow stream in a rate cell), is not waited on (review-1 N1). The stream-start wait (`$034`–`$03D`) and the sampler's T_GO wait were already guarded by MIN_AHEAD. |
| `$045`–`$04B` | SYNC: SETSE1, `WYPIN p_syv_,#$40`, `GETCT sy_`, MOV, `ADD t_,p_sb_`, SETQ, WAITSE1 WC. Same clocks as before: a register operand in place of an immediate. |
| `$04C`–`$04E` | IF_C JMP, `WYPIN v_`, `GETCT srel_`. |
| `$053`–`$057` | Stream loop: WAITSE1, WYPIN, ALTS, MOV, DJNZ (12 clocks), unchanged in form. |
| `$059` | `CMP tries_,p_stry_ WC`: SOPF allows one try, so no second SOP is ever written. |

### V4.5 The BIT TIME repeat rule, and its hand traces

The rule lives in `btclass` and `btcell` (identical in both programs).
- Each repeat with a bit time is BF when `|x − xp| × 100 ≤ xp × 3`, with `xp` = 655360 / baud (166 at 3932, 1334 at
  491); otherwise it is MV.
- The word reads when all 3 repeats read with one class. For MV the ratios `x × 1000 / xp` must also agree:
  (max − min) × 100 ≤ min × 3.
- A class disagreement → NO READING (VARIES). A repeat unread or with no bit time (sopf) → NO READING.
- The line prints `[tenths s span class, …] min..max/xp` and the reading.

**Constructed traces**, through `btcell`:
- **167, 167, 165 at 3932** (spans 134, 134, 132).
  - r1: |1| × 100 = 100 ≤ 498 → BF, so v = BF.
  - r2 BF.
  - r3: |−1| × 100 = 100 ≤ 498 → BF, so mn = 165.
  - n = 3, v = BF → `W1 [167 s134 BF, 167 s134 BF, 165 s132 BF] 165..167/166 BAUD FIELD`.
  - The old rule printed NO READING (VARIES) here.
- **167, 1334, 167 at 3932.**
  - r1 BF.
  - r2: 1,168 × 100 = 116,800 > 498 → MV ≠ BF → v = CR_VARIES.
  - r3 BF ≠ −2 → stays VARIES. The function returns → `[167 … BF, 1334 … MV, 167 … BF] NO READING (VARIES)`.
- **1334, 1334, 1343 at 3932.**
  - All three MV; mn 1334, mx 1343.
  - Ratios 1,334,000 / 166 = 8,036 and 1,343,000 / 166 = 8,090.
  - (8,090 − 8,036) × 100 = 5,400 ≤ 8,036 × 3 = 24,108 → `1334..1343/166 MOVED ratio x1000 8036..8090`.
  - Variant 1334, 1334, 1600: ratio 9,638; (9,638 − 8,036) × 100 = 160,200 > 24,108 → NO READING (VARIES).
- **One SOPS miss:** 167, none (sopf 1), 167 → n = 2 < 3 → `[167 s134 BF, none, 167 s134 BF] NO READING`.

**Visit-2/3 values replayed** (the per-repeat tenths, `pg-second-read.md` A4):

| Word | V2 | V3 |
|---|---|---|
| W0 | 167 167 165 → BAUD FIELD | 167 ×3 → BAUD FIELD |
| W1 | 167 167 165 → BAUD FIELD | 167 167 165 → BAUD FIELD |
| W2 | 1343 1332 1332 (\|9\| × 100 = 900 ≤ 4,002) → BAUD FIELD | 1332 ×3 → BAUD FIELD |
| W3 | 1332 ×3 → BAUD FIELD | 1332 1343 1332 → BAUD FIELD |

All eight word-observer cells, **W1 included in both programs**, would have read BAUD FIELD under this rule.

**Reachability (new, both headers).**
- MOVED is measurable only while the stream fits the window and a bit spans samples:
  - at 3932, about 0.7× to 2.2×: the EOP SE0 must start by 300 + 73 bits × T ≤ 3,072, and a 1-bit run needs ≥ 2
    samples of 6 clocks;
  - at 491, about 0.4× to 1.2×.
- A rate set by D14 alone, ×8 at 3932 or ÷8 at 491, is **not** measurable:
  - at ×8 the 24-bit SOP span alone (3,204 clocks) outlasts the 3,072-clock window: STRUCT fails, TRANSMIT reads
    OTHER, BIT TIME reads NO READING;
  - at ÷8 the SOP's 1-bit runs (16.7 clocks) are shorter than a 26-clock sample: sopf, BIT TIME NO READING.
- A BAUD FIELD reading at W1 and W2 excludes that alternative; a NO READING there does not establish it. This is
  pre-registered in both headers.
- The rate cells (G5 RATE) make the alternative reachable as a reading: at the other baud's cadence a ×8 / ÷8 bit is
  measured like W3 / W0. So the two worlds now give positive readings:
  - baud field: own-cadence BAUD FIELD, rate cell NO READING;
  - D14: rate cell AT THE OTHER BAUD'S BIT TIME, own-cadence NO READING.
- The §5A trace "*MOVED.* W1 bt10 = 1,334 … ratio 8036" and the ×8 constructed record above exercise the cog-0 rule
  only; they cannot arise in an own-cadence cell on silicon.

### V4.6 Hand traces of the new readings (constructed records)

- **A, B, timing, rule; HM world.**
  - Every USB run: AIN `%0001` (DP IN 0) and ARISE 0 → LOW. SOPF also BRISE 0 and BIN `%0001` → LOW.
  - 8 cells LOW → **STAYS LOW** (`la0` 1).
  - HWP FS brise 18, 22, 25: d10(25) = 25 × 39,320 / 65,536 = 15 → TAKE. HWP LS 120: 120 × 4,910 / 65,536 = 8 → TAKE.
    G5 alike.
  - `CTL DP IN RISE SEEN` PASS: B-window rises with AIN low and ARISE 0.
  - Every B run also has the DP IN (BIN bit 1) set at record B, as in Visit 2's `%1011` (FS) / `%0111` (LS) → MD_BR
    1. All 6 cells 1 → **RISES** (`lb0` 1). All 6 TAKE → **WITHIN 4 BITS** (`rs0` 1).
  - → **DP IN RULE: RAISED BY THE FIRST TAKE …** (the tested-window wording). Timing line: `baud 3932 18..25,
    baud 491 …`.
- **Event and level disagree (B3).** A G5 W1 cell's 3 repeats read rise none but BIN bit 1 = 1 → MD_BR 2 → `DISAGREE
  (event vs level)` → B **OTHER** → the rule OTHER. This is the old risk-3 signature, now judged.
- **Not raised.** BRISE 0 and BIN bit 1 = 0 in all 18 B runs → MD_BR 0 ×6 → **DOES NOT RISE**.
  - The control passes only through SYNC releases whose record-B DP IN was low (their event was set with IN low), or
    through SOPF releases → **NOT RAISED BY A FIRST J**.
  - If no such release happened anywhere, the control fails, and A (all LOW) prints `RIG FAIL (CTL DP IN RISE SEEN)`
    (`la0` 0). B, the rule and SOPF's DOES NOT RISE also print RIG FAIL, with the SOPF own receiver then NO READING
    (B4).
- **Level world.** AIN `%0011` in every run → HIGH ×8 → **HIGH AT RECORD A** (`la0` 2); B → NO READING (A not STAYS
  LOW); the rule → **HIGH FROM DIRH**. Review 2 traced this through the control and the rule order; see the four-world
  table below.
- **The four worlds, through the control and the rule** (after review-2 R2-B1). The control's three terms are
  (1) an A-window rise with AIN low, (2) a B-window rise with AIN low and ARISE 0, (3) a SYNC release with BIN low.
  The rule tests `la0 == 2` first, then `not ok`.

  | World (constructed per run) | Control terms | `ok` | A (`la0`) | B (`lb0`) | B TIMING | Rule |
  |---|---|---|---|---|---|---|
  | **Expected (HM):** AIN `%0001`, ARISE 0; J cells BRISE 18..120 and BIN bit 1 = 1; SOPF windows NONE, BIN low, SYNC releases | (2) in every J run; (3) in SOPF | TRUE | all LOW → STAYS LOW (1) | all MD_BR 1 → RISES (1) | all TAKE → WITHIN 4 BITS (1) | `la0` ≠ 2; `ok`; 1/1/1 → **RAISED BY THE FIRST TAKE** |
  | **Not raised by a first J:** AIN `%0001`, ARISE 0, BRISE 0, BIN bit 1 = 0 everywhere; SYNC J (or SOPF) releases | (3) (record B low) | TRUE | STAYS LOW (1) | all MD_BR 0 → DOES NOT RISE (2) | NO READING (0) | `la0` 1, `lb0` 2 → **NOT RAISED BY A FIRST J** |
  | **High from DIRH (level):** AIN `%0011`, BIN bit 1 = 1, no window or SYNC event fires (IN already high) | none: (1) and (2) need AIN low, (3) needs BIN low | FALSE | HIGH ×8 → HIGH AT RECORD A (2); the STAYS LOW / RIG FAIL branch is not reached | `not ok` → RIG FAIL (0) | NO READING | `la0 == 2` tested first → **HIGH FROM DIRH** (round 1 printed RIG FAIL here) |
  | **A rises with nothing written:** AIN `%0001`, ARISE 300 in every run, BIN bit 1 = 1 | (1) | TRUE (round 1: FALSE) | RISE ×8 → RISES WITH NOTHING WRITTEN (3) | `la0` ≠ 1 → NO READING (0) | NO READING | `la0` 3 → **OTHER (see A, B and B TIMING)** (round 1 printed RIG FAIL) |
  | *Nothing rises anywhere:* AIN `%0001`, ARISE 0, BRISE 0, every SYNC FAIL | none | FALSE | all LOW + not ok → RIG FAIL (0), with the reworded string | RIG FAIL | NO READING | `la0` ≠ 2, `not ok` → **RIG FAIL**; SOPF DOES NOT RISE → RIG FAIL |
- **Mixed.** One SOPF cell's B window (nothing written) rose at 37 clocks in all 3 repeats → RISE; the other 7 LOW →
  A **OTHER** (`la0` 4) → B NO READING → the rule OTHER. One HWP repeat LATE (brise 900 at 3932: d10 539) and two TAKE
  → that cell VARIES → B TIMING NO READING → the rule NO READING.
- **FIRST J.** HWP FS: A pads %00, B pads %10, sample 0 %10 → v = (0 << 4) | (2 << 2) | 2 = 10 → a 0, b %10 = j → OUT;
  G5 W1: %00 / %01 / %01 → OUT; 6 OUT → **OUTPUT**.
  - **NOT OUTPUT, now reachable (B2).** The first J is not on the pads, so sample 0 (T_GO, before the SYNC write) is
    also %00. The HWP runs set PB_PRE0, but FIRST J reads runs of status OK or SYNC FAIL whatever their premise bits.
    v = 0 in all 18 runs → b = 0 → cnt[2] = 6 → **NOT OUTPUT**.
  - An HWP repeat HUNG → that cell NO READING.
- **SOPF FS, accepted.**
  - jref[0] %10 → K = %01.
  - Runs `0:50 1:3 2:3 1:2 2:3 1:3 2:3 1:8 2:5 …`: runs 1..6 alternate %01/%10 with nbits(12..18) = 1; run 7 is %01
    of 8 samples (48 clocks, nbits 3 ≥ 2), and nr ≥ 9 → OUTPUT.
  - srel 20 → d10 12 → WITHIN 4 BITS.
  - nb 2, `$A5 $5A` → DECODED.
  - `VERDICT SOPF FS …: DP IN after the SOP WITHIN 4 BITS; pads OUTPUT (…); own receiver DECODED $A5 $5A`.
- **SOPF variants.**
  - SYNC FAIL in all 3 repeats, with `riseok` TRUE → DOES NOT RISE (24 bits). The pads still show the sync, then the
    EOP (run 7 K of 5–6 samples, nbits 2) → OUTPUT. F_SDEC NONE ×3 → `cread` = NONE → NOT APPLICABLE.
  - The same with `riseok` FALSE → `rf` TRUE → `DP IN after the SOP RIG FAIL (CTL DP IN RISE SEEN)`; own receiver →
    `NO READING (the rise reading is RIG FAIL)`.
  - Pads %00 throughout → nr 1 → NOT OUTPUT.
  - The first run after IDLE is %10 (a J) → OTHER.
  - CTL HWP FS failed → own receiver NO READING (CTL HWP failed at this speed).
- **OWN RECEIVER.**
  - Visit-2/3 values: selfK %010, selfJ %001 for every word; c0 %10 %01 %10 %01 → codes called J %10 %01 %10 %01,
    every word "its J", c0 differ → **FOLLOWS ITS OWN D14**.
  - FIXED world: W1 and W3 read selfK %001, selfJ %010 (its K) → called-J codes %01 xor 3 = %10 for all four → **FIXED:
    %10**.
  - UNCHANGED transmit (c0 %10 everywhere) → NOT SEPARABLE.
  - A stretch in one repeat → that repeat NONE → VARIES → NO READING.
- **SNIFFER DECODE.**
  - Visit-3 values: W0 s1 1 / s0 0, W1 s0 1 / s1 0, W2 like W0, W3 like W1 → 4 × matched only → **ONLY WITH THE
    DRIVER'S D14**.
  - Every cell DECODED → WITH EITHER D14.
  - W2's matched cell NOT → OTHER.
  - SNIFFOK FAIL → NO READING.
- **PLACE, on Visit-3 raw rows.**
  - SNIFF W0 s14=1 r1: k1 75, k2 95, spb10 16 → m1 71 (`67:$0A_000A`, driver %010), m2 85 (`75:$04_0004`, %100),
    m3 109 (`107:$09_0009`, %001) → passes.
  - SNIFF W2 s14=1 r1: k1 168, k2 222, spb10 44 → m1 155 (`146:$0A`), m2 195 (`168:$04`), m3 261 (`253:$09`) →
    passes.
  - Constructed: driver %001 at m1 and %001 at m3 → PB_PLACE → the run is unread.
- **RATE, one cell of each outcome.** Same code in both programs: `btcell` against the other baud's bit time, then
  `lrate` with the own-cadence cell's class.
  - **W1 rate cell, baud-field world (NO READING; decision BAUD FIELD).**
    - W1 runs at 16.67 clocks per bit, sampled every 26 clocks (half-sample 13). The written 12-bit holds are 200
      clocks (7–8 samples), so STRUCT reads 1.
    - Each SOP 1-bit run (16.7 clocks) is either missed or seen as at least one sample (2 half-samples). With the span
      about 400 clocks (≈ 31 half-samples), a seen 1-bit run's share is (2 × 48 + 31) / 62 = 2.05 → 2 ≠ 1. So
      `sopspan` returns NONE in every repeat, whatever the phase: sopf 1 ×3.
    - `btcell`: no repeat has a bit time, n = 0 → NO READING.
    - The own-cadence PAD/G5 W1 cell reads BAUD FIELD → `-> THE BAUD FIELD SETS THE RATE (own-cadence BAUD FIELD;
      this cell's result alone proves nothing)`.
  - **W1 rate cell, D14 world (AT THE OTHER BAUD'S BIT TIME; decision D14).**
    - W1 runs at 133.5 clocks per bit: measured like W3, spans 246 / 248 half-samples → bt10 1332 / 1343.
    - Against 1334: 200 and 900 are both ≤ 4,002, so BF ×3 → `1332..1343/1334 AT THE OTHER BAUD'S BIT TIME`.
    - The own-cadence W1 cell (cadence 6, window 3,072): the K hold starts about T_GO + 2,036, and the window ends
      inside it. Runs J, K only (nr 2) → STRUCT 0 → no bit time → NO READING.
    - `lrate(BF, NOREAD)` → **D14 SETS THE RATE**. TRANSMIT for 3932 then reads OTHER (STRUCT failed), as
      pre-registered.
  - **W2 rate cell, baud-field world (NO READING).**
    - At cadence 6 the 133.5-clock stream outlasts the window (as just above): STRUCT 0 ×3 → NO READING.
    - The own-cadence W2 cell reads BAUD FIELD → THE BAUD FIELD SETS THE RATE.
    - In V3 the SYNC bound is 70 clocks against a 133.5-clock bit, with 3 tries. The try period is about 88 clocks,
      so the tries cover phases [0, 70), [88, 133.5) ∪ [0, 24.5) and [42.5, 112.5): every phase is caught by try 3.
      A SYNC FAIL anyway leaves the run unread, which is the same reading.
  - **W2 rate cell, D14 world (AT THE OTHER BAUD'S BIT TIME).**
    - At 16.67 clocks per bit and cadence 6: span 134 / 132 → 167 / 165 vs 166 → BF ×3.
    - The own-cadence W2 cell (cadence 26) reads sopf ×3 → NO READING → **D14 SETS THE RATE**.
  - **CONFLICT (constructed).** Rate cell BF ×3 and own-cadence BF ×3 → `CONFLICT (two bit times read for one word)`.
    Rate cell BF with own-cadence **MOVED** → also CONFLICT (review-1 N2; previously D14 SETS THE RATE).
  - **OTHER (constructed, N2).** A ×4 world: the W1 rate cell reads about 4 × 166 = 667 tenths against 1334 → MV,
    ratio about 500; the own-cadence W1 cell has no bit time (NO READING) → `OTHER (a bit time at neither rate: see the
    cell lines)` (previously NO READING).
  - A rate cell that reads MOVED, with own-cadence BAUD FIELD → THE BAUD FIELD SETS THE RATE (the own-cadence cell
    decides).

### V4.7 §5A cross-check plan (every word)

Rule as §5A:
- **AGREE** when both programs read the same.
- **DISAGREE** (name the line) when both read and differ; that is a finding to explain before any entry.
- **NOT CROSS-CHECKED** when either side is a non-result.

| Line | Compared | Expected now |
|---|---|---|
| TRANSMIT 3932, TRANSMIT 491 | the reading word | both read |
| c0 W0, W1, W2, W3 | the pad code | both read |
| STRUCT W0..W3 | 1 / 0 per word | both read |
| **BIT TIME W0, W1, W2, W3** | the class; for MOVED, ratio ranges overlapping within 3 % | **all four read in both** under the class rule (the Visit-2/3 replay above) |
| IDLE | the reading | both read |
| KNOWN WORDS | the reading | both read |
| OWN RECEIVER | the reading | the same receiver read in two runs: reported as **AGREE (repeat, not a second observer)** |
| **RATE W1, RATE W2** (the decision) | D14 SETS THE RATE / THE BAUD FIELD SETS THE RATE / CONFLICT | both read (THE BAUD FIELD SETS THE RATE, through the own-cadence BIT TIME cells) |
| RATE cell W1, W2 (the cell's own result) | AT THE OTHER BAUD'S BIT TIME, or MOVED with overlapping ratios | expected **NOT CROSS-CHECKED** (NO READING on both sides). That is no gap: the decision line above carries the comparison. |

Not cross-checked by design:
- the post-EOP J length (V4.2);
- A, B, B TIMING, FIRST J, DP IN RULE and SOPF (V2 only; the DP IN is P1's own IN, with no second observer);
- RECEIVE and SNIFFER DECODE (V3 only).

### V4.8 Run times and output

**Routed-monitor program: 33 runs** (MON 3, HWP 6, SOPF 6, G5 12, G5R 6).
- Per USB run, the feeder's start is about 30,000 clocks: 20,000 + 4,000 (A) + 4,000 (B) + COGINIT loads.
- T_GO is 100,000 clocks after cog 0's GETCT, so nothing goes LATE.
- The window is ≤ 13,712 clocks, and the step limit is 20 ms.
- The Visit-2 load spent about 20 ms per run, mostly printing raw rows (183 runs in 3.6 s, `pg-analysis.md` §0).
- **Estimate about 0.7 s of runs plus about 50 judging lines: about 1 s**. The header says "under 3 s".
- Output: about 4–5 lines per USB run, plus about 22 header and about 50 judging lines → **about 220 lines**.

**Jumpered-pad program: 45 runs** (CONT 3, PAD 12, SNIFF 24, RATE 6).
- About 0.8 s (the Visit-3 load: 39 runs in 0.7 s); the header says "under 5 s".
- Lines: about 200. The PAD PACING line is removed; OWN RECEIVER, RATE (with its two cell lines) and SNIFFER DECODE
  are added.

Both are well inside Visit 1's largest log (1,351 lines). The hang rule stays: no `=== END ===` within 60 s means
power-cycle and send the last line.

### V4.9 Layout checks, evaluated from the `-l` listings (final builds)

CON values from `CON_INT`; register offsets from `DAT_LONG` (hub offset, low 20 bits).

**Routed-monitor program**

| Term | Values | Holds |
|---|---|---|
| `R_BUF + NSAMP == REC_N` | `$64` + `$200` = `$264` | yes |
| `R_FLATE + NFRES == R_FTRAP` | 12 + 19 = 31 | yes |
| `R_KIND + NHDR == R_FLATE` | 2 + 10 = 12 | yes |
| `R_M0 + NMON == R_SREL` | 22 + 8 = 30 | yes |
| `R_SREL + 1 == R_FLATE + NFRES` | 31 = 31 | yes |
| `R_FTRAP + 2 == R_SLATE` | 33 = 33 | yes |
| `R_SLATE + 3 == R_STRM` | 36 = 36 | yes |
| `@p_sb_ − @p_kind_` | `$3A4` − `$380` = 36 = (11 − 2) × 4 | yes |
| `@m0_ − @flate_` | `$3D0` − `$3A8` = 40 = (22 − 12) × 4 | yes |
| `@b_in_ − @flate_` | `$3C4` − `$3A8` = 28 = (19 − 12) × 4 | yes |
| `@brise_ − @flate_` | `$3CC` − `$3A8` = 36 = (21 − 12) × 4 | yes |
| `@srel_ − @m0_`, `@strm_ − @srel_` | `$3F0` − `$3D0` = 32, `$3F4` − `$3F0` = 4 | yes |
| `@st1_ − @slate_` | `$9C0` − `$9B8` = 8 = (35 − 33) × 4 | yes |
| `R_BUF × 4 < 512`; `CAD_LS == 8 + WX_LS` | 400; 26 = 26 | yes |
| images | `$104` → `$8C4` → `$1084`: `$7C0` each, long-aligned | yes |

Feeder blocks, which moved 4 longs with the `fe_hold` guard:
- The header block `SETQ #9` / `RDLONG p_kind_` covers cog `$09F`–`$0A8` (`p_sb_`).
- The result block `SETQ #18` / `WRLONG flate_` covers cog `$0A9`–`$0BB` (`srel_`).
- `strm_` is `$0BC`–`$0FB`; `sy_`, `ta_`, `tb_` are `$0FC`–`$0FE`.
- The fill runs from `$0FF` to `$1EF`.
- Every `#R_x × 4` immediate is under 512.
- The code addresses in V4.4 up to `$05B` are unchanged; `fe_hold` is `$05C`–`$065`.

**Jumpered-pad program** (feeder changed by N1; record constants unchanged)

| Term | Values | Holds |
|---|---|---|
| `R_BUF + NSAMP == REC_N` | `$5E` + `$200` = `$25E` | yes |
| `R_FLATE + NFRES == R_FTRAP` | 11 + 14 = 25 | yes |
| `R_KIND + NHDR == R_FLATE` | 2 + 9 = 11 | yes |
| `R_M0 + NMON == R_SREL` | 16 + 8 = 24 | yes |
| `R_SREL + 1 == R_FLATE + NFRES` | 25 = 25 | yes |
| `R_FTRAP + 2 == R_SLATE`, `R_SLATE + 3 == R_STRM` | 27, 30 | yes |
| `@p_hold_ − @p_kind_` | `$384` − `$364` = 32 = (10 − 2) × 4 | yes |
| `@m0_ − @flate_` | `$39C` − `$388` = 20 = (16 − 11) × 4 | yes |
| `@abort_ − @flate_` | `$398` − `$388` = 16 = (15 − 11) × 4 | yes |
| `@srel_ − @m0_`, `@strm_ − @srel_` | `$3BC` − `$39C` = 32, 4 | yes |
| `@st1_ − @slate_` | `$A18` − `$A10` = 8 = (29 − 27) × 4 | yes |
| `R_BUF × 4 < 512` | 376 | yes |
| images | `$104` → `$8C4` → `$1084`: `$7C0` each, long-aligned | yes |
| `long[@sncfg_] == SNIFF_CFG` | cog `$080` (hub `$304`) = `$0000_0036` | yes |

Feeder: `sy_` / `sb_` are at `$0EF` / `$0F0`, and the fill runs from `$0F1` to `$1EF`.

Operator check: a grep of both sources for `* / //` and for `+ -` on a line with `& | ^` finds only bracketed indices
and fully parenthesised forms.

### V4.10 Open risks for the reviewer

1. **SOPF is a new feeder path.**
   - The SYNC write is the SOP, with one try and a 24-bit bound.
   - DOES NOT RISE is a reading, and its bytes are then never written; the own-receiver reading is then NOT
     APPLICABLE.
   - SOPF changes two things at once relative to HWP: no J before the SOP, and the line at IDLE SE0 rather than J. A
     NOT DECODED cannot separate them; the pads reading separates transmitter acceptance from the receiver.
2. **The rise-class boundary (4.1 bits) against the floor.**
   - B's floor is about 12 clocks, SOPF's 14, plus 0..1 bit and L1. The boundary is 68 / 547 clocks.
   - A LATER reading would mean the rise came more than 3 bits after HM:1501's next bit period.
3. **The A window covers DIRH + 20,000..24,000 clocks only** (SOPF to 28,000). EF-102 saw no rise over
   20,000..30,000. A rise between record A and the window's SETSE1 (a few clocks) would be missed by A. It would show
   as rise none with record B high, which B now judges as OTHER (DISAGREE), not as DOES NOT RISE (review-1 B3).
4. **CTL DP IN RISE SEEN counts only rises with the event set while the DP IN was low** (review-1 N8; review-2
   R2-B1): A-window rises after record A low, B-window rises, and SYNC releases whose record-B DP IN was low.
   - If nothing ever raises the DP IN, B, A's STAYS LOW, the rule and SOPF's DOES NOT RISE print RIG FAIL. The rule's
     HIGH FROM DIRH and A's HIGH AT RECORD A are INA levels and still print.
   - A SYNC release after record B low assumes the DP IN did not rise between record B and the SYNC's SETSE1, with
     nothing written. The A and B windows test exactly that for 4,000 clocks each.
   - A plain-pin SETSE1 control in MON was considered and not built: it would add a feeder change for a world the
     Visit-2 data (177/177) already make unlikely.
5. **MOVED reachability** (V4.5). In an own-cadence cell, ×8 / ÷8 shows as NO READING. The rate cells, added on the
   arbiter's ruling, reach the alternative as a reading. Points to review:
   - In the expected world each rate cell reads NO READING. That is pre-registered as proving nothing alone; the
     decision rests on the own-cadence BAUD FIELD.
   - The rate cells are not in the A / B / FIRST J readings: their sampling index is not their word's baud, so B's
     bit classes would be computed at the wrong baud. Their A and B values stay in the raw rows.
   - In V3, W2R's SYNC bound is 70 clocks (the feeder picks it by cadence word) against a 133.5-clock bit in the
     expected world. The three tries cover every phase (V4.6), and a SYNC FAIL there gives the same reading.
6. **PLACE is a new V3 premise.** Visit-3's raw rows pass it (two runs traced). If it failed, RECEIVE and SNIFFER
   DECODE would be NO READING (a non-result, not a misreading).
7. **OWN RECEIVER** is the same receiver in both programs: its cross-check is a repeat.
8. **The A and B readings use `abread`.** A run that went SYNC FAIL, ORDER, CAD or LATE-S after its windows still
   counts. FIRST J uses runs of status OK or SYNC FAIL, ignoring premise bits (review-1 B2), because it needs sample 0
   taken before the SYNC write.
9. **G1–G3 are no longer in the routed-monitor program.** Their EF entries are frozen, and the pre-amendment source is
   in the backup.
10. **`jref` comes from the first read HWP run of each speed** (§8.1 N12 unchanged). A bad first HWP run makes SOPF's
    PB_JC or its OUTPUT check fail. That is a non-result, never a reading.
11. **The SYNC release clocks are no longer summarised** (V4.2). The raw values stay in `RAWD`.
12. **The run sheets** (`RUN-SHEET-VISIT-2.md`, `RUN-SHEET-VISIT-3.md`) still carry the Visit-2/3 sizes and hashes
    (30,138 / 22,746 bytes). The arbiter writes `RUN-SHEET-VISIT-4.md` from this section's first table:
    - routed monitors: 30,978 bytes, `1fd8b169…62a4dc781`, 33 runs, bare board;
    - jumpers: 25,822 bytes, `ff9e3113…3f6047511`, 45 runs, jumpers P0→P2 and P1→P3.
    The jumpered-pad feeder image is **no longer** the Visit-3 image (the deliberate N1 change, V4.1).
13. **Record B moved to 4,064 clocks after the write** (B1). Record A, both windows' 4,000-clock timeouts and every
    later step are unchanged. Record B still precedes T_GO by about 70,000 clocks.

### V4.11 Review round 1 (`pg-review-v4-1.md`): rulings and dispositions

Each item was checked against the source before it was changed. Backups from before this round: none new. The files
were changed by Edit only, on top of the `§V4` backups.

| Item | Ruling | Disposition | Where |
|---|---|---|---|
| B1 (record B waits on a passed CT1 target) | BLOCKING | **Fixed.** `addct1 t_,#64`, so record B is at tb_ + 4,064 and its target is always ≥ about 56 clocks ahead. The V4.4 "relied on since round 0" sentence is struck. | routed-monitor feeder `$030`; header THE FEEDER; V4.4 |
| N1 (`fe_hold` passed targets) | apply in both programs | **Fixed in both.** `GETCT`, `MOV`, `SUB`, `CMPS d_,#MIN_AHEAD WC`, then `IF_NC ADDCT1` / `IF_NC WAITCT1`. A hold target nearer than 32 clocks, or passed, is not waited on. Ending ≤ 32 clocks early still leaves ≥ 368 clocks of hold after the sampler's window. No CT1 wait in either program now targets a time that can have passed: the stream-start and sampler waits were already MIN_AHEAD-guarded, and B uses +64. The jumpered-pad feeder image changes deliberately (V4.1, V4.9). | routed-monitor `$05C`–`$065`; jumpered-pad `$055`–`$05C`; both headers |
| B2 (FIRST J's NOT OUTPUT unreachable) | BLOCKING | **Fixed.** MD_FJ reads runs whose status is OK or SYNC FAIL, whatever their premise bits. | `cread`; header RUN; V4.3; V4.6 trace |
| B3 (record-B level unjudged) | BLOCKING | **Fixed.** MD_BR: 1 rose and high, 0 neither, 2 disagree. B is RISES only with all 1, DOES NOT RISE only with all 0, else OTHER; per-cell `DISAGREE (event vs level)`. | `rval`, `ab_judge`; header B; V4.3; V4.6 |
| B4 (negatives before the rise-seen control) | BLOCKING | **Fixed.** VAR `riseok`. A's all-LOW prints RIG FAIL (`la0` 0) when the control failed. SOPF's DOES NOT RISE prints RIG FAIL, and its own receiver then prints NO READING. | `ab_judge`, `sopf_judge`; header; V4.3; V4.6 |
| N2 (RATE labels) | fix | **Fixed in both.** Rate BF with own MOVED → CONFLICT; rate or own MOVED otherwise → OTHER. | `lrate` (both); both headers and predictions; V4.3; V4.6 |
| N3 (SOPF confound) | fix | **Fixed.** Stated in the header, the SOPF section line and the predictions. | routed-monitor program |
| N4 (rule text over-reaches) | fix | **Fixed.** "did not rise in the 24,000 clocks after DIRH tested (SOPF 28,000) … did not end within them". The string is split in two to stay under the 254-byte literal limit. | `ab_judge`; header |
| N5 (`first` / `F_SKC` unused) | fix | **Fixed.** The field and its computation are removed; RAWP keeps the runs. | routed-monitor program |
| N6 (jumpered-pad comments and strings) | fix | **Fixed.** <ul><li>Banner "P-G Visit 3" becomes "P-G: … jumpered pads".</li><li>"(Visit 3)" and "as in the Visit-2 program" are removed; the latencies are stated in place.</li><li>"(cut, G4)" becomes "(HM:1510 names it illegal)".</li><li>"(release time, N15)" is removed.</li><li>The record-index comments are corrected to 25..30.</li><li>A grep for visit names, review ids and served line numbers now finds nothing in either source.</li></ul> | jumpered-pad program |
| N7 ("served :45" in verdict strings) | fix | **Fixed.** Now "served upper_pin_in_after_dirh" (the YAML key). | B and SOPF verdict strings |
| N8 (rise-seen counts premise-dependent releases) | fix | **Fixed.** Only B-window rises with AIN low and ARISE 0, and SYNC releases with record-B DP IN low, count. | `ab_judge`; header; V4.4 |

Builds after this round, `pnut-ts -d` v1.55.12, exit 0. Each in-place `.bin` is byte-identical to its `-d -l` scratch
build:
- routed monitors: 30,806 bytes, `1cc0ce22af3d19b53bd59206f8c1468c58744be9204a165ca25321016f686bbb`;
- jumpers: 25,770 bytes, `5ee09868337ccb702b47a31105113e5715e3923a546a74955afbaaa8e0be16c3`.

Both listings report 8 bytes of DEBUG data. The operator grep still finds only parenthesised forms. The jumpered-pad
sampler image is byte-identical to Visit 3 (1,984 bytes compared). Its feeder differs only by the N1 insertion
(opcode, condition and flag fields compared long by long).

**Review round 2 (`pg-review-v4-1.md` "Round 2")**

The jumpered-pad program was READY; the routed-monitor program was NOT READY on R2-B1. All changes this round are cog
0's Spin2 only. In both programs the feeder and sampler images are byte-identical to the round-1 builds: 3,968 bytes
compared, old hub `$104`, new `$108`, 0 differ. Every label moved by the same 4 bytes (one new method), so every
`consts_ok()` term evaluated in V4.9 holds with the same differences, and both image starts (`$108`) are
long-aligned.

| Item | Ruling | Disposition |
|---|---|---|
| R2-B1 (HIGH FROM DIRH unreachable; A-RISES world printed RIG FAIL) | BLOCKING | **Fixed (routed-monitor `ab_judge`).** <ol><li>The rule tests `la0 == 2` before `not ok`.</li><li>The control also counts an A-window rise with AIN bit 1 = 0.</li><li>A's RIG FAIL string now reads "no rise with the event set while the DP IN was low was seen, so 'no rise with nothing written' cannot be read".</li></ol> The header's control text and the predictions are updated. The four worlds are traced in V4.6 (table). |
| R2-N1 (stale "4,000 clocks" for record B) | fix | **Fixed.** The section line reads "B: the first J, a 4,000-clock window, record B 4,064 clocks after the write"; FIRST J OUTPUT reads "4,064 clocks later". |
| R2-N2 (IDLE read in a window that ends mid-stream) | fix in both | **Fixed in both** (cog 0 only; no image change). <ul><li>New `eopseen()`: an SE0 run at run index 4..nr−2, after the second J hold and before the last run.</li><li>IDLE (`F_5IDLE` / `F_IDLE`) is stored only when it holds; otherwise NONE, so the word's IDLE cell is NO READING rather than OTHER.</li><li>It does not depend on STRT or SOPS.</li><li>Expected world: the S5 stream's EOP SE0 is run 19, the last run is the IDLE %00, so IDLE reads as before.</li><li>D14 world, own-cadence W1 at 3932: runs J, K only (nr 2) → NONE → IDLE NO READING; the RATE line carries the explanation.</li><li>Both headers updated.</li></ul> |

Builds after round 2, `pnut-ts -d` v1.55.12, exit 0, each in-place `.bin` byte-identical to its `-d -l` scratch
build:
- routed monitors: 30,978 bytes, `1fd8b16902b3784a1c60f47001aa8aacc33da0ae43eed638d2ae5ee62a4dc781`;
- jumpers: 25,822 bytes, `ff9e31131f292d654d74e735c0335661e8b66e4cc848daca61ea9893f6047511`.

Both listings report 8 bytes of DEBUG data.
