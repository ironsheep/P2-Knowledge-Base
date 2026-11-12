# P-B E1 map — design (test-evidence-trust-pb-e1-map.spin2), revision 2

Sources, cited by FILE LINE throughout:
SD = `engineering/ingestion/sources/silicon-doc/p2-documentation.txt`;
CSV = `engineering/ingestion/sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`;
EF = `engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md`.

Changes from revision 1 (review): S-side ALTx now substitute a visibly different S (ptrb++), with
PTRB recorded, plus a positive control C_ALTS1 and three single (no-SETQ) ALTGx cases; N-field
analysis and a NOT AS RDLONG reading for the six N-field ALTx; CSV cited by file line; `same()`
compares PTRB delta and probes; MIXED text names form-dependent mechanisms; literal-D n=1 noted as
OTHER; a runtime table-alignment check.

## 0. The question and the vendor statement

SD:197-210 (KNOWN BUGS): "Intervening ALTx/AUGS/AUGD instructions between SETQ/SETQ2 and
RDLONG/WRLONG/WMLONG-PTRx instructions will cancel the special-case block-size PTRx deltas. The
expected number of longs will transfer, but PTRx will only be modified according to normal PTRx
expression behavior." EF-067 (EF:989-1012) measured it for ALTD only. The map asks, per intervening
instruction and pointer form: is the block whole, where did it land, what PTRx step results.

Full ALTx set, CSV:126-147: ALTSN, ALTGN, ALTSB, ALTGB, ALTSW, ALTGW, ALTR, ALTD, ALTS, ALTB, ALTI.
No ALTGS (or other ALT mnemonic) exists in the CSV.

## 1. Measurement (shared)

EF-067's construction (`campaigns/2026-09-p2-errata-predictions/tests/test-o17-setq-altd-block-ptr-delta.spin2`):
sentinel-filled destination and trap regions, hub source long k = RS_BASE+k, pointer before/after in
a launched PASM cog. Additions:
- Fresh cog per run: 60 cases × 3 repeats = 180 launches. Case code ("core", ≤ 12 longs) copied to
  cog $100 by `setq #11 / rdlong $100, c_corep` (adjacent, documented form), run in cog execution,
  ending `jmp #\w_post`.
- PTRA (read cases) at source long 16. S-side cases: PTRB at source long 32, PTRB before/after
  recorded (R_BB/R_AB); other cores leave them 0.
- start = first landed value − pattern base (measured). n = longs in order from it.
- spill = non-SENT slots in every region/guard minus n. dmg = cog $000..$07A (harness + constants;
  region A at $07B) differing from the hub image.
- Probes after every transfer: `wrlong #$0AA, c_pdp` (pending AUGD), `mov c_ps, #$055` (pending AUGS);
  three guard longs after the probe-D target catch a SETQ that survived the transfer.
- `tables()` at start: core addresses strictly ascending from @x_single to @x_augd, every name
  non-zero, and the long after the last table row is CT_END; else RIG FAIL and nothing runs.
- No pins; `_clkfreq = 200_000_000`; `DEBUG_COGS = %0000_0001` (EF-057).

Verified encodings (pnut-ts 1.55.10 `-d -l`, hub image):
- rdlong w_a+2,ptra++ `$FB04FB61` (S=$161). ptrb++ `$FB04FBE1` (S=$1E1, at x_bpp1_t). ptra-- $17F,
  ++ptra $141, --ptra $15F, ptrb-- $1FF, ++ptrb $1C1, --ptrb $1DF (SD:6965-6972).
- S-side constants: `mov c_sid,#$1E1` `$F6053FE1`; `mov c_gnid,##S_SUB<<3` = AUGS n=7 + `#$108` →
  $F08; `##S_SUB<<2` = AUGS n=3 + `#$184` → $784; `##S_SUB<<1` = AUGS n=1 + `#$0C2` → $3C2 (the `##`
  binds the whole shifted expression). c_rsrcb = c_rsrc + 64 (`add …,#$40`).
