# P-J and P-L, Visit-1B re-run: first reading

Logs (git-ignored; read with `grep -a`):
- P-J `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/logs/debug_261112-153305.log` (1351 lines, 2026-11-12 15:33:05, PNut-Term-TS v1.1.2). Line numbers below are this log's.
- P-L `.../tests/logs/debug_261112-153319.log` (2185 lines, 2026-11-12 15:33:19, v1.1.2).

Visit-1 comparison logs: `debug_261112-134418.log` (P-J), `debug_261112-134433.log` (P-L). Visit-1 analyses: `pj-analysis.md`, `pl-analysis.md` in this folder.

## 0. What ran

| | P-J | P-L |
|---|---|---|
| `.bin` in `tests/` | 28,137 bytes, SHA-256 `16dffdbc74ddc66b8170ec9214f797cba48400873c751183f8c426122ad7801f` | 62,120 bytes, SHA-256 `894bb70e43500e8a398f126b6e71f226f24bc111482cb9cc67ba61767ea6e58a` |
| Log download line (line 14) | `Size: 28137 bytes`, `Modified: 2026-11-12T22:30:39.467Z` | `Size: 62120 bytes`, `Modified: 2026-11-12T22:30:44.755Z` |
| `.bin` mtime | 15:30:39.467 -0700 = 22:30:39.467Z | 15:30:44.755 -0700 = 22:30:44.755Z |
| `.spin2` mtime | 15:01:09 (older than the `.bin`) | 15:01:02 (older) |
| Visit-1 `.bin` | 26,897 bytes, `05ef59aa...` | 60,526 bytes, `23e3183c...` |

The logged size and modified instant equal the file's size and mtime, and the SHA-256 values match the ones in the dispatch (`sha256sum`). I did not recompile; the match of size, mtime and hash is what ties the log to the file. `_clkfreq = 200_000_000` in both sources (P-J line 222, P-L line 335).

Method note. I read the logs with `grep -a` and the Read tool. A scripted line-by-line comparison against Visit 1 would have needed a pipe or a redirect, which I was not allowed. In its place I used the non-RAW summary lines (334 lines in each P-L log, identical count), per-pass raw rows for every hub-dependent arm quoted from Visit 1's analysis (checked below), and counted-pattern greps for P-J's F02.

## 1. Summary table

| Item | 1B reading (re-derived from raw lines) | Against Visit 1 | Status |
|---|---|---|---|
| P-J REG, cog `$1F8..$1FD` via `SETQ #511 / WRLONG 0,hub` | hub copy = live PTRA, PTRB, DIRA, DIRB, OUTA, OUTB, 6 of 6, x = 511, 512, 600 x 3 repeats (lines 1193-1195, 1199-1201, 1205-1207) | Visit 1 printed no register values; its six values `$0000_4CE7 $0008_0000 0 0 0 0` are consistent with live registers in an unseeded cog (consistent, not shown) | **new, propose accept** (EF-NNN-a) |
| P-J REG, slots `$1FE`, `$1FF` | `$0000_01F8`, `$4000_0200`; neither equals INA (`$FFFF_FFA5`) nor INB (`$3FFF_5AFF`) read before and after the transfer; class OTHER x 3 verdicts (lines 1196, 1202, 1208) | same two values as Visit 1 (line 1192), different `.bin`, different register state | **new observation, identity open** (EF-NNN-b) |
| P-J F02 (359 cases) | NOT TAKEN S1/S2/S4/CANC/SKIP x 44 of 44, RDLONG S1/S2/S4 1 of 1; S0 TAKEN; NOSQ NOT TAKEN; FIELD TAKEN | identical in every counted tuple | reproduces EF-138, EF-139 |
| P-J F14 count x 511/512/600, three ops | FULL / WRAP / WRAP (lines 1179-1209); op 2 now also prints `image longs 0 1 88 89` and they equal hub[0], [1], [x], hub[x] positions (1191-1192, 1198, 1204) | same classes | reproduces EF-140 |
| P-J LUT `$1FC`, ALTD `$204` | WRAP read and write; TRUNC9 (lines 1211-1225) | same raw values | reproduces EF-141, EF-142 |
| P-J FIFO | DELAYED x 3, rows identical to Visit 1 (1227-1235) | identical | reproduces EF-143 |
| P-J sweep | RATE 1, LINEAR 1, c 10..17 / 4..11 / 10..17 / 5..12, PHASE class 1 for all 44; profiles identical; rulers held (1237-1347) | identical | reproduces EF-144 |
| P-J RIG FAIL (4 matches), NO READING (3) | all legend text, none real (section 4) | -- | -- |
| P-L COGATN to flag | EXACT 2, with the sender's GETCT less target = 4 in 24 of 24 passes, rulers 2 and 4 (lines 1949-1963) | same figure as Visit 1's assumed derivation | **was held; propose accept** (EF-NNN-c) |
| P-L COGATN to ISR | RANGE 8..9, 24 of 24 with the attention flag (1964-1978) | same | **was held; propose accept** (EF-NNN-c) |
| P-L ATN flag NOT CLEARED, ATN INT flag SET | unchanged (1979-1980) | same | reproduces EF-155 |
| P-L hub arms (H1, H2, H3, I1 hub ISR, I6 hub REP) | every per-pass raw row identical to Visit 1; summary lines identical; only addresses moved (section 5.2) | no shift | reproduces EF-150, 151, 152, 153, 157, 167 |
| P-L other arms (I2, I3, I5, I6, S, F) | all summary and verdict lines equal Visit 1's; two OTHER readings reproduce exactly (CT1 during WAITX h = 6; cog SKIPF across REP 4 3 2 0) | no disagreement | reproduces EF-154, 156, 157, 158, 159-166 |
| P-L RIG FAIL / NO READING / HUNG | none printed (search, section 5.1) | -- | -- |

