# P-A and P-B second read

Independent second reader. I read each source header and the raw log first and derived the verdicts from the printed values. Only then did I open `pa-analysis.md` and `pb-analysis.md`.

- P-A log: `campaigns/2026-11-evidence-trust/tests/logs/debug_261112-134335.log`
- P-B log: `campaigns/2026-11-evidence-trust/tests/logs/debug_261112-134346.log`

`LNN` below is a log line number. Both `.bin` SHA-256 values equal the first reader's. The `.bin` sizes equal the download lines: P-A 23,423 bytes (L14 of its log), P-B 24,109 bytes (L14 of its log). I did not recompile.

## 1. Counts

| | verdict lines re-derived | agree | disagree |
|---|---|---|---|
| P-A | 27 (L49, 63, 64, 84-87, 210, 211, 218-225, 227, 228, 233, 236, 241, 244, 246, 248, 250, 252) | 27 | 0 |
| P-B | 29 per-case readings, plus the 5 group MAP lines and the one extra HA_AUGD PENDING line | all | 0 |

Draft records: 14 in total (8 for P-A, 6 for P-B).
- Agree: 10.
- Claim too wide: 2 (P-A record 7, P-B record B).
- Held, hold confirmed: 2 (P-A record 8, P-B record F).
- Disagree: 0.

## 2. Step 1: my derivation from the raw log

### P-A

**A mask.**
- L21: supervisor cog 0, cogs running `$FF`.
- L22: mask 0 reached no cog.
- L23-30: mask 1<<n reached exactly cog n, n = 0..7.
- L31-39: masks `$100`..`$8000` and `$FF00` each reached no cog.
- L40-48: all nine classes are 1 (IGNORED).
- Verdict IGNORED (L49) agrees. The controls hold in both directions.

**A interrupt.**
- Three workers, each with n0 = 0, c1 = 1, f1 = 1, c2 = 1, f2 = 1, c3 = 0, f3 = 1 (L50-61).
- The gates hold: negative count 0, positive control 1, INT1 off gives count 0 with the flag set.
- c1 = c2 = 1, so INTERRUPTS in 3 of 3 (L62-63).
- The flag after the ISR is 1 in both cases (L64). Agree.

**B.**
- PTRB equals S in all six test cases (L67, 69, 71, 73, 77, 79). Cases 3 and 4 have S bit 20 and bit 31 respectively, and the full 32 bits appear. Controls L65 and L75 are fine.
- PTRA equals Q in the five SETQ cases (L67, 71, 73, 75, 77). Q = `$0018_0000` has bits above 19 set, so FULL cannot be mistaken for LOW20. The control at L81 reads Q = `$0001_2340`.
- PTRA is 0 in the three no-SETQ cases (L65, 69, 79). Cases 2 and 7 follow SETQ cases 1 and 6 with different Q, so a stale Q would have shown.
- All four verdicts (L84-87) agree.

**C.**
- The base is 2 (L88-90). NOP NOP is 6, giving 4. WAITX #10 reads 14, giving 12. WAITX #11 reads 15, giving 13. The WRLONG sweep reads 12..5, which is eight distinct values.
- All five taken forms read raw 8, giving cost 6, flat in every pass and repeat (L103-117). That is FOUR, and the arm verdict (L223) agrees.
- Not-taken TJZ + NOP reads 6, giving 4. JMP to NOP NOP reads 10, giving 8 = 6 + 2. Both agree.
- Hub JMP D aligned reads 19 18 17 24 23 22 21 20. Lowest cost is 15, highest is 22 (L226). That is "MIN 13" and WITHIN. Agree.

**D cog.** Lowest and highest costs, minus the base of 2:

| form | lowest / highest at offset 0 | lowest / highest at offsets +1, +2, +3 |
|---|---|---|
| CALLA | 7 / 14 | 8 / 15 |
| CALLB | 7 / 14 | 8 / 15 (offset +1 only) |
| RETA | 13 / 20 | 14 / 21 |
| RETB | 13 / 20 | 14 / 21 (offset +1 only) |

- Return addresses read back at PTRx: `$54` for CALLA and `$58` for CALLB.
- `CALL #\abs` costs 6 flat; CALLA +0 lowest is 7, so +1 over CALL for the best pass only. Highest is 14.
- STRADDLE +1 and the +1 OVER CALL line agree.

**D hub.**
- CALLA reads 32..25 in every one of the four cases (L181-192).
- CALLB reads 28..21 in every one of the four cases (L193-204).
- JMP D reads 19 18 17 24 23 22 21 20 for both aligned and unaligned targets (L136-141).
- NEITHER, NEITHER and NO ALIGNMENT COST (L248, 250, 252) agree with the raw values. These three are held.

