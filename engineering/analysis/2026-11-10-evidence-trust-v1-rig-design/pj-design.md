# P-J design: SETQ spans (F02, VO-J-058) and SETQ block limits and timing (F14, VO-J-066)

Program: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pj-setq-spans.spin2`

Sources: CSV = `engineering/ingestion/sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`;
SD = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; PM = `engineering/ingestion/sources/pasm2-manual/pasm2-manual-text.txt`;
ledger EF-034, EF-035, EF-053, EF-064, EF-067, EF-108, EF-113.

## 0. Rig, common

- Bare board, 200 MHz, nothing attached. `DEBUG_COGS = %0000_0001`; every run is one fresh worker cog (COGINIT NEW) that
  writes its record and DONE last; cog 0 stops it after DONE or after STEP_MS (hung).
- **Pins.** CON names every pin: FREE_A_LO..HI = P0..P7, FREE_B_LO..HI = P32..P47; PA_BASE = P0 (span base, A port),
  PS_BASE = P32 (smart window P32..P39). `pins_ok()` at start-up checks every constant and every pin any case can touch
  (PA_BASE+3, the A window P0..P7, PS_BASE+7) is in the free set; else RIG FAIL and nothing runs.
- **Clean-up worker** at start and end: for every free pin, `SETQ #0` then `WRPIN #0,pin` (smart mode off); DIR/OUT 0.
  A stopped cog drives nothing (EF-105). Cog 0 never touches a pin.
- **Every span-capable instruction in rig code** (the set-up and restore `WRPIN`/`WXPIN`) is immediately preceded by
  `SETQ #0`, so it covers one pin under every reading (Q = 0, D/S[10:6] = 0). Rig code changes DIR/OUT only by MOV/OR on
  the registers, never by DIRx/DRVx.

## 1. F02: does a separated SETQ give the span instruction its Q?

### 1.1 Question and alternatives (the two source readings, pre-registered)

- CSV:373-404 (DIRx..DRVx), CSV:240-243 (AKPIN, WRPIN, WXPIN, WYPIN), CSV:66-73 (BITx): "Prior SETQ overrides D[10:6]"
  (S[10:6]; S[9:5] for BITx). "Prior" does not say how far.
- PM:2115 (and PM:2094-2535, 3197-3271, 951, 1503-1579 for every family): "unless a SETQ instruction **immediately
  precedes** ... substituting SETQ's Dest[4:0] in place of value bits[10:6]". Reading A: separations 1, 2, 4 and the
  cancelled forms read **NOT TAKEN**.
- SD:1181-1187: the value written by SETQ "will persist until" XORO32 / RDLUT / GETXACC / CRCNIB / COGINIT-QDIV-QFRAC-
  QROTATE without SETQ. None of the intervening instructions here is in that list. Reading B: if the span uses a
  persisting SETQ value, separations 1, 2, 4 read **TAKEN**.
- EF-108: for RDLONG, a cancelled instruction (false condition, SKIP) after SETQ consumes it (1 long). If the spans
  behave like RDLONG, CANC and SKIP read NOT TAKEN.
- These disagree in what they imply for S1..S4; the header names both; every layout reads TAKEN / NOT TAKEN / OTHER.

### 1.2 Instructions covered (45) and why

All 8 variants of all 5 bit/pin families (DIR, OUT, FLT, DRV, BIT: `L H C NC Z NZ RND NOT`) = 40, plus WRPIN, WXPIN,
WYPIN, AKPIN, plus RDLONG as the EF-108 reference row. Every variant is covered: each is one template word, the cost is
one more row. RND variants are read from the union of 32 trials (each extra pin is missed with probability 2^-32).

### 1.3 Layouts (each slot is composed in hub, loaded to cog, entered by `JMP #\f_slot`)