No disagreement with any accepted Visit-1 entry was found. Differences that are not disagreements are in section 6.

## 2. P-J, re-derivation

### 2.1 F02 (lines 24-1176)

Counts by `grep -a -c -E` over the log (every command one plain grep):

| Check | Expected | Found |
|---|---|---|
| `Cog0  CASE ` lines | 359 (45 x 8, RDLONG has no FIELD) | 359 |
| `CASE x NOSQ/S1/S2/S4/CANC/SKIP class 2` | 270 | 270 |
| `CASE x S0/FIELD class 1` | 45 + 44 = 89 | 89 |
| S1 lines whose class, mask and all three repeat tuples are `[2 mask(01 or 10) c_n=1 Q=3]` x 3 | 45 | 45 |
| S2 tuples `[2 mask 2 3]` x 3 | 45 | 45 |
| S4 tuples `[2 mask 4 3]` x 3 | 45 | 45 |
| CANC and SKIP tuples `[2 mask 0 3]` x 3 | 90 | 90 |
| NOSQ tuples `[2 mask 0 2]` x 3 | 45 | 45 |
| S0 tuples `[1 mask(0F or F0) 0 3]` x 3 | 45 | 45 |
| FIELD tuples `[1 mask 0 2]` x 3 | 44 | 44 |
| PROBE lines `premise held (1 yes) 1` | 45 | 45 |
| `VERDICT x S1/S2/S4/CANC/SKIP: NOT TAKEN ... Q after $0000_0003` | 223 (44 x 5 + 3) | 223 |
| `CONTROLS: probe Q = 2, S0 TAKEN, NOSQ NOT TAKEN, FIELD TAKEN` | 45 | 45 |
| SUMMARY S1, S2, S4, CANC, SKIP `of 44: 0 44 0 0 0` | 5 lines | lines 1097, 1114, 1131, 1148, 1163 |

45 + 45 + 45 + 90 + 45 + 45 + 44 = 359, so every case is in the pre-registered set; no OTHER, STALE, NO READING, UNSTABLE or premise failure. By hand, RDLONG lines 26-46 read as Visit 1: NOSQ f_r0 only, c_n 0; S0 f_r0..f_r3, mask `$F`; S1/S2/S4 f_r0 only with c_n 1/2/4; CANC and SKIP f_r0 only, c_n 0 (EF-108 reproduced, lines 47-48); DIRL lines 53-60 (`DIRA $FF -> $FE` for NOSQ and S1, `-> $F0` for FIELD and S0).

### 2.2 F14 (lines 1177-1347)

| Arm | Raw (verbatim) | Reading |
|---|---|---|
| op 0 x 511 | LUT `[0 1 88 89 511] $A500_0000 $A500_0001 $A500_0058 $A500_0059 $A500_01FF`, non-SENT `$0000_0200` (1179) | FULL, control |
| op 0 x 512 / 600 | `$A500_0200 ...`, 512 non-SENT (1181); `$A500_0200 $A500_0201 $A500_0258 $A500_0059`, 512 (1183) | WRAP |
| op 1 x 511 / 512 / 600 | hub `[511 512 513 x x+1]`: `$B600_01FF $5E5E_5E5E $5E5E_5E5E $B600_01FF $5E5E_5E5E`, 512 (1185); x 512: `$B600_01FF $B600_0000 $5E5E_5E5E`, `$0000_0201` (1187); x 600: `$B600_0000 $B600_0001 $B600_0058 $5E5E_5E5E`, `$0000_0259` (1189) | FULL, WRAP, WRAP |
| op 2 x 511 | hub `[0 1 88 89 511]` `$F602_53F8 $FB06_5501 $FD62_621A $FD62_5628 $4000_0200`, `[512 513 x x+1]` `$5E5E_5E5E $5E5E_5E5E $4000_0200 $5E5E_5E5E`, 511 non-SENT (1191); image longs 0 1 88 89 `$F602_53F8 $FB06_5501 $FD62_621A $FD62_5628` (1192) | FULL; hub equals the image |
| op 2 x 512 | `[512 513 x x+1] $F602_53F8 $5E5E_5E5E $F602_53F8 $5E5E_5E5E`, 512 (1198) | WRAP |
| op 2 x 600 | `[512 513 x x+1] $F602_53F8 $FB06_5501 $FD62_621A $5E5E_5E5E`, `$258` (1204): hub[600] = image long 88 | WRAP |
| `$1FC` / `$100` | read `$1FC`: LUT `[$1FC..$1FF] $A500_0000..03`, `[0..3] $A500_0004..07` (1213); write: hub `[0..9] $B600_01FC..01FF $B600_0000..0003 SENT SENT` (1217); `$100` FULL both (1211, 1215) | WRAP; control FULL |
| EF-067 / ALTD | op 5 PTRA delta 16, op 6 delta 4, block at `$040` (1220-1223); op 7 LUT `[0..7] SENT x4 $A500_0000..03`, delta 0 (1224) | controls held; TRUNC9 |
| FIFO | op 0 `81 81 145 153 x5, 81 81 129 145, 81 81 153 153, 81 81 145 153` (1227-1228); op 1 and op 3 `75 75 139 147 x5, 75 75 123 139, 75 75 147 147, 75 75 139 147` (1230-1234) | DELAYED x 3 |
| sweep | N = 64 profile at p = 0: op 0 and 2 `75..81, 74`; op 1 `69..75, 68`; op 3 `69..76` (1263, 1292, 1319, 1346); +48 for t(64) - t(16) in all four ops | rate 1; as Visit 1 |
| rulers | `F14 rulers held in every run (1 yes) 1` (1347) | held |