### P-B

- **Controls.** All read their documented values in all three repeats, and RIG OK (L518) is right.
  - C_SINGLE: +4, n 1, start 16.
  - C_BLK: +16, n 4.
  - C_EF067: +4, n 4, start 16, which reproduces EF-067.
  - C_ALTD1: +4, n 1.
  - C_PRB_D: probeD `$1357_9AAA`.
  - C_PRB_S: probeS `$2468_AC55`.
  - C_ALTS1: PTRB `$52A4` to `$52A8`, start 32, PTRA 0.
- **ALTx group, 10 cases.**
  - Six D-side cases give delta 4, where 1, start 16, n 4. That is E1: ALTR, ALTB, ALTSN, ALTSB, ALTSW and ALTI.
  - Four S-side cases give delta 0, ptrbDelta 4, start 32, n 4. That is SUB-E1: ALTS, ALTGN, ALTGB and ALTGW.
  - Region B stays all SENT, so there is no landing at the literal D.
  - The three single cases (S_ALTGN1, S_ALTGB1, S_ALTGW1) give `0 4 1 32 1`: SUB-BLOCK.
  - MAP counts 0 6 0 0 0 0 0 4 and 3 SUB-BLOCK (L553, 555): agree. The MIXED label here is one behaviour under two labels.
- **Pointer forms, 7 cases.**
  - ptra--, ptrb++ and ptrb-- give delta ±4, start 16, n 4: E1 (L209, 290, 317).
  - ++ptra and ++ptrb give start 17, and --ptra and --ptrb give start 15, with ±4: E1 PLAIN ADDRESS (L236, 263, 344, 371). The block-form controls start at 20 and 12 (L227, 254).
  - MAP 3 + 4 is a real post- against pre-modify split: agree.
- **Kinds, 5 cases.** All give delta +4, n 4, E1 (L386, 398, 413, 428, 440). The region lines show the ALTD target holds the data and the trap values are absent. Agree.
- **AUG cases.**
  - HA_AUG: +24, n 4. The block step would be +16 and the plain step is 24, so E1.
  - HA_ABS: n 4, no PTRx, BLOCK.
  - HA_FILL: +4, n 4, E1. The 9-bit fill control gives +16.
  - HA_AUGD: delta +4, n 4, start 16, spill 3, probeD `$1357_9AAA`, in all three repeats. The rig classes it OTHER because spill is not 0, and the PENDING line follows from probeD. Agree.
  - MAP 1 / 2 / 1 is MIXED: agree.

## 3. Step 2: rulings on the draft records

### P-A

| # | Draft record | Ruling |
|---|---|---|
| 1 | COGATN D[15:8] ignored | **AGREE** |
| 2 | Self strobe raises the INT1 attention interrupt | **AGREE** |
| 3 | COGINIT S to PTRB, 32 bits | **AGREE** (nit below) |
| 4 | SETQ to PTRA, 32 bits; no SETQ gives 0 | **AGREE** |
| 5 | Taken branch + next instruction = 6 | **AGREE** |
| 6 | Hub JMP D 15 best, 22 worst | **AGREE** |
| 7 | Cog CALLA/CALLB/RETA/RETB straddle +1; CALLA is one more than CALL | **CLAIM TOO WIDE** |
| 8 | Hub alignment/straddle null | **HELD, hold confirmed** |

**Record 7.** The title says "`CALLA` costs one more than `CALL`".
- Only the best pass supports that: CALLA +0 lowest is 7 and CALL is a flat 6.
- CALLA's highest is 14, so across passes it costs 1..8 more.
- The record's own verdict line says "best pass"; the title must say so too.
- Write "CALLA's lowest cost (best of eight hub phases) is one more than the flat CALL cost of 6".
- The four straddle claims (+1 at lowest and highest) are exact, and the cited CSV rows 320-323 and 404-405 are real.

**Record 3.** "The start address is taken from S[19:0]" is an inference from the cogs having started and run the image at the low-20-bit address. The first reader said so in its section 2. Keep that as a Result note, not a verdict. The width claim itself is directly measured.

**Verbatim.** Records 3 and 7 abbreviate their Results: `$0` for `$0000_0000`, "…" and "+1/+2/+3" in clock lists. Enter the ledger Results with the printed values.

**Record 6.** Say "branch + NOP, GETCT interval removed" in the title. The 15 and 22 include the 2-clock NOP. That is safe, since the hub NOP NOP control reads 4.

**Record 5.** The arithmetic holds. The hardware manual (HM) says the instruction following a branch takes "at least five" (HM:394, 438). If the JMP takes at least 2, the total would be at least 7, and 6 was measured. The record rightly refuses to split the 6.