Every slot starts `RDLUT f_t,f_lq` (LUT long = 2, so Q = 2, SD:1184) then `MODCZ` (the case's C, Z):

| Layout | Words before the span | Q at the span | expected c_n |
|---|---|---|---|
| NOSQ (control) | none | 2 (RDLUT) | 0 |
| FIELD (control) | none; span word with D/S field count 3 | 2 | 0 |
| S0 (control) | `SETQ #3` | 3 | 0 |
| S1 / S2 / S4 | `SETQ #3`, 1/2/4 × `ADD f_n,#1` | 3 | 1/2/4 |
| CANC | `SETQ #3`, `IF_C_AND_Z ADD f_n,#1` (C∧Z never both 1 in any case) | 3 | 0 |
| SKIP | `SKIP #%10`, `SETQ #3`, `ADD f_n,#1` (skipped; EF-108's form) | 3 | 0 |

After the span: `MOV f_qv,#0`, `MUXQ f_qv,f_ff` (reads Q, SD:1191-1194; EF-111 shows MUXQ reading a Q set earlier),
`JMP #\f_back`. PM:3003 says MUXQ "must be preceded by SETQ"; EF-111 is the measured answer, so the readback stands.
Q after a span is **printed only** (a span that changes Q is seen, not failed).

**PROBE (premise, review item 2):** per instruction, before its layouts, the slot RDLUT, MODCZ, `MOV f_qv,#0`, MUXQ, JMP
— no span — run NREPS fresh-cog times with the instruction's set-up. Must read Q = 2 (union = intersection = 2 over
the 32 trials) and c_n = 0 in every repeat; else RIG FAIL for the instruction (the no-SETQ controls would test nothing).

**Source limit (review item 3):** PM:2115 / :951 / :1523 speak of a *register* Dest/Src ("When Dest is a register ...
unless a SETQ instruction immediately precedes"). Every case uses the immediate form, so reading A extends the PM text
to immediates; the header says so. The CSV rows cover both forms.

### 1.4 Readings per run (mask = which pins/bits/longs the span changed)

- Expected masks (bit k = base + k): TAKEN `%1111` (Q+1 = 4), NOT TAKEN `%0001`, STALE `%0111` (RDLUT's Q = 2 taken
  with no SETQ: only NOSQ/FIELD can show it), else OTHER with the mask.
- Per family the mask is read from: DIR DIRA; OUT OUTA; FLT/DRV DIRA (OUTA must agree); BIT the D register; WRPIN, WYPIN,
  AKPIN the IN bit of P32..P39; WXPIN the Z of P32..P39 (RQPIN, no acknowledge, SD:3721); RDLONG the registers
  f_r0..f_r7 changed from SENT (and equal to the hub pattern).
- Readable smart-pin state (SD:3710-3713): mode, X, Y write-only; Z read-only via RDPIN/RQPIN; IN via INB.
- Set-up so every variant changes the bit: L variants start all-ones, others all-zero; C = 1 for C, Z = 1 for Z, else
  C = Z = 0 (so NC, NZ write 1). FLT starts DIR = 1 on P0..P7 (FLT clears it); DRV starts DIR = 0 (DRV sets it).
- Smart set-ups (both drive nothing):
  - WRPIN: each window pin `WRPIN $C000_0000` (mode 0, A = inverted OUT bit, SD:3733-3743) with DIR low: IN = !OUT = 1
    (SD:3767). The span writes `%00001<<1` (long repository); in reset IN is low (SD:3918). Reached pin: IN 1 → 0.
  - WXPIN, WYPIN, AKPIN: each window pin repository mode (TT = 00: output disabled regardless of DIR, SD:3795-3796,
    :3858), DIRB high, `WXPIN $5A00_0000+k` (Z = it, IN raised, SD:3914-3916). WXPIN span writes `$C3C3_0000`: Z
    changes. WYPIN, AKPIN acknowledge (CSV:240,243; SD:3845): IN 1 → 0.
- A run's premises (else PREMISE, no reading): c_n = expected in every trial; smart: window IN before = all ones in every
  trial; WXPIN: Z before = $5A00_0000+k. Stray: any change in a register the family does not write → OTHER (stray).
  Non-RND: first = union = intersection over 32 trials, else UNSTABLE. Three fresh-cog repeats must agree in class and
  mask, else NO READING.

### 1.5 Controls, per instruction (all cited)

- **S0 must read TAKEN** (CSV "Prior SETQ overrides"; PM:2115 "immediately precedes ... Dest[4:0]") else RIG FAIL.
- **NOSQ must read NOT TAKEN and FIELD TAKEN** (CSV "D[10:6]+D[5:0]..D[5:0]"; EF-064 for the field form) — mode NORMAL.
  Or NOSQ = STALE and FIELD = STALE — mode Q-ALWAYS, a reading: the span uses Q with no SETQ. Anything else RIG FAIL.
  (A Q = 0 negative control would be true by construction; Q = 2 from RDLUT makes it able to fail.)
- **EF-108 gate**: RDLONG CANC and SKIP must read NOT TAKEN (1 long, EF-108); else every CANC/SKIP reading is NO READING.
  RDLONG runs first. RDLONG has no FIELD form; its NOSQ must read NOT TAKEN (one RDLONG reads one long).
- **Words checked** before any run (EF-065 lesson): each template's opcode bits against its CSV row, C=Z=0, the immediate
  bit, D/S = the base; `SETQ #3` = `$FD64_0628`, `SKIP #%10` = `$FD64_0431`; the FIELD word's field = count 3.
  **A failed check now skips the instruction entirely** (no probe, no layout run; review item 1): every layout is C_NA,
  the verdict is RIG FAIL "not run", every read layout V_RIG. For RDLONG this also leaves ef108 FALSE.
- Control order per instruction: words → PROBE → S0 → NOSQ/FIELD (mode NORMAL or Q-ALWAYS) → (RDLONG) EF-108 gate.

### 1.6 Reachability and pin set under every alternative

**Run-time guards (review item 1):** `pins_ok()` compares constants only and fails only if a constant is edited. At run
time: the F02 worker ANDs f_da0 and f_oa0 (read from hub) with PA_WIN before `MOV DIRA/OUTA`; every other pin number
(set-up/restore WRPIN/WXPIN, clean-up) and pin-config value (M0A, REPO, X0) is a constant in the cog image; the smart
set-up kind f_spk only chooses between two in-image configs; the K worker ANDs its op index with 3 before loading op
words. The slot's words are hub data but only words wcheck()/tables() verified are composed into it.

Q at any span is 2 or 3 (RDLUT, SETQ #3) or 0 (rig set-up); the FIELD count is 3. Whatever bits of Q or the field the
silicon uses, the span is at most 4 pins: P0..P3 (A, base 0, no wrap: 0+3 < 32) or P32..P35. Set-ups write DIRA/OUTA
bits 0..7 (P0..P7) and configure P32..P39 only. BITx and RDLONG touch no pin. **Pins touched: P0..P7, P32..P39; the
clean-up also writes mode 0 to P40..P47.** Every DIR is low and every mode 0 at the end.

### 1.7 Hand-trace of the verdict per reading (one instruction, say DIRH)

- Words fail → "RIG FAIL ... not run"; nothing runs for it. Words ok, PROBE Q = 0 (RDLUT left Q alone) → "RIG FAIL, the
  probe did not read Q = 2", layouts are still run and printed, none read. PROBE Q = 2, then:
- NOSQ `%0001` with Q-after 0 (a span that cleared Q), FIELD `%1111`, S0 `%1111`: NORMAL, Q-after printed in the CONTROLS
  line — no longer a PREMISE failure (previous version would have made it RIG FAIL).
- NOSQ `%0001`, FIELD `%1111`, S0 `%1111`: NORMAL. S1 `%0001` → "NOT TAKEN"; S1 `%1111` → "TAKEN"; S1 `%0011` → "OTHER mask 3".
- NOSQ `%0111`, FIELD `%0111`, S0 `%1111`: Q-ALWAYS; S1 `%1111` → "TAKEN (the span uses Q with no SETQ)".
- S0 `%0001` → "RIG FAIL, S0 control"; NOSQ `%0001` FIELD `%0001` → "RIG FAIL, FIELD control".
- RDLONG CANC 4 longs (`%1111`) → EF-108 not reproduced → every CANC/SKIP reads "NO READING, EF-108 gate".
- Summary per layout (S1, S2, S4, CANC, SKIP) over the 44 spans, and per family: one recognised reading in every case →
  names it; two recognised → MIXED; all OTHER with one mask → OTHER with it; OTHER with different masks → OTHER (see
  cases); all no reading → NO READING; recognised plus some no reading/OTHER → stated as such.

## 2. F14: block limits and timing (no pins)

### 2.1 Count limit (LUT read SETQ2+RDLONG; LUT write SETQ2+WRLONG; cog write SETQ+WRLONG)

- Served unknown: setq_block_ops.yaml:39,49,184,207; hub.yaml:131. Source: SD:3261-3281 "x = number of longs, minus 1";
  SD:153-154 512 longs each. Counts x = 511 (control, the whole RAM), 512, 600 (Q via a register).
- Alternatives: WRAP (LUT/cog address wraps at 512, count = x+1), STOP (512 longs), MASK9 (count = (x & $1FF)+1), OTHER.
  For x = 512: WRAP LUT[0] = p(512); STOP LUT[0..511] = p; MASK9 LUT[0] only. For 600: WRAP LUT[0..88] = p(512..600).
- Whole-LUT dump (scalar RDLUT/WRLONG, independent of the op) against each prediction; hub destination 1040 longs
  sentinel-filled: every alternative's writes (≤ 601 longs) stay inside it and the rest must be sentinel (stray guard).
- Cog write: spot checks hd[1] = image long 1, hd[512] = image long 0 (WRAP) or SENT (STOP); hd[(x&511)+1] = SENT
  (MASK9). The control (x = 511) also reports hd[$1F8..$1FF]: SD:3276 "cannot be transferred" — SENT kept / written.
- Cog **RDLONG** count limit NOT MEASURED: a count reaching $1F8 would write DIRA/DIRB/OUTA/OUTB (pin hazard).
- Control x = 511 must read FULL (SD:3266, :154) else RIG FAIL for that op.

### 2.2 First LUT address near and past $1FF

- SETQ2 #7 with first LUT $1FC (read and write): WRAP ($1FC..$1FF then $000..$003) / STOP / OTHER; control first $100.
- Past $1FF: the D field is 9 bits (encoding) and ALTD gives "D[8:0]" (CSV:141): `SETQ2 #3, ALTD k_ix ($204),
  RDLONG 0,PTRA` predicted TRUNC9 (LUT $004..$007) — gated on the **EF-067 control**: `SETQ2 #3, ALTD ($040), RDLONG
  0,PTRA++` moves the whole block to $040 with PTRA +4, and the plain form +16 (EF-067 rows).

### 2.3 FIFO-slice delay on a block write

- Served unknown: setq_block_ops.yaml:84,202; hub.yaml:129. SD:3257 states the FIFO priority for RDLONG only.
- Load: RDFAST #0 from hub + 4f (f = 0..7 FIFO slice phases), streamer RFLONG → 32 pins `$B001_FFFF` with e = 0 and dddd
  = 0 (no pins, no DACs: SD:1360, :1439, :1421), perpetual (SD:1403), SETXFRQ $4000_0000 (one long per 2 clocks,
  SD:1297); stopped by XINIT #0,#0 (SD:1405).
- 64-long block, CT-aligned trials (see 2.4): idle min/max vs loaded min/max per f, for SETQ RDLONG (control), SETQ
  WRLONG, SETQ2 WRLONG.
- Readings: DELAYED (some loaded > idle), NOT DELAYED (loaded = idle everywhere), OTHER. Self-calibration: idle min =
  max in every f, else NO READING. **Control: RDLONG must read DELAYED (SD:3257)** else the writes read NO READING.

### 2.4 Rates, 3–10-long timing, slice phase (one sweep)

- Ops: SETQ RDLONG (cog $100..), SETQ WRLONG (cog $100.. → hub), SETQ2 RDLONG (LUT), SETQ2 WRLONG (LUT → hub);
  N = 1, 3..10, 16, 64; address slice a = 0..7 (start = 32-byte-aligned base + 4a; slice = address bits [4:2], F-467);
  CT phase p = 0..7 (GETCT, `WAITX ((K - CT) & 7)`, GETCT: the op issues at a fixed CT mod 8). 4 trials min/max.
- t = GETCT-to-GETCT minus the in-run GETCT-pair overhead (includes the 2-clock SETQ).
- Readings: RATE r if t(64) - t(16) = 48 r in all 64 (a, p) — pre-registered **1** (SD:3257 "one long per clock") and
  **2** (EF-034's "setq8 = 2 clk/long" read as a rate; the two sources disagree, header says so); else OTHER.
  3–10: LINEAR if t(N) - t(3) = r'(N - 3) for every (a, p), with intercept range; else OTHER.
  Phase, per op and N: CONSTANT / depends only on (a − p) mod 8 / only on (a + p) mod 8 / only on a / only on p / OTHER.
- **Controls:** GETCT pair = 2 clocks (EF-035) and 8 NOPs = 16 (CSV:25) in every run, else the timing arms read NO
  READING. **EF-034 (non-gating, review item 4):** EF-034's "setq8 = 2 clk/long" is the integer `(t - base)/8` of one
  run at an unrecorded phase (`conflict-testH-eggbeater-timing.spin2:92`), so it pins t only to 16..23; an exact t = 16
  would claim more than EF-034 recorded. The rig prints the least t (min cells), the greatest t (max cells) and the
  count of cells whose min AND max are both 16..23; verdict EF-034 CONSISTENT (count > 0) or NOT REPRODUCED (count 0).
- **Cells are words (review item 5):** empty = $FFFF; the worker clamps by `FLE` to $FFFE, a clamp is counted and
  printed, and any clamped cell makes that op NO READING.
- Trace: op 0 N=8 cells all 18 → least 18, greatest 18, 64 → CONSISTENT 64. Cells 12..14 → count 0 → NOT REPRODUCED.
  A cell never written ($FFFF) → filled = 0 → NO READING for the op.
- Premises: every (a, p) cell filled (the K → p map is a bijection), two runs per op agree; else NO READING.
- EF-053 (hub access in CORDIC loops) has no arm here: no CORDIC is used; it is cited as related only.

### 2.5 Reachability

Cog destinations ≤ $147 (N ≤ 64 at $100, and $1FC/$100 in LUT only); LUT ops cannot reach cog registers (SD:3264-3267
name the lookup RAM). F14 touches **no pin**: the streamer has e = 0, dddd = 0.

## 3. Not measured

Wrap of a pin span past P31/P63 (needs non-free pins); ALTx/AUGS between SETQ and a span; SETQ2 before a span; register
D/S spans; hub execution; cog RDLONG counts reaching $1F8; FIFO load at other rates; WMLONG; more than one part.

## Re-run amendments 2026-11-12

Cause: in the 2026-11-12 run, `SETQ #511` + `WRLONG` from cog $000 wrote eight non-sentinel hub longs for cog $1F8..$1FF
(`$4CE7 $80000 0 0 0 0 $1F8 $40000200`, log line 1192, repeat 0 only), with no register readout beside them, so the values
were not identified. SD:3276 says these registers "cannot be transferred". Hypothesis to test, not assumed: the block carried
the live registers PTRA, PTRB, DIRA, DIRB, OUTA, OUTB, INA, INB.

Changes (cog-write worker `k_cwr` and its record; the program's other arms are unchanged):

- Before the transfer the worker sets PTRA = `$0001_2345`, PTRB = `$0006_789A`, OUTA = `$A5`, DIRA = `$FF` (P0..P7), OUTB =
  `$5A00`, DIRB = `$FF00` (P40..P47), waits 64 clocks, reads all eight registers (INA, INB last, just before the opening
  GETCT), does the timed `SETQ x` + `WRLONG`, reads all eight again (INA, INB first, just after the closing GETCT), then
  clears DIRA, DIRB, OUTA, OUTB. The captures sit outside the GETCT pair, so the printed clocks are as before. `pins_ok()`
  checks the new constants against the free set (P0..P7, P40..P47). PTRA/PTRB are not used by the worker after its
  parameter reads. The 16 record longs follow `k_kcid`; `tables()` checks their positions and that the image ends below $180.
- Every repeat of x = 511, 512 and 600 prints `REG x r [PTRA PTRB DIRA DIRB OUTA OUTB INA INB] before ... after ... hub[$1F8..$1FF]
  ...` with the match mask (bit j: hub long j equals register j; bits 6, 7 for INA, INB) and the SENT mask. Previously the hub
  longs printed for repeat 0 at x = 511 only.
- INA and INB can change between the reads (undriven pins; P62/P63, the serial lines). INA bits 7:0 and INB bits 15:8 are
  driven and must read their levels before and after (else RIG FAIL). The INA/INB match is bit by bit: each unmasked bit of
  the hub long must equal the same bit before or after the transfer. Mask: INA none, INB bits 31:30 (P63, P62) excluded.
  PTRA..OUTB must equal the value before (the set value) and be unchanged after.
- SETQ2 forms: no comparable case. LUT $1F8..$1FF are ordinary lookup RAM; the existing $1FC arm already covers them.

Pre-registered reading per repeat (all three repeats must agree, else NO READING):

| Reading | Condition |
|---|---|
| LIVE REGISTERS | all eight hub longs match: six exact, INA and INB per the masked bit-by-bit rule |
| SENTINEL KEPT | all eight hub longs still `$5E5E_5E5E` |
| OTHER | anything else; the match mask and SENT mask are printed |
| NO READING | hung; hub[0], hub[1] not the image; x = 511 count class not FULL; repeats disagree |
| RIG FAIL | a register read before is not the set value, one read after differs, or a driven pin does not read its level |

If the hub longs read `$0001_2345 $0006_789A $FF $FF00 $A5 $5A00` and INA, INB values within the rule, LIVE. If the earlier
values `$4CE7 $80000 0 0 0 0 $1F8 $40000200` come back unchanged, the block carries something other than the set registers
(OTHER, the match mask showing which longs differ).