### 2.3 The register block (lines 1193-1209)

Raw line 1193 (x = 511, repeat 0); the other eight REG lines carry the same eight values for the same fields:

```
before [PTRA PTRB DIRA DIRB OUTA OUTB INA INB] $0001_2345 $0006_789A $0000_00FF $0000_FF00 $0000_00A5 $0000_5A00 $FFFF_FFA5 $3FFF_5AFF
after  [same]                                  $0001_2345 $0006_789A $0000_00FF $0000_FF00 $0000_00A5 $0000_5A00 $FFFF_FFA5 $3FFF_5AFF
hub[$1F8..$1FF]                                $0001_2345 $0006_789A $0000_00FF $0000_FF00 $0000_00A5 $0000_5A00 $0000_01F8 $4000_0200
match mask $3F  SENT mask $0  class 32
```

The nine lines (x = 511, 512, 600; repeats 0, 1, 2) are identical in every field (checked by eye across lines 1193-1195, 1199-1201, 1205-1207). Gates, from the source (`kreg`, lines 1241-1296): a RIG FAIL would print if a register read before differed from the value set or the register read after differed from the one before, or a driven pin read the wrong level; a NO READING would print if hub[0], hub[1] were not the image or the x = 511 control were not FULL. Neither printed (the class is 32, OTHER). By hand: before = after = the values set (`RG_PTRA` ... ); INA low byte `$A5` = OUTA on driven P0..P7 and INB bits 15:8 = `$5A` = OUTB>>8 on driven P40..P47 (the driven-pin check the source requires, lines 1280-1283).

## 3. The two slots, characterised