- ALTS `$F9953E00` (1001100_10), ALTGN `$F95D4000` (1001010_11), ALTGB `$F96D4200` (1001011_01),
  ALTGW `$F97D4400` (1001011_11); in each S-side block core setq/ALTx/rdlong are consecutive hub
  longs ($464/$468/$46C for H_ALTS). D-side opcodes as revision 1 (ALTR 1001100_00, ALTB 1001100_11,
  ALTSN 1001010_10, ALTSB 1001011_00, ALTSW 1001011_10, ALTI 1001101_00 S=$020).
- AUG words, fills, setq/setq2: as revision 1 (ptra++[##24] → S $00B0_0018; ##H_ABS → $7_0000;
  ##FILL_V → $9A8B_7C6D; augd n=$09ABCD; augs n=$123456).
- Name strings assemble in case order (`C_PRB_S`, `C_ALTS1`, `H_ALTR` … `H_ALTI`, `S_ALTGN1` …
  `S_ALTGW1`, `P_AMM_1` … `HA_AUGD`), so the `{ }` continuations joined; CT_END at ctab+60×13×4.
- DEBUG data 383 of 15872 bytes; .bin 24109 bytes.

## 2. N field (review item 2)

SD:1101-1102: the nibble/byte/word ALTxx "modify either the S or D field, as well as the N field of
their associated and subsequent nibble, byte, or word instruction". N bit positions in those
instructions: SETNIB/GETNIB `100000N NNI` / `100001N NNI` (CSV:108, CSV:110) → bits 21..19;
SETBYTE/GETBYTE `1000110 NNI` / `1000111 NNI` (CSV:114, CSV:116) → bits 20..19; SETWORD/GETWORD
`1001001 0NI` / `1NI` (CSV:120, CSV:122) → bit 19. RDLONG `1011000 CZI` (CSV:178): bit 21 is the
opcode's last bit (0), 20 = C, 19 = Z; this rig's RDLONGs have no WC/WZ (encoded bits 21..19 = 000,
from `$FB04FB61`). Every N here is 0 (index low bits 0). How the N field reaches a non-nibble/byte/
word instruction is not documented. Consequences in the program:
- F_NWR flag on H_ALTSN, H_ALTGN, H_ALTSB, H_ALTGB, H_ALTSW, H_ALTGW, S_ALTGN1/GB1/GW1.
- NOT AS RDLONG reading for them when no source long landed in any region (raw values printed).
- A literal-D landing (D-side) or literal-S kept (S-side) on them prints a second line: "this ALTx
  also writes an N field into the RDLONG, so why … is not established". No "does not redirect a
  RDLONG" claim is made for them.

## 3. Reading logic

Per run: delta (case pointer), ptrbDelta, where ∈ {NONE, INT, LIT, BOTH}, start, n, spill, dmg,
probeD, probeS. Table per case: N, BLK, PL, BS, PS, REDIR, ROLE, GRP, DEP1, DEP2, SS, NWR.

classify:
1. before ≠ loaded (PTRA; and PTRB = long 32 for SS) → OTHER (and RIG FAIL harness).
2. NWR ∧ where NONE → NOT AS RDLONG.
3. probes not as expected (HA_AUGD: probeD ∈ {$0AA, pending}), spill ≠ 0, or dmg ≠ 0 → OTHER.
4. KD_NONE (probe controls): delta 0 ∧ where NONE → PROBE, else OTHER.
5. SS → `sside`: where must be INT;
   start == 32 ∧ delta(PTRA) == 0: ptrbDelta==BLK ∧ n==N → S SUBSTITUTED BLOCK STEP; ==PL ∧ n==N →
   S SUBSTITUTED E1; ==PL ∧ n==1 → S SUBSTITUTED SETQ LOST.
   start == BS(16) ∧ ptrbDelta == 0: delta==BLK ∧ n==N → LITERAL S KEPT BLOCK STEP; ==PL ∧ n==N →
   LITERAL S KEPT E1; ==PL ∧ n==1 → LITERAL S KEPT SETQ LOST. Else OTHER.
6. INT: BLOCK STEP / E1 / E1 PLAIN ADDRESS / SETQ LOST (revision 1 rules).
7. LIT ∧ REDIR: LITERAL D BLOCK STEP (delta BLK, n N) / LITERAL D E1 (delta PL, n N). A literal-D
   landing of one long with the plain step is deliberately OTHER (review item 6).
8. else OTHER.
cread: any repeat hung → NO READING (hung); any repeat differs from repeat 0 in reading, delta,
ptrbDelta, where, start, n, spill, dmg, probeD, probeS → NO READING (repeats disagreed).
Every value in a reading is measured; BLK/PL/BS/PS/32 are source constants.

## 4. Controls (RIG FAIL unless the required reading in every repeat)

| Case | Form | Required | Oracle |
|---|---|---|---|
| C_SINGLE | rdlong ptra++ | BLOCK (+4, n1, 16) | SD:6946-6947, SD:6974 |
| C_BLK | setq #3; rdlong ptra++ | BLOCK (+16, n4, 16) | SD:7236-7239 |
| C_ALTD1 | altd; rdlong ptra++ (lit D = B) | BLOCK (+4, n1, at A) | EF:1007 |
| C_EF067 | setq #3; altd; rdlong ptra++ | E1 (+4, n4, at A, 16) | EF:1000 |
| C_PRB_D | augd alone | PROBE (n<<9 \| $0AA from the encoded AUGD) | CSV:433 |
| C_PRB_S | augs alone | PROBE (n<<9 \| $055) | CSV:432 |
| **C_ALTS1** | alts c_sid(=$1E1); rdlong w_a+2, ptra++; no SETQ | S SUBSTITUTED (n1 from long 32, ptrbDelta +4, delta 0) | CSV:143 (the one-operand alias used, `ALTS D`: "Alter S field of next instruction to D[8:0]"; full form CSV:142), SD:6946-6947 + SD:6945 (S=1 PTRB) |
| P_AMM/APP/AM/BPP/BMM/BP/BM _1 / _B | plain / block per form | as revision 1 | SD:6945-6947, SD:7117-7145 examples, SD:7220-7266 |
| CK_WR, CK_WM | setq #3; wrlong/wmlong ptra++ | BLOCK +16 | SD:7195-7208; CSV:247 (WRLONG), CSV:172 (WMLONG: "Write only non-$00 bytes … Prior SETQ/SETQ2 invokes cog/LUT block transfer"); SD:7220-7239 |
| CK_Q2RD | setq2 #3; rdlong LUT ptra++ | BLOCK +16 | SD:7185-7193, CSV:178, EF:1005 |
| CK_Q2WR, CK_Q2WM | setq2 #3; wrlong/wmlong LUT | BLOCK +16 | SD:7210-7218, CSV:247, CSV:172 |
| CA_AUGPL, CA_ABSREG, CA_ABS1, CA_FILL9, CA_FILL1 | as revision 1 | BLOCK | SD:6925/6931/6936/7153; SD:7179-7183; SD:6935; SD:7196-7199; CSV:433 |

Checks: harness (before = loaded, PTRA and for SS PTRB) per run; S check (x_bpp1_t S = S_SUB, S_SUB ≠
S_PAPP, every S-side transfer S = S_PAPP); tables(). Gates: every hazard needs C_SINGLE, C_BLK,
C_ALTD1, C_EF067, C_PRB_D, C_PRB_S plus DEP1/DEP2; every SS case also needs C_ALTS1 (DEP1) and the S
check.

## 5. Cases

### 5.1 ALTx group (10), `setq #3 / ALTx / rdlong …, ptra++`, N4, BLK +16, PL +4, BS=PS=16
- D-side (ALTR, ALTB, ALTSN, ALTSB, ALTSW, ALTI): target region A, literal D region B. Readings:
  BLOCK STEP, E1, SETQ LOST, LITERAL D BLOCK STEP, LITERAL D E1, OTHER, NO READING; for ALTSN/SB/SW
  also NOT AS RDLONG and the N-field caveat on LITERAL D. Index values: ALTB (w_a+2)<<5 (CSV:144
  D[13:5]); ALTSN <<3 (CSV:126 D[11:3], N=D[2:0]=0), ALTSB <<2 (CSV:130), ALTSW <<1 (CSV:134);
  ALTR w_a+2 (CSV:139); ALTI (w_a+2)<<9 with S=%000_100_000 (SD:1221-1230 %DDD=1xx substitute,
  x0x stays; %RRR=000 SD:1212; %SSS=000).
- S-side (ALTS, ALTGN, ALTGB, ALTGW): literal S ptra++ (PTRA long 16), substitute ptrb++ (PTRB long
  32); literal D region A. Index: ALTS $1E1 (CSV:143 D[8:0]); ALTGN $F08 (CSV:128 D[11:3], N=0);
  ALTGB $784 (CSV:132 D[10:2]); ALTGW $3C2 (CSV:136 D[9:1]). Readings: S SUBSTITUTED {BLOCK STEP, E1,
  SETQ LOST}, LITERAL S KEPT {BLOCK STEP, E1, SETQ LOST}, OTHER, NO READING; ALTGx also NOT AS
  RDLONG and the N-field caveat on LITERAL S KEPT.
  Alternatives distinguished: substitution applied (data from 32, PTRB moves) vs not (data from 16,
  PTRA moves); within each, block step vs plain step vs one long.
  Oracle: BLK/BS SD:7236-7239 (with SD:6945 for PTRB); PL SD:6946-6947, SD:200.

### 5.2 ALTx single group (3): S_ALTGN1, S_ALTGB1, S_ALTGW1 — `ALTGx / rdlong w_a+2, ptra++`, no SETQ
Question: does an ALTGN/ALTGB/ALTGW substitute a RDLONG's S at all (CSV:128/132/136 name only
GETNIB/ROLNIB, GETBYTE/ROLBYTE, GETWORD/ROLWORD)? N1, BLK=PL=+4. Readings: S SUBSTITUTED (one long
from 32, PTRB +4, PTRA 0), LITERAL S KEPT (one long from 16, PTRA +4, PTRB 0, with N-field caveat),
NOT AS RDLONG, OTHER, NO READING. Not controls; read beside the block cases (a block case reading
LITERAL S KEPT beside a single reading S SUBSTITUTED says the SETQ, not the ALTGx, matters).

### 5.3 Pointer group (7), kind group (5), AUG group (4)
Unchanged from revision 1 (pointer: H_AMM/APP/AM/BPP/BMM/BP/BM with BLK/PL/BS/PS ±16/±4, 16|20|12 /
16|17|15; kind: HK_WR, HK_WM, HK_Q2RD, HK_Q2WR, HK_Q2WM; AUG: HA_AUG, HA_ABS, HA_FILL, HA_AUGD
with its CONSUMED/PENDING/OTHER probe reading).

### 5.4 Group summaries
Counts [BLOCK E1 E1PA SINGLE LITD-BLOCK LITD-E1 SUB-BLOCK SUB-E1 SUB-SINGLE LITS-BLOCK LITS-E1
LITS-SINGLE NOTRDLONG OTHER NOREADING] (NREC = 13 recognised + OTHER + NO READING). Rules unchanged;
MIXED text: "the cases gave different recognised readings; across pointer forms this can be a
mechanism that depends on the form (post- against pre-modify): the map is in the case lines".
Groups: ALTx, ALTx single, pointer, kind, AUG. `same()` now compares delta, ptrbDelta, where, start,
n, spill, dmg, probeD and probeS.

## 6. Hand-trace (§1.5.2 rule 7) — changed logic; revision-1 traces 1-15 stand, re-checked below

Clean common fields: spill 0, dmg 0, probeD $0AA, probeS $055, before right.

S-side (H_ALTS: N4, BLK16, PL4, BS16, SS1, NWR0):
S1. S SUBSTITUTED E1: A[2..5] = $A5A0_0020..23, delta 0, ptrbDelta 4. locate: runs(A) v=$20<48 →
    s=32, n=4; B SENT → INT,32,4. classify: thb ✓ (PTRA=@hsrc+64, PTRB=@hsrc+128); NWR0; clean;
    SS → sside: INT; s==32 ∧ dA==0: dB 4 ≠ BLK 16; dB==PL ∧ n==4 → R_SE1. ✓
S2. S SUBSTITUTED BLOCK STEP: same, ptrbDelta 16 → first test → R_SBLOCK. ✓
S3. S SUBSTITUTED SETQ LOST: A[2]=$..20 only, ptrbDelta 4 → n=1 → tests 1,2 fail (n), 3 ✓ → R_SSINGLE. ✓
S4. LITERAL S KEPT E1: A[2..5]=$..10..13, delta 4, ptrbDelta 0 → s 16; first branch fails (s≠32);
    s==BS ∧ dB==0: dA 4==PL ∧ n4 → R_NE1. ✓  (BLOCK: delta 16 → R_NBLOCK; one long → R_NSINGLE.)
S5. Mixed signals → OTHER: data from 32 but delta(PTRA) 4 → branch 1 needs dA==0 ✗, branch 2 needs
    s==16 ✗ → R_OTHER. Data from 16 but ptrbDelta 4 → R_OTHER. Data from 16 with both 0 → R_OTHER. ✓
S6. C_ALTS1 (N1, BLK=PL=4, RO_SUB): n1 from 32, dB 4, dA 0 → R_SBLOCK == need(RO_SUB) → cok. If the
    data came from 16 (dA 4, dB 0) → R_NBLOCK ≠ R_SBLOCK → RIG FAIL; SS cases' DEP1 = C_ALTS1 → all
    S-side cases NO READING (gated). ✓
S7. H_ALTGN (NWR1): S4 record → R_NE1, say() prints the reading, the "data came via the literal
    ptra++" line, then the N-field caveat line. ✓  S1 record → R_SE1, no caveat. ✓
S8. S check: if x_bpp1_t's S were not $1E1 → sok false → RIG FAIL; cok[C_ALTS1] false; every SS
    hazard gated. ✓
S9. Harness: PTRB before ≠ @hsrc+128 on an SS case → thb false → R_OTHER, harn false → RIG FAIL
    harness, and the case (if a hazard) gated by hok. ✓

N-field / NOT AS RDLONG (H_ALTSN: NWR1, REDIR1):
N1. A and B all SENT, hub W SENT, delta 0 → where NONE → step 2 → R_NOTRD (before the clean check,
    so spill/dmg/probe values print but do not change the reading). ✓
N2. H_ALTSN block at B, delta 4 → LIT, REDIR → R_LE1; say(): rname + N-field caveat line. ✓
N3. H_ALTB (NWR0) with all SENT → step 2 skipped → clean → INT? no, where NONE → step 6/7 skip →
    R_OTHER. ✓ (NOT AS RDLONG is only pre-registered for the six N-field ALTx.)
N4. Literal-D, n=1, plain step (H_ALTR: B[2]=$..10 only, delta 4): LIT, REDIR; BLK test needs n4 ✗,
    PL test needs n4 ✗ → R_OTHER, raw printed (review item 6). ✓

Stability / same():
T1. Three identical S1 records → cread: no field differs → R_SE1. ✓
T2. Repeat 2 differs only in ptrbDelta (4 vs 16) → trd differs too (R_SE1 vs R_SBLOCK) → R_UNST. ✓
    Repeat 2 identical reading but tdb differs is impossible without a reading change in SS; for non-
    SS cases tdb is 0 every run.
T3. gsum all-OTHER: two OTHER cases equal in delta/where/start/n/spill/dmg but probeD $0AA vs
    $1357_9AAA → same() false → sm FALSE → "OTHER … values differ". ✓ (revision 1 would have said
    "same values").
T4. ALTx single group: three R_SBLOCK → nKinds 1 → "S SUBSTITUTED, BLOCK STEP … in every case". ✓
    Two R_SBLOCK + one R_NBLOCK → nKinds 2 → MIXED. ✓ All three gated → NO READING. ✓

Revision-1 traces re-checked against the new code: BLOCK/E1/E1PA/SINGLE/LITBLOCK/LITE1 (1-6) now
pass through steps 1-4 first; for non-SS, NWR0 cases nothing changed in their path; probe controls
(8) unchanged; HA_AUGD (9), HA_ABS (10), HA_FILL (11), cread (12-13), gating (14) unchanged; gsum (15)
indices moved from fixed 0..7 to 0..NREC+1, rk = R_BLOCK + i still maps index→reading. ✓
tables(): an omitted core address makes lookupz return 0 at the tail → core(NC-1) ≠ @x_augd or
ascending check fails → RIG FAIL; a short table makes long[ctab][NC×13] ≠ CT_END. ✓

## 7. Reachability

E1 PLAIN ADDRESS: H_APP, H_AM, H_BP, H_BM only. LITERAL D: REDIR=1 only. S SUBSTITUTED / LITERAL S
KEPT: SS cases only. NOT AS RDLONG: the six N-field ALTx (block and single). E1/SETQ LOST unreachable
for N=1 cases and E1 for HA_ABS (BLK=PL) — by design.

## 8. Not measured

Non-ALTD ALTx × other pointer forms / kinds; immediate-#S ALTx under pending AUGS (EF-066) between
SETQ and the transfer; two intervening instructions; indexed forms other than [##24]; N ≠ 0 and what
the N field does to a RDLONG; D-side ALTx without SETQ other than ALTD; WMLONG byte masking; hub
execution; blocks other than 4; WC/WZ; LUT beyond 0..27 and cog registers outside the compared range
for damage. One part.

## Re-run amendments 2026-11-12

Why. In the first run HA_AUGD (`setq #3`, lone `augd`, `rdlong ptra++`) printed OTHER because `spill` was 3 in all three repeats, and the log did not say which slots were spilled: `run()` printed cog A and cog B for it but not the LUT regions, the probe record or the hub write area (`pb-analysis.md` §3; `pa-pb-second-read.md` §3, record F). The case's step, count and pending AUGD were read; the spill was not located.

What changed. Only printing, for HA_AUGD, after its cog A and cog B lines:
- the LUT A, LUT B and hub W regions (`parr`, 12 longs each);
- one `SPILL` group per run (`pspill`): the probe D long (rec 8) and the three guards after it (rec 9..11); the spill count (`tsp`), how many non-SENT slots lie outside the landed block in rec 9..59, how many of those are in rec 9..11, and how many in hub W; the rec index of each spilled slot (rec 9..11 the probe guards, 12..23 cog A, 24..35 cog B, 36..47 LUT A, 48..59 LUT B); and a label: NONE, PROBE GUARDS ONLY, NOT THE PROBE GUARDS, or PROBE GUARDS AND ELSEWHERE.

The spill counter (`nonsent() - n`) covers rec 9..59 and hub W (12 longs); the landed block is cog A slots 2..2+n-1 (rec 14..14+n-1). `pspill` counts the same slots with that block removed, so `n + nw` equals the case's `spill` when the block landed in order from cog A slot 2. The label is a print, not a reading: `classify`, `cread`, the gates and the group lines are unchanged, and no other case prints anything new. The method added shifts hub addresses (VAR, hsrc, the case table) by 4 bytes; every case runs from cog RAM and reads values, not timing, so no reading depends on it.

Build: `pnut-ts -d` exit 0; `.bin` 25,024 bytes, sha256 `785136429a71d526043837487fa31fff69e7d8bdce26786f2d3f76e8821d7aa3` (was 24,109 bytes); DEBUG data 1,026 of 15,872 bytes (was 383); DEBUG records 14. Header (HA_AUGD paragraph and HOW TO RUN output line) updated to match.

Hand-trace of the new print, on constructed records (`tn` = 4, block at rec 14..17):
- the first run's record read as the guards: rec 9..11 non-SENT, nothing else → `n = 3`, `ng = 3`, `nw = 0`, `tsp = 3` → indices `9 10 11`, label PROBE GUARDS ONLY. ✓
- rec 9, 10 non-SENT and LUT A slot 0 (rec 36) non-SENT → `n = 3`, `ng = 2` → PROBE GUARDS AND ELSEWHERE, indices `9 10 36`. ✓
- three LUT B slots (rec 48..50) → `ng = 0` → NOT THE PROBE GUARDS. ✓
- one hub W slot non-SENT and nothing in rec → `n = 0`, `nw = 1` → `ng == n` but `nw <> 0` → falls to `ng == 0` → NOT THE PROBE GUARDS. ✓
- nothing outside the block → `n + nw = 0` → NONE (no index line). ✓
- the probe D long (rec 8) is printed with the guards but is outside the counter's range, as before.

