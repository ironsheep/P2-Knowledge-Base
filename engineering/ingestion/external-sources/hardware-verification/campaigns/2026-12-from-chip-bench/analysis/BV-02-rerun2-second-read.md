# BV-02 re-run 2 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-180959.log` (L = log file line), program `tests/test-bv-02-cog-core.spin2`
at HEAD f47e9e69, the version run (S = program line). One board, Rev C, bare (no pins), DEBUG on cog 0.
Changed since the Group A run: arm G only (rig-review/BV-02.md, Round 4 and its independent review).
Second reader: every verdict re-derived from the raw log lines with the program's own classifiers
(S:755-768 loc_cls, 833-875 alt_cls / skf_cls, 974-1070 arm C, 1086-1159 arm D, 1164-1243 arm E, 1259-1314
arm F, 1351-1535 arm G, 1540-1596 arm I, 1601-1682 arm J, 1687-1814 arm K) and the engine images
(S:1834-2825).

**Order kept.** Written without opening `CF/analysis/BV-02-rerun2.md` (the other reader's file) or any script
of theirs. The only analysis-folder read was a directory listing (names), which showed no `*-rerun2.md` yet.

**Method.** Hand arithmetic from the printed values, plus one throwaway parser that re-reads the log and
recomputes every class and count: `/tmp/claude-1000/s/525132025012/scratchpad/r2d/rerun2_check.py`, run as
`python3 -I /tmp/claude-1000/s/525132025012/scratchpad/r2d/rerun2_check.py <CF>/bench/logs` (read-only; it
opens the four logs and prints). Every number below that is not marked "by hand" came out of it.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Title line (L21) to the line before the closing line (L225) | L21..L224 = 204 lines, contiguous, every line `Cog0` (script: `contiguous True`, `foreign 0`) |
| Closing line L225 | `--- end of report: 204 lines above ---`, whole; **N = 204 = counted: matches** |
| End marker | `=== END ===` L226 immediately after; then the runner's shutdown lines (L227-230) |
| Truncation | `[CUT]` count 0; longest report line 244 characters against LINE_MAX 400 |
| Run time | arm K's two wraps: L204 (18:10:21.944) to L214 (18:10:43.419) = 21.475 s = 2^32 / 200 MHz = 21.47 s, so the two bursts are on consecutive low-long wraps |
| Pre-registered list | L23-34 names arms A B C D E F G I J K (no H, as the header says) and the verdict lines appear for all ten |

LOG TAIL LOST does not apply. L13-19 are the loader (a flash program printed `Hi! from FLASH`, then the
ROM's `Prop_Ver G`, then the new load); see NOT CHECKED.

---

## 1. Arm F, g3-11 cog-0 residue (L35-42)

**Raw:** L36 cog 0 `%0001110`, WAITCT1 EVENT after 806112 clocks, POLLCT1 twice after it 1 1; L37 never-used
cog `%0000111`, after the clears `%0000000`, SE1..4 after RDLUT $1FD `%1111`, polled again `%0000`.

- Bit order (S:422, 1271): bit 0 = CT1, printed right. Cog 0: CT1 0, CT2 1, CT3 1, SE1 1, SE2..4 0. Never-used
  cog: CT1..3 1, SE1..4 0. The seven flags differ in CT1 and SE1.
- Legs from raw: + never-used CT1..3 all set (`%0000111` & %111 = %111) held; + SE1..4 `%1111` after the LUT $1FD
  read held; - after the clears `%0000000` held; - second poll `%0000` held (L38-41, S:1295-1298).
- CT1 EVENT after 806112 clocks (4.03 ms at 200 MHz) with CT1 flag 0 at the first instruction: consistent
  with a CT1 target cog 0 already held ahead of it; the printed class needs only EVENT, not the figure.

**Reproduced:** `DIFFERS - cog 0 %0001110 against the never-used cog %0000111 ; CT1 EVENT after 806112 clocks`.
**Other routes.** The reading is cog 0 at main's first instruction after the ROM, the Spin2 interpreter's
start-up and the debugger's: it cannot say which of the three left the CT1 target and the set SE1; the header
says so (S:196-199). The SE1 set is also what the interpreter's own LUT traffic would leave, so "residue of
the load path" is the most the arm can claim. No sentinel or stale-register route: every flag is a POLL carry
captured by BITC into a register that starts at 0 (S:427-453).
Verdict: **DIFFERS** (this load path only). VOID: no.

---

## 2. Arm A, VO-J-090 relative LOC (L43-62)

**Raw (run 1; runs 2 and 3 identical, L50-51, L56-57):** `-3 label $1 rel PA $1 field -4 byte-copy PA $F_FF89 ;
+5 label $D rel PA $D field 4 byte-copy PA $F_FF95 ; +1 label $7 rel PA $7 field 0`; abs -3 $1, abs +5 $D,
abs +5+1 $E.

- Addresses by hand from the engine image (S:1834-1897): eloc 0, `va_m3` 1, `va_c3` 4, `va_c1` 6, `va_p1` 7,
  `va_c5` 8, `va_p5` 13, the byte-unit copies `va_x3` at 40 and `va_x5` at 52. So label - (LOC + 1) = 1 - 5 = -4,
  13 - 9 = +4, 7 - 7 = 0: the printed fields (control, L46) equal them.
- Byte copy of the -3 case sits at 40, field written as 4 x (1 - 41) = -160. Longs unit: 41 + (-160) = -119 =
  $F_FF89 (20 bits): **printed**. Bytes unit: 41 + (-160 / 4) = 1. For +5 at 52: field 4 x (13 - 53) = -160,
  longs landing 53 - 160 = -107 = $F_FF95: **printed**; bytes landing 13. Script: `LONGS True` for -3 and +5
  in all three runs, 6 of 6.
- Both landings are the longs-unit values, and neither byte landing (1, 13) appeared, so the class cannot be
  BYTES-UNIT or NEITHER. + leg (abs LOC lands on label, field-0 relative lands) held; - leg (label+1 = $E)
  held; sentinel control (`byte-copy PA` != $A5A5_A5A5) held.

**Reproduced.** Verdict **LONGS-UNIT**. **Other routes.** The copy's landing is a 20-bit wrap of a negative
number, so it is the same value either way for any implementation that adds the field in longs; the byte-unit
alternative gives 1 and 13 and was excluded by value, not by a wrap. A stale PA is excluded: PA is preset to
$A5A5_A5A5 before each copy (S:1874, 1887) and the printed PA differs from it. VOID: no.

---

## 3. Arm B, g4-2 ALTR (L63-79)

**Raw (3 identical runs):** `LOC tg $47 pa $5A5A_0002 ; CALLD tg $15 d $5A5A_0002 ; CALLPA tg $5A pa $5A5A_0002 ;
SKIPF tg $22 sa $5A5A_0002 sb $5A5A_0002`.

- Addresses by hand (S:1927-1999): the LOC target `bl_mark` is instruction 71 = $47; `bl_cd1` is 21 = $15;
  ALT_PA = $5A; ALT_SB = $22; sentinels ALT_S1 = $5A5A_0001 (the ALTR's register), ALT_S2 = $5A5A_0002 (the
  normal register).
- LOC: tg = $47 = target, pa = ALT_S2 untouched: alt_cls class 0 REDIRECTED. CALLD: tg $15 = bl_cd1 (C and Z
  bits 31..30 are 0 here, wr20 masks them), d = ALT_S2 untouched: REDIRECTED. CALLPA: tg $5A = ALT_PA, pa = ALT_S2:
  REDIRECTED. SKIPF: tg = ALT_SB, sa = S2, sb = S2 (the skipped instruction and the next one both left
  alone, the ALTR's register took the next executed instruction's value $22): skf_cls 0 CARRIES-ON.
- Legs/control from the log: + (ALTR before MOV) held, - (no ALTR writes its own register only) held, control
  (the SKIP form reads USED-UP, EF-110) held, in each of the three runs.

**Reproduced.** LOC / CALLD / CALLPA **REDIRECTED**; SKIPF **CARRIES-ON**. **Other routes.** None found:
every result register starts 0 (image load) and the printed tg values are the new values, not the sentinels.
VOID: no.

---

## 4. Arm C, g3-12 WAITCT2 with SETQ, WCZ (L80-107)

**Raw (3 identical runs, C Z end-target):** timeout Z0 `1 1 3`; timeout Z1 `1 1 3`; event Z1 `0 0 4`; event Z0
`0 0 4`; event+1 Z0 `0 0 4`; no-SETQ event C1 Z1 `0 0 4`; read-back C 1, Z 1 after the preset, Z 0 after MODZ _clr.

- Z: [1,1,0,0,0] against the two named patterns [1,1,0,0,0] (Z-FOLLOWS-C) and [0,1,1,0,0] (Z-UNWRITTEN): the
  first. Case 5 Z = 0 -> NO-SETQ-Z0. kTo = 3, kEv = 4, steady (3,3 and 4,4) -> timeout ends one clock earlier.
  Script: `Z-FOLLOWS-C, NO-SETQ-Z0 ... kTo 3 kEv 4 steady True` all three runs.
- Legs from raw: C 1 on both timeouts; target+1 ends at the same offset (4 = 4); case 5 C read back 1 then 0;
  C 0 on every event; the two equal-target events same offset (4, 4); WRZ reads 1 after the Z preset and 0 after
  MODZ _clr (the capture legs). All held.

**Reproduced:** Z-FOLLOWS-C; NO-SETQ-Z0; `timeout ends at target + 3, event at target + 4 -> TIMEOUT-EARLIER by 1`.
**Other routes.** Z-UNWRITTEN is excluded by case 0 (Z preset 0 reads 1). Case 1 (Z preset 1, reads 1) alone
could not tell written from unwritten; the pattern needs case 0, and it has it. The one-clock end difference
rests on the timeout and event cases running identical instructions around the wait (S:2040-2118): they do.
Header caveat kept: WAITCT2 only. VOID: no.

---

## 5. Arm D, g3-13 WAITINT (L108-124)

**Raw (3 identical runs):** + leg `ISRs 1 marker at entry 1 IRET1 $8000_0012`, loop+ $12; - leg `marker at entry 0
IRET1 $4000_0014`, loop- $14; arm `ISRs 1 marker at entry 1 IRET1 $0000_000D`, WAITINT $B, marker $C, C 0, clock
after marker - CT1 target 22, - timeout target -37978.

- + leg: count 1, marker 1, IRET1 & M20 = $12 = loop+: held. - leg: count 1, marker 0, $14 = loop-: held.
- Arm: C = 0 (not a timeout); TM - TG = 22 >= 0 (WAITINT waited: the ISR plus marker ran after the target, 22
  clocks, and the timeout target is 37978 clocks ahead, so it did not time out); marker at entry 1 and IRET1 $D
  > marker $C and <= loop+ $12 -> class 0. Script: `AFTER-RUNS-FIRST` x3.

**Reproduced.** **AFTER-RUNS-FIRST**. **Other routes.** The 22 clocks after the target include the ISR's own
run before the GETCT at $D (IRET1 = $D means the GETCT had not yet run), so `22` is not a latency of WAITINT
itself. The marker value read in the ISR (1) is written only by the instruction at $C (S:2173, wi_mark starts 0),
so no stale 1. VOID: no.

---

## 6. Arm E, g2-11 XBYTE and INT1 (L125-139)

**Raw (3 identical runs):** `ISR entries 3 (at the mark 1) abort 0 ; IRET1 + $15 P1 $E P2 $12 ; PA ... ; next
routine $E P1 RET $D P2 RET $12 ; P1 NEXT-ROUTINE P2 AT-RET`.

- By hand from the engine (S:2231-2263): exb 0, the LUT writes 1..7, rdlong 8, rdfast 9, push 10, setq 11, so
  xb_p1 = $C, its RET $D, xb_n $E, xb_p2 $10, its RET $12, xb_pos $13, xb_pos2 $15 = IRET1 of the + leg.
- Legs: + leg (entry 0 IRET1 = second NOP $15) held; - leg (one entry at the mark) held; control (3 entries,
  no abort) held. P1: IRET1 $E == next routine $E -> NEXT-ROUTINE; P2: $12 = its RET -> AT-RET.
- Nobody was ABORTED and no placement read AT-1FF; P1 NEXT-ROUTINE in every run, so the verdict is NEVER-AT-1FF
  (not NOT-EXERCISED).

**Reproduced.** **NEVER-AT-1FF**. **Other routes.** "The branch was pending at the RET's end" is inferred from
IRET1 = the next routine's first instruction; it is the pre-registered condition and not separately observed.
A branch that falls between RET and fetch only at XBYTE's very start is not looked for (header S:187-190).
VOID: no.

---

## 7. Arm G, g4-21 SETSE1 across a restart (L140-172), redesigned in this run

This is the arm the re-run exists for. Every action is four trials n = 0..3 (the action, n NOPs, POLLSE1 -> V
bit n, WAITX 40 = 42 clocks, POLLSE1 -> R bit n). Masks print MSB first: `%1110` is bit 0 clear, bits 1..3 set.

**Per action, from the printed V / R (script `[BV-02 G]`, 3 runs x 2 cycles, all six identical):**

| Cycle | Action | V | R | class (g_cls) | lag (g_lag) |
|---|---|---|---|---|---|
| $01 esa | RDLUT $1FD | %1111 | %0000 | FIRES | +1 |
| $01 esa | WRLUT $1FE | %0000 | %0000 | SILENT | - |
| $01 esb | RDLUT $1FD | %1111 | %0000 | FIRES | +1 |
| $01 esb | RDLUT $1FC | %0000 | %0000 | SILENT | - |
| $01 esb | WRLUT $1FE | %0000 | %0000 | SILENT | - |
| $01 esb | own SETSE1 then $1FD | %1111 | %0000 | FIRES | +1 |
| $06 esa | RDLUT $1FD | %0000 | %0000 | SILENT | - |
| $06 esa | WRLUT $1FE | %1110 | %0001 | FIRES | +2 |
| $06 esb | RDLUT $1FD | %0000 | %0000 | SILENT | - |
| $06 esb | RDLUT $1FC | %0000 | %0000 | SILENT | - |
| $06 esb | WRLUT $1FE | %1110 | %0001 | FIRES | +2 |
| $06 esb | own SETSE1 then $1FD | %1111 | %0000 | FIRES | +1 |

- FIRES means V | R = %1111 with V & R = 0: the WRLUT rows (V %1110, R %0001) are FIRES because trial 0's flag
  was seen only at the settled poll, trials 1..3 at the first poll; none is "seen twice". The lag is the lowest
  set V bit + 1: WRLUT bit 1 -> +2; RDLUT bit 0 -> +1. READING (L171) `LUT read +1, LUT write +2`: script
  recomputes read 1..1 and write 2..2: **reproduced**.
- Legs from the table: cycle $01: + esa $1FD read FIRES, - esa $1FE write SILENT, + esb own SETSE1 FIRES. Cycle
  $06: + esa $1FE write FIRES, - esa $1FD read SILENT, - esb $1FD SILENT. All six held, every run
  (L143-145, 148-150, 153-155, 158-160, 163-165, 168-170). Same cog both times (printed `restarted (cog 1)`, and
  esb ran in esa's cog or S:1347 would print `(esb ran in another cog)` and fail the cycle; neither appears).
- Pattern: esb (RDLUT $1FD, $1FC, WRLUT $1FE) = cycle $01 `%100`, cycle $06 `%001`: SURVIVES (S:1510).

**Reproduced.** **SURVIVES - the SETSE1 setting is kept across a stop and restart** (L172).

**Other routes.**
1. *Stale setting from before the cycle.* In cycle $06 esa writes $06 explicitly and esb fires on $1FE-write
   only, silent on $1FD, which is neither the $01 set at the end of cycle $01 nor the value arm F left in a
   never-used cog (RDLUT $1FD). So esb's behaviour follows esa's value of the same cycle, not a leftover.
2. *Silent = engine never ran the block.* Result registers start 0, so a skipped block would read SILENT.
   The engine is straight-line code (S:2474-2604); esb's last trial (own SETSE1) fires and `vgb_id` is the cog,
   so the whole image ran. The SILENT rows are real.
3. *Late flag after the settle.* Header "not excluded": a flag later than 42 clocks reads SILENT. The measured
   lag is 6 clocks at most (+2 instructions), so 42 is seven times it; no SILENT row can be that.
4. *POLLSE1 does not clear what it reads.* If it did not, R would equal V in the FIRES rows (V&R != 0 -> MIXED).
   V & R = 0 in all of them, so it clears (SD:2241-2242, EF-149).
5. The restart question is answered for SETSE1 on LUT read/write events at addresses $1FD/$1FE only; the
   "reset-to-zero" outcome would read $1FC, and RDLUT $1FC is SILENT in both cycles (L142, L147).

Verdict: **SURVIVES**. VOID: no (all six legs held in all three runs).

---

## 8. Arm I, g4-12 PTRA++ / PTRB-- (L173-184)

Raw (3 identical runs): `$123F_FFFC ++ -> $1230_0000 ; $ABC0_0000 -- -> $ABCF_FFFC ; $1230_0100 ++ ->
$1230_0104 ; no update -> $1230_0100`. WRAP-20 needs $1230_0000 and $ABCF_FFFC (the alternatives $1240_0000 /
$ABBF_FFFC differ in bits 31..20): both match. + leg ($1230_0100 -> $1230_0104) and - leg (unchanged) held.
**Reproduced:** PTRA++ **WRAP-20**, PTRB-- **WRAP-20**. Other routes: none (the values are PTR registers read
back after the RDLONG, S:2629-2639). VOID: no.

---

## 9. Arm J, g4-13 SETQ2 + RDBYTE / RDWORD (L185-202)

Raw (3 identical runs): RDBYTE `D $5A5A_D00D D+1 $5A5A_D11D LUT $3C3C_C3C3 $3C3C_C3C3`, RDWORD the same; plain
RDBYTE `$0000_00F0`; SETQ2 RDLONG LUT `$C3B2_A1F0 $1122_3344`; untouched `D $5A5A_D00D LUT $3C3C_C3C3 x2`.

- + legs: plain RDBYTE D = $F0 = SQ_SRC0 & $FF; SETQ2 #1 + RDLONG puts $C3B2_A1F0 and $1122_3344 in LUT[D],
  LUT[D+1]: held. - leg: sentinels unchanged with no read: held.
- RDBYTE / RDWORD after SETQ2 #1: D = SQ_SENT, D+1 = SQ_SENT2, both LUT sentinels intact: j_cls class 0.
**Reproduced:** RDBYTE **NO-WRITE**, RDWORD **NO-WRITE**. **Other routes.** NO-WRITE covers D, D+1, LUT[D],
LUT[D+1] only (four cells); a write elsewhere is not looked for. The + legs show the read path works in the same
engine, but no leg shows that the SETQ2-prefixed RDBYTE itself executed (it would read NO-WRITE if it were
dropped); the header's outcome list does not claim that. VOID: no.

---

## 10. Arm K, g4-8 GETCT WC skew (L203-224)

Raw: wrap 1 even `first low $FFFF_FFF8 last low $0000_001A high 0 step at read 2 (low there -2) ; burst at once:
highs differing 0 span 34`; odd `$FFFF_FFF9 .. $0000_001B ... step at read 2 (low there -1) ... span 34`. Wrap 2
the same with high 1. Both `largest low still old high -3, smallest low with new high -2 -> s = -2`.

- By hand: span 26 - (-8) = 34, 27 - (-7) = 34 = K_SPAN (control); first low >= $FFFF_FF00 and last <= $100
  (brackets the wrap). Step read 2 > 0 (+ leg), highs differing 0 and span 34 (- leg). Low there = first + 2 x
  (2 + 1) = -8 + 6 = -2 and -7 + 6 = -1: **printed**. sE = -2, sO = -1, bE = -4, bO = -3; sLo = max = -3; sHi =
  min = -2; sHi - sLo = 1 so s = -2 on both wraps; kVal = -2 -> `LEADS by 2 clocks`.
- High long 0 on wrap 1 and 1 on wrap 2: one more than the last, so the engine bursts are on successive wraps
  of one running counter (script: spans, steps, s all recomputed).

**Reproduced:** **LEADS by 2 clocks** (the (GETCT, GETCT WC) pair as read). **Other routes.** The header's own:
a constant sampling offset between GETCT and GETCT WC cannot be told from a skew, and the clock of a high read
is taken as low_first + 2 x (index + 1) (premise). The two parities of target pin s exactly (sHi - sLo = 1).
VOID: no.

---

## 11. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| F cog-0 residue | DIFFERS (cog 0 `%0001110` vs `%0000111`; CT1 EVENT 806112) | yes | no |
| A VO-J-090 | LONGS-UNIT | yes | no |
| B LOC | REDIRECTED | yes | no |
| B CALLD | REDIRECTED | yes | no |
| B CALLPA | REDIRECTED | yes | no |
| B SKIPF in cog | CARRIES-ON | yes | no |
| C Z (with SETQ) | Z-FOLLOWS-C | yes | no |
| C Z (no SETQ) | NO-SETQ-Z0 | yes | no |
| C end clock | TIMEOUT-EARLIER by 1 (3 vs 4) | yes | no |
| D WAITINT | AFTER-RUNS-FIRST | yes | no |
| E XBYTE + INT1 | NEVER-AT-1FF (P1 NEXT-ROUTINE, P2 AT-RET) | yes | no |
| G SETSE1 restart | SURVIVES (esa/esb $01 `%100`, $06 `%001`; lag read +1, write +2) | yes | no |
| I PTRA++ | WRAP-20 | yes | no |
| I PTRB-- | WRAP-20 | yes | no |
| J RDBYTE | NO-WRITE | yes | no |
| J RDWORD | NO-WRITE | yes | no |
| K GETCT WC skew | LEADS by 2 clocks | yes | no |

**VOID list:** none.

**Points where I could not reproduce a printed value:** none. Every class, every count, the arm G lag READING
(+1 / +2), arm K's s, arm A's longs landings and arm C's offsets recompute from the raw lines.

## 12. NOT CHECKED

- A recompile and the binary's hash (none in the log).
- That the log came from the intended build and load (operator statement).
- Arm F's cog-0 reading beyond "this load path": L15 shows a flash program (`Hi! from FLASH`) ran in the same
  power cycle before the reset that loaded this image; the header's scope statement (a reset disables every
  cog, SD:240, :2854) is what covers it; the log cannot show it.
- Which of the ROM, interpreter and debugger left cog 0's SE1 set and a CT1 target pending (the arm cannot say).
- Arm G on any SETSE1 event other than SE1 on a LUT read/write at $1FC..$1FE, and any flag later than 42 clocks.
- Values the log does not print (arm A's LOC addresses were taken from the engine image by hand, not from the log).