What is shown (all from lines 1193-1207):
- Hub slots for cog `$1F8..$1FD` hold exactly the register values read immediately before and after the block write, 6 of 6 in all 9 runs. So the block write transferred them. Whether the hub got the register itself or the RAM bit-for-bit behind it is not separable here (the registers did not change during the run).
- Hub slot `$1FE` holds `$0000_01F8` and slot `$1FF` holds `$4000_0200` in all 9 runs.
- INA read `$FFFF_FFA5` before and after; INB `$3FFF_5AFF` before and after. The hub slots differ from them: slot `$1FE` against INA in the driven byte (`$F8` against `$A5`) and in the 24 undriven bits (0 against all ones); slot `$1FF` against INB in bits 15:8 (`$02` against `$5A`) and elsewhere. So neither slot is the pin input read at the time.
- Both values are unchanged from Visit 1 (line 1192 of `debug_261112-134418.log`: `... $0000_01F8 $4000_0200`), from a different `.bin` (image long 0 `$F602_11F8` then, `$F602_53F8` now), a different register state (Visit 1's first six slots were `$0000_4CE7 $0008_0000 0 0 0 0`) and a rig that did not seed them. Constant across x (511, 512, 600), across 3 repeats (3 fresh cogs), across both builds.

What is not shown:
- The identity of either value. No document says what the RAM at `$1FE`/`$1FF` holds in a normal cog.
- That the slots are independent of the pin state beyond one pin state per run (one INA, one INB value; a different drive pattern was not run).
- Which cog the worker ran in (the cog number is not printed), so a dependence on the cog number is not excluded (the served debug-ROM words carry `!CogNumber`, `debug_interrupt.yaml:79-89`, though the six live values show the ROM is not what the block read returned).
- Anything about `WMLONG`, a block that starts inside `$1F8..$1FF`, or a block read (`RDLONG`) into those addresses.

The arbiter's untested hypothesis, "the cog RAM behind INA/INB rather than the pin inputs", is consistent with the data (not equal to the pins). One fact in the served pages bears on it and should be known before a follow-up is designed. `architecture/cog_state.yaml:247-254` and `architecture/debug_interrupt.yaml:70-74` say that during a debug ISR INA and INB become the readable and writable RAM registers IJMP0 and IRET0, and that a COGINIT sets IJMP0 to `$1F8`. Slot `$1FE` is the INA position and holds `$0000_01F8`. That match is the only numeric lead I found: the documented initial IJMP0 value. Slot `$1FF` (the INB position) holds `$4000_0200`, which has the `{C, Z, 10'b0, PC[19:0]}` shape (C 0, Z 1, PC `$00200`); `cog_state.yaml:253-254` says the initial IRET0 is "Not documented". I do not assert either identification. The match could be a coincidence with a debug-interrupt state left by this rig's DEBUG build (the program is compiled with `-d`), and nothing in the log excludes that.

What a follow-up would need (so that each answer is a measurement):
1. A seeded control on the same block path: write a known long into cog RAM at an ordinary dual-purpose address (`$1F0..$1F7`) and at `$1FE`/`$1FF` by a path that does not use the INA/INB read mux (a block `RDLONG` from hub into `$1F8..$1FF`, and a scalar write to the register address), then `SETQ`/`WRLONG` the eight back and print them beside a scalar read of INA and INB. If the slots follow the seeds, they are RAM; if the write is ignored, that is itself a result.
2. Two or more pin states (drive and read different OUTA/OUTB patterns, and an all-low state) so that "not the pins" rests on more than one level.
3. The cog number printed, and a start by `COGINIT` of a cog that has never run a debug interrupt compared with one after a debug interrupt whose ISR wrote known values to IJMP0 and IRET0 (INA/INB inside the ISR) and then exited. This is the direct test of the IJMP0/IRET0 reading; it needs the debug-interrupt machinery enabled and is the riskiest piece, so it is a separate arm and probably a separate sheet.
4. The same run on a build without `-d` (no DEBUG statements in the worker image), to separate the DEBUG build's state from an architectural one.
5. WMLONG and a block `RDLONG` into the range, because the served lines make claims about both (`wmlong.yaml:20`, `setq_block_ops.yaml:16-17`).

## 4. The 4 RIG FAIL and 3 NO READING matches

`grep -a -n -o -E "RIG FAIL|NO READING"` over the P-J log returns, in full:

| Line | Match | Kind |
|---|---|---|
| 21 | RIG FAIL | the class legend (`... 9 none, 10 RIG FAIL, 11 EF-108 gate ...`), text |
| 1196 | NO READING, RIG FAIL | the class-name list printed in the label of `VERDICT F14 op 2 x 511: hub[$1F8..$1FF] against the registers (SD:3276); class 30 LIVE, 31 SENTINEL KEPT, 32 OTHER, 33 NO READING, 34 RIG FAIL: OTHER: see the match masks` |
| 1202 | NO READING, RIG FAIL | the same label, x = 512 |
| 1208 | NO READING, RIG FAIL | the same label, x = 600 |

All seven matches are legend or label text. The real readings on lines 1196, 1202, 1208 are `OTHER`. No real RIG FAIL and no real NO READING exist in the log. (`HUNG`, `OTHER`, `NOREADING` hits are the legend and the SUMMARY column names, as in Visit 1.)

## 5. P-L, re-derivation

### 5.1 Gates

Case-insensitive search of the P-L log for RIG FAIL, NO READING, HUNG, canary, MIXED returned nothing outside the three NOT REACHABLE lines (1986, 1991, 1996, conditional in-flight lines, as in Visit 1). `OTHER` hits: line 2020 (CT1 in WAITX) and 2141 (SKIPF across REP), and two `note:` lines (2008, 2017) that contain the word. The 24 extra RAW lines against Visit 1 (2185 against 2161) are the sender lines of the new ruler (`RAW I4 ...`, 4 lines x 3 repeats x 2 forms = 24).

### 5.2 COGATN (the held item), lines 352-381, 1949-1980

Sender, now printed (lines 1949-1976): GETCT pair ruler 2 and COGATN-to-no-cog ruler 4 in all six runs (`COGATN gap rep n 2 4`); `GETCT less target` = 4 in every pass of every repeat of both forms (lines 1952, 1956, 1960, 1967, 1971, 1975); `I COGATN sender: GETCT less its target, lowest, highest 4 4` (1961, 1976). So the sender's offset is the same one the poll rows give for the receiver (f2 - f3 = 4). The Visit-1 assumption is now a measurement.

Poll form, by hand. For each pass the program computes s = ts + r1 (the sender's GETCT plus its pair interval 2), p(i) = r0 + 2 + 4i, ub = p(i) - s, lb = p(i-1) - s + 1. Using rep 0: r0 = f2 (353-355: receiver GETCT `55_054_723 ...`), a = f1 (353: bit 20, 20, 20, 19, 19, 19, 19, 18, so i = 11, 11, 11, 12, 12, 12, 12, 13), ts from line 1950 (`55_054_763 55_058_980 55_063_197 55_067_422 55_071_639 55_075_856 55_080_073 55_084_298`).

- pass 0: s = 55_054_765; ub = 55_054_723 + 2 + 44 - 55_054_765 = 4; lb = 1.
- Across passes 0..7: ub = 4 3 2 5 4 3 2 5; lb = 1 0 -1 2 1 0 -1 2.
- Intersection: greatest lb = 2 (passes 3 and 7), least ub = 2 (passes 2 and 6). lambda = 2 exactly, which equals the printed `2 2 0` (line 1962; 0 passes seen by the first poll).

Sender-to-receiver target offsets, rep 0, 1, 2 for passes 0..7, from lines 1951/1955/1959 less 355/359/363: 40, 41, ..., 47 in every repeat (checked individually). In words: a POLLATN whose start is 1 clock after the COGATN's start does not see the strobe, and one that starts 2 clocks after does (passes 3 and 7, and passes 2 and 6). This is the Visit-1 result, now without the stated assumption. What it still depends on: the poll pair being 4 clocks and the sled costing 128 (`f0 = 130` = 128 + BASE 2 in all 24 passes, lines 352, 356, 360), and the CT being one counter for both cogs.

ISR form, by hand: g = f1 + f4 - (ts + 2). Rep 0 (lines 365, 368, 1965): pass 0: 50 + 56_550_629 - (56_550_669 + 2) = 8; pass 1: 52 + 56_554_829 - (56_554_870 + 2) = 9; pass 2: 8; pass 3: 9; pass 4: 8; pass 5: 9; pass 6: 8; pass 7: 58 + 56_580_061 - (56_580_108 + 2) = 9. Rep 2 pass 7 (381, 1973): 58 + 57_652_565 - (57_652_612 + 2) = 9. 8..9 as printed (1977: `8 9 24 24`). Range, not exact: alternate passes land on the next instruction slot, as in the CT1 event (EF-154 L 8..9).

ATN flag in the ISR: f5 = 8,195 = `$0000_2003` in 24 of 24 (369, 375, 381): bit 0 = 1 NOT CLEARED, bit 1 = 1 INT SET. As in EF-155.

### 5.3 Hub readings after the code moved by one slice

The hub layout moved: first hub code `$34C0` -> `$3524`, hub ISR `$3B4C` -> `$3BB0`, hub SKIP site `$3EB0` -> `$3F14`, hub REP routine `$3C2C` -> `$3C90` (lines 23, 27 of each log): +`$64` = 100 bytes = 4 mod 32, one slice, and the H pair distances ORed are `$E0` in both (low five bits 0). The record moved from `$E000` to `$E5C4` (relative to the code, 0 mod 32).

Per-pass raw rows compared with the values Visit 1's analysis quotes (verbatim from the 1B log):

| Row | 1B | Visit 1 |
|---|---|---|
| H hub DJNZ 1 x 8 / 1 x 16 | `123 122 121 120 119 118 117 124` / `251 250 ... 245 252` (124-129) | same |
| H hub REP 1 x 8 / 1 x 16 | `115 122 121 120 119 118 117 116` / `243 250 ... 244` (136-141) | same |
| H hub DJNZ 4 x 8 / REP 4 x 8 | `177 184 ... 178` / `177 176 175 182 ... 178` (130-132, 142-144) | same |
| H hub REP 4 x 16 | `369 368 367 374 ... 370` (145-147) | same |
| H JMP hub to hub | `17 16 15 22 21 20 19 18` (160-162) | same |
| I1 cog main hub ISR f1 | `20 19 26 25 24 23 22 21` (272) | same |
| I1 hub main hub ISR f1 | `22 21 20 19 26 25 24 23` (290) | same |
| explicit CALLD cog to hub / hub to hub f1 | `22 21 ... 15` / `15 22 21 ... 16` (200, 218) | same |
| I6 TRGINT1 in hub REP f1 | `321 320 319 318 317 316 315 322` (533) | same |
| summaries (H 128/0/192, REP J 112/128, hub to hub 13 20, hold-off 4 4) | identical lines 1889-1901, 2001-2026 | same |

No hub reading shifted. Only the code addresses that IRET1 names moved, each by exactly 100: hub main cog ISR IRET1 15,108 -> 15,208 (256), hub REP IRET1 15,428 -> 15,528 (535). The sweep covers all eight hub phases and the per-pass rows are label-relative, so the move does not change a result; it also means these rows do not distinguish the two layouts.

### 5.4 Other arms

I compared 1B's non-RAW lines with Visit 1's (T, H, I rulers, I1, I2, I3, I5, I6) and found the same line text and values except the I4 lines (section 1). For the S block and the F arms I compared 1B's values with the rows Visit 1's analysis quotes and counted the verdict lines of S and F with a fixed vocabulary in both logs: 83 in each. Details that carry values and agree: S block fields-differ = 0 in all 24 sets; S skip `52_209 0 416 416`, `24 0 0 0` x 4; nested REP `5 5 5 5 / 1 3 3 1 / 1 3 3 1 / 1 3 3 1 / 1 3 1 1` x 3; SKIPF patterns 26/14/20/12/14 with the same masks; REP #0,#5 `1 1 0 0`; REP #3,#0 `7 1 0 0`; JMP in REP `1 1 1 0`; SKIP across REP `3 2 1 0`; SKIP inside REP `0 4 1 0`; call forms 48 13 / 16 15; and the two OTHER readings: CT1 during WAITX (212, 349 = `i_wct_a` + 1, h = 6, lines 568-585, 2018-2020) and cog SKIPF across REP `4 3 2 0` (2140-2141, `$0002_0304`). Neither is a new finding (RESULTS.md lines 62-63).

## 6. Disagreements, regressions, differences that are not disagreements

Disagreements with Visit-1 accepted entries (EF-138..144, EF-150..167): none.

Differences that are not disagreements:
- P-J F14 count arm `clocks` (single un-aligned runs, not verdict inputs): op 0 524/525/613 -> 526/527/615 (+2); op 1 520/521/609 -> 522/523/611 (+2); op 2 516/517/605 -> 516/517/605. Each 1B figure is x+1 plus 14 / 10 / 4, inside the swept start-up range for its op (c 10..17 for the LUT read, 5..12 for the LUT write, 4..11 for the cog write), so the +2 is one more phase. EF-140's "clocks = (x+1) + 12 / 8 / 4" is the Visit-1 value at one phase; it is not a rate and 1B does not contradict it.
- P-J op 2 hub[0], hub[1] now `$F602_53F8 $FB06_5501` (image long 0, 1 of the new build), hub[88], hub[89] `$FD62_621A $FD62_5628`: the rig now prints the image longs, and they equal the hub copy; Visit 1's `$F602_11F8 $FB06_1301` are the older build's.
- P-L COGATN: the EXACT verdict now prints the sender's offset (`2 4`), and the ISR verdict reads `RANGE,` where Visit 1 printed it without a class word.
- P-L hub addresses (section 5.3), canary addresses (lines 25-26).

## 7. Draft EF records (new entries only)

Ids are placeholders (`EF-NNN-a`, ...); the ledger header's next id is `EF-193`. Applicability common to all: Rev C P2, one board, bare, 200 MHz (`_clkfreq` 200_000_000), `pnut-ts` v1.55.10 `-d`.

### EF-NNN-a · A `SETQ #511` then `WRLONG 0,hub` from cog `$000` puts the live values of PTRA, PTRB, DIRA, DIRB, OUTA and OUTB into the hub longs for cog `$1F8..$1FD`, the values read just before and just after the transfer — `CONFIRMED`
*KB:* `language/pasm2/wrlong.yaml`; `language/pasm2/wmlong.yaml`; `language/pasm2/concepts/setq_block_ops.yaml`; `language/pasm2/idioms/hub-memory.yaml`; `architecture/debug_interrupt.yaml`; `language/pasm2/special-registers.yaml`
*Kind:* characterization
*Relation to the documents:* contradicts the plain reading of SD:3276 ("RAM registers $1F8..$1FF are special-purpose registers which cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG") for these six registers: a block write transferred them and wrote their values. The served pages restate it (`wrlong.yaml:20`, `setq_block_ops.yaml:16-17`, `:229-230`, `hub-memory.yaml:92-93`). The sentence could be read as "cannot be read as a block into"; it names a write to hub, so I read it as contradicted. WMLONG is not tested.
*Applicability:* Rev C P2, one board, bare, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 28,137 bytes, SHA-256 `16dffdbc74ddc66b8170ec9214f797cba48400873c751183f8c426122ad7801f`; log `debug_261112-153305`; P0-P7 and P40-P47 driven, nothing attached.
*Coverage:* `SETQ x / WRLONG 0,hub` from cog `$000` for x = 511, 512, 600, 3 fresh-cog repeats each, after setting PTRA `$0001_2345`, PTRB `$0006_789A`, DIRA `$FF`, DIRB `$FF00`, OUTA `$A5`, OUTB `$5A00`. **not tested:** WMLONG; a block that starts inside `$1F8..$1FF`; a block `RDLONG` into them; other register values than the one set; a second cog; one board.
*Controls:* registers read before equal the values set and after equal before (no RIG FAIL); driven pins read their levels (INA low byte `$A5`, INB bits 15:8 `$5A`); x = 511 FULL, hub[0], hub[1], hub[88], hub[89] equal the image longs (lines 1191-1192); sentinel fill before each run.
*Support:* repeated (9 runs: 3 values of x x 3 repeats, all identical); first reader only, not yet re-derived.
*Verdicts:* execution completed · observation six of six hub longs equal the register values · conformance violates the plain reading of SD:3276.
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2` register block (cog-write worker, `k_cwr`); log `debug_261112-153305`.
*Result:* `REG x 511 repeat 0 [PTRA PTRB DIRA DIRB OUTA OUTB INA INB] before $0001_2345 $0006_789A $0000_00FF $0000_FF00 $0000_00A5 $0000_5A00 $FFFF_FFA5 $3FFF_5AFF after (same) hub[$1F8..$1FF] $0001_2345 $0006_789A $0000_00FF $0000_FF00 $0000_00A5 $0000_5A00 $0000_01F8 $4000_0200 match mask $3F SENT mask $0 class 32` (line 1193; lines 1194-1195, 1199-1201, 1205-1207 identical).

### EF-NNN-b · The hub longs for cog `$1FE` and `$1FF` after a `SETQ #511 / WRLONG 0,hub` from cog `$000` hold `$0000_01F8` and `$4000_0200`, constant across x, repeats and two builds, and neither is the INA or INB value read before and after — `CONFIRMED`
*KB:* `language/pasm2/concepts/setq_block_ops.yaml`; `architecture/cog_state.yaml`; `architecture/debug_interrupt.yaml`; `language/pasm2/special-registers.yaml`
*Kind:* characterization
*Relation to the documents:* silent on the value (no source says what a block write puts in the hub long for `$1FE`/`$1FF`). SD:3276 is partly consistent for these two: what was written is not the pin input. The served pages say INA and INB are the RAM registers IJMP0 and IRET0 during a debug ISR and that a COGINIT sets IJMP0 to `$1F8` (`cog_state.yaml:247-254`, `debug_interrupt.yaml:70-74`); the first value equals that number, which this record does not claim as its identity.
*Applicability:* as EF-NNN-a; the same two values also in log `debug_261112-134418` line 1192 (`.bin` 26,897 bytes, SHA-256 `05ef59aa763cf60a94dd9cf73bfc9ff01b098bef397368809918fdb814b3f02a`), x = 511, repeat 0 only.
*Coverage:* as EF-NNN-a. **not tested:** the identity of either value; independence from the pin state beyond one state per run; dependence on the cog number (not printed); a cog after a debug interrupt; a build without `-d`; seeding the RAM at `$1FE`/`$1FF`; WMLONG.
*Controls:* as EF-NNN-a; the INA and INB reads before and after the transfer are equal (`$FFFF_FFA5`, `$3FFF_5AFF`), so the mismatch is not a pin change.
*Support:* repeated (9 runs identical; one more run, Visit 1, on a different build, repeat 0 only); first reader only.
*Verdicts:* execution completed · observation constants `$0000_01F8`, `$4000_0200` · conformance not applicable.
*Status:* accepted (the observation; identity open, see section 3)
*How proven:* as EF-NNN-a.
*Result:* hub `[$1FE $1FF]` = `$0000_01F8 $4000_0200` in lines 1193-1207; INA `$FFFF_FFA5`, INB `$3FFF_5AFF`; `hub[511] = $4000_0200` (line 1191); `match mask $3F` (bits 6 and 7 clear).