**Record 8, held reason.** One unaligned offset (+1) and one slot phase, for a documented +1. It is a negative measured once.

Two more reasons not to record it:
- The rig never confirmed that execution began at the byte `$1D95`. The `layout right` check is label arithmetic only, and the bytes there were not dumped. The first reader says the same: "I did not independently check the byte at which fetch began." I tried to read the bytes from the `.bin` at file offset `0x1D54`. They do not look like the expected NOP (zero), so the `.bin` offset does not equal the hub address, and I could not settle it.
- Hub CALLA and CALLB at the same cases differ by 4 clocks (23 against 19), which is unexplained.

### P-B

All six records share one applicability string and the same controls. The cited lines are real: SD (the `p2-documentation.txt` numbering) lines 198-199, 7220-7222, 7254-7266, 6925-6951 and 1101-1102; CSV:432-433; the log lines I spot-checked (L50, 74, 83, 101, 155, 164, 209, 227, 236, 254, 386, 413, 440, 446, 455, 482, 503, 509-515).

| # | Draft record | Ruling |
|---|---|---|
| A | ALTx set, ten instructions, E1 | **AGREE** |
| B | N-field family acts on a RDLONG | **CLAIM TOO WIDE** |
| C | ALTD at seven pointer forms | **AGREE** |
| D | ALTD at five transfer kinds | **AGREE** |
| E | AUGS index/absolute and assembler AUGD fill | **AGREE** |
| F | Lone AUGD | **HELD, hold confirmed** |

**Record B.** The title says ALTSN/B/W and ALTGN/B/W act "with or without a preceding SETQ".
- ALTS* were run only with `setq #3`.
- ALTG* were run both with (H cases) and without (S_ALTG*1 cases).
- Narrow it to "ALTSN/B/W with SETQ; ALTGN/B/W with and without".
- The first reader's Coverage line already says ALTS* have no no-SETQ case; the title contradicts it.

**Record A.** Fine. For S-side cases, "the pointer that supplies the address" is PTRB, as measured. The title's scope (N = 0, one pointer form, 4 longs) is carried in the Coverage line. Keep that line.

**Record C.** The pre-modify address result, "the whole PTRx expression reverts to the plain one", is a new measurement beyond SD:197-200. The record states that the documents are silent on the transfer address. That is the right framing.

**Record E.** Fine. HA_ABS has no PTRx, so it is a count result only, which the record says.

**Record F, held reason.** The rig's own classification for it is OTHER, because spill 3 is unexplained and its location is not printed. A recorded `CONFIRMED` entry would carry an unexplained anomaly. The reasoning is sound.

**Group MAP lines.** The MIXED labels are not new findings. Record the case lines, not "MIXED".

## 4. What the first reader missed or glossed

1. P-A record 7: "CALLA costs one more than CALL" holds for the best pass only (above).
2. P-B record B: the title overstates the SETQ coverage of ALTS* (above).
3. P-A record 8: the unaligned target's fetch start was never verified from the bytes. It is an extra reason to hold, and it should be resolved before any hub-alignment claim is made. A rig change that dumps `$1D94..$1D9F` and the `$1D54` block from the cog's own view would settle it.
4. Result abbreviations in P-A records 3 and 7, and the compressed region lists in P-B (`$A5A0_0010..13`, `$C1C2_C3D2..D5`). I checked the region values against the log: L237, L387 and L510 are correct. Printed Results should list the values.
5. The first reader cites `Spin2_interpreter.spin2:1109` for `COGATN(mask)` passing all 32 bits. I did not open it. It is not needed for the record; it is context only.
6. Nothing is wrong with the CSV and SD cites. P-A uses CSV row numbers (column 1) and P-B uses CSV file lines. Both read as stated. Name the convention in the ledger entries.

## 5. KB paths

I checked that every `*KB:*` path in the 14 records exists, except the `VO-J-07x` IDs, which are in `VERIFICATION-OPPORTUNITIES.md` (lines 116-120). That includes `language/spin2/methods/cogatn.yaml`, `language/spin2/methods/coginit.yaml`, `architecture/cog_attention.yaml` and `architecture/silicon_errata.yaml`.

## 6. Not checked

- No recompile, so the `.bin` matches a fresh compile on the arbiter's word only.
- The PASM2 manual p.63 footnote, the pasm2 manual p.57 table, and CSV rows 1, 174 and 403 were not opened. The other HM, DS, SD and CSV lines cited were opened.
- The EF-099 and EF-067 ledger text was not re-read; I located their entries.