### EF-NNN-c · A `POLLATN` that starts 2 clocks after a `COGATN`'s start sees the strobe and one that starts 1 clock after does not; the first instruction of an ISR on the attention event starts 8 or 9 clocks after the `COGATN`'s start — `CONFIRMED`
*KB:* `architecture/cog_attention.yaml` (`:64`, `:310`, `:315`); `language/pasm2/cogatn.yaml`; `language/pasm2/pollatn.yaml`; `architecture/event_system.yaml`; `architecture/interrupts.yaml`; `language/pasm2/concepts/event_interrupt_config.yaml`
*Kind:* characterization
*Relation to the documents:* silent (COGATN's own 2 clocks is documented; the clocks to the receiving cog's flag and to an attention interrupt entry are recorded as not documented). Extends EF-155, which holds the flag results from the same arm.
*Applicability:* Rev C P2, one board, bare, no pins, 200 MHz; `pnut-ts` v1.55.10 `-d`; `.bin` 62,120 bytes, SHA-256 `894bb70e43500e8a398f126b6e71f226f24bc111482cb9cc67ba61767ea6e58a`; log `debug_261112-153319`; two cogs, 3 repeats x 8 passes per form.
*Coverage:* a sender cog and the receiver wait for one CT2 time; the sender does `GETCT`, `COGATN` 40 + pass clocks after it (pass 0..7); poll form: 32 pairs of `POLLATN WC` / `RCL` at 4 clocks a pair; ISR form: INT1 on event 14 over 32 `ADD`s. **not tested:** more than two cogs, a strobe to several cogs, a self-strobe, other offsets, an ISR in hub, CT2/CT3.
*Controls:* sender rulers, per run: GETCT pair 2 and GETCT, `COGATN #0`, GETCT 4 (lines 1949, 1953, 1957, 1964, 1968, 1972); sender GETCT less its target 4 in 24 of 24 passes in each form (lines 1952, 1956, 1960, 1967, 1971, 1975); receiver sled 128 (f0 130) in every poll pass; exactly one poll saw the flag in every pass and none by the first poll (`2 2 0`).
*Support:* single run, 24 passes per form; first reader only, not yet re-derived.
*Verdicts:* execution completed · observation poll: EXACT 2 (bounds 2 and 2 over 24 passes); ISR: RANGE 8..9, flag set in 24 of 24 · conformance not applicable.
*Status:* accepted
*How proven:* `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pl-interrupt-timing.spin2` arm I4; log `debug_261112-153319`.
*Result:* `I COGATN poll: latency bounds lower, upper; passes seen by the first poll 2 2 0` (line 1962); `VERDICT I COGATN to flag: EXACT ... 2 4` (1963); `I COGATN ISR: COGATN to ISR lowest, highest; ISR passes with the attention flag, of 8 9 24 24` (1977); `VERDICT I COGATN to ISR: RANGE ... 8 9` (1978); raw sender GETCT `55_054_763 55_058_980 ...`, target `55_054_759 55_058_976 ...` (1950-1951).

Not drafted: every other item reproduces an accepted Visit-1 entry. If the arbiter wants the replicate on record, it belongs in `EF-INDEX.md` notes for EF-138..144 (a second run on `.bin` `16dffdbc...`) and EF-150..167 (a second run on `.bin` `894bb70e...` after the one-slice move), not in new entries; the entries are frozen. EF-155's Coverage line "the attention latency (held)" is answered by EF-NNN-c; that goes in the index row.

## 8. Served YAML a result contradicts or leaves behind (class search over `deliverables/ai/P2/`)

Searches: `grep -rn -F "cannot be transferred"`, and `$1F8..$1FF` / `special-purpose registers which` over `*.yaml`; `grep -rn -i` for COGATN/attention with `latency` or `not documented`.

Contradicted by EF-NNN-a (the plain reading; WMLONG untested, so WMLONG lines are only unsupported):
- `language/pasm2/wrlong.yaml:20` ("... cannot be transferred to hub RAM via SETQ+WRLONG."), source note `:28`.
- `language/pasm2/wmlong.yaml:20` and `:26` (same sentence for WMLONG; not tested here).
- `language/pasm2/concepts/setq_block_ops.yaml:16-17` and `:229-230` ("a save of the full register range does not include them": a block write includes the six, and two further longs are written for INA/INB).
- `language/pasm2/idioms/hub-memory.yaml:92-93` ("Registers $1F8..$1FF cannot be transferred to hub this way").
- `architecture/debug_interrupt.yaml:350` (the same sentence in a debug-interrupt context; the ROM routine saves only `$000..$00F`, so the line may stay if reworded to say what the routine saves).

Not contradicted, left behind (a result now bears on them):
- `architecture/cog_attention.yaml:310` ("Not documented: the clocks from a COGATN to the receiving cog's flag being set"), `:64` and `:315` (ATN interrupt entry latency "not documented"): EF-NNN-c supplies 2 and 8..9. `language/pasm2/cogatn.yaml`'s and `pollatn.yaml`'s own pages carry no latency claim.
- `cog_state.yaml:253-254` ("Not documented: IRET0"): EF-NNN-b has a value for the INB position that has the IRET shape; do not edit until identified.

No served page says "COGATN to the flag is N clocks" with a different N.

## 9. Unexplained, open, not checked

Unexplained:
- The identity of hub slots `$1FE` and `$1FF` (section 3). The `$0000_01F8` equality with the documented initial IJMP0 is a lead, not an identification; `$4000_0200` has no documented counterpart.
- Why P-J's single-run `clocks` for ops 0 and 1 are 2 higher than Visit 1 (section 6); consistent with the phase range, not explained per run.
- The one cog image long that equals `$5E5E_5E5E` (op 2 shows 511 non-SENT for 512 longs, lines 1191, 1204 `$258` for 601): inferred as in Visit 1, not identified (no listing compiled).
- Not new: the CT1-during-WAITX h = 6 and the cog SKIPF-across-REP `4 3 2 0` readings reproduced; mechanisms still unexplained.

Not checked:
- I did not recompile either source; the link between log and file is size, mtime and SHA-256 (section 0).
- I did not compare every P-L RAW line against Visit 1's log mechanically; the comparison is the 334 non-RAW lines (same count), the per-pass rows of every hub-dependent arm (section 5.3), and the value lists of the S and F arms against Visit 1's analysis (section 5.4). A mechanical diff of the RAW sets (timestamps stripped) would close this; it needs a pipe or a redirect, so it is a QUESTION for the arbiter: `diff` of the two logs with the leading `[...]` timestamp removed, e.g. over `grep -a -o -P "Cog0  \K.*"` of each.
- Slot `$1FE`/`$1FF` independence from the cog number and from more than one pin state.
- `ls` verification of the *KB:* paths: all files listed in section 7 exist (`ls` over each, one call).
