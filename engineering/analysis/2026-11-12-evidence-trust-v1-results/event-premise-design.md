# PAT and XMT event flags: why three rigs could not raise them, and how to discriminate

Date: 2026-11-12. Status: **design**. No source changed, nothing run. Everything below comes from
the committed rig sources, the git-ignored Visit-1 logs (read with `grep -a`), the first readers'
analyses, the Silicon Doc text and the served YAML.

Abbreviations: `SD:N` = `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt` line N.
`PI:N`, `PK:N`, `PO:N` = line N of the rig source in
`engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/`
(`test-evidence-trust-pi-sbranch-aug.spin2`, `-pk-cog-lifecycle.spin2`, `-po-bitexact-lut-cordic.spin2`).
`log-PI:N`, `log-PK:N` and `log-PO:N` = line N of `tests/logs/debug_261112-134407.log`,
`-134124.log` and `-134447.log`.
GETBRK D WC bit numbers follow SD:2557-2584: bit 8 = PAT, 10 = XMT, 11 = XFI, 12 = XRO, 4 = SE1.

## 0. Summary

| Flag | Most likely cause | Rig construction mistake? | Basis |
|---|---|---|---|
| PAT | **The rigs' premise, not their code.** Both rigs made the SETPAT condition true **at or before** the SETPAT and never made it **become** true afterwards. The raw data fit "the flag is raised when the selected condition becomes true after SETPAT". They do not fit the SD's level wording, "set whenever … holds". This is silicon behaviour against a reading of the document, pending the probe. | Ruled out (§1.1) | P-I: `(INA & 0) == 0` is constant-true from the SETPAT, flag never set (log-PI:314-316). P-K: P0 high at SETPAT (verified), `==` on P0, then P0 driven low, flag never set (log-PK:84, 86, 156, 158 `$0000_FAFF`, bit 8 = 0). |
| XMT | **The rigs' premise, not their code.** A lone completed `XINIT` never raises XMT. The raw data fit "XMT rises when a **queued** command (XCONT/XZERO) is taken into execution, or when it ends". They do not fit the doc wording, "set whenever the streamer is ready for a new command". | Ruled out (§1.2) | All three rigs: `XINIT $4000_0004` ran to completion (XFI and XRO set), XMT clear. P-O's own state-1 raw data: `XINIT` 256 + `XCONT` → `WAITXMT` (no SETQ) released after `$F0` = 240 clocks (log-PO:682-696). That is about when the queued command took over, which is 4 rollovers before it ended, so these data cannot separate the two candidates. |

Remaining hypotheses: PAT **H-P3** (a transition into the condition), **H-P7** (a change of a masked
input while the condition holds) and **H-P6** (never raised in these forms). XMT **H-X1** (taken
from the buffer) and **H-X2** (a taken command ends). The probe (§3) separates them. The recipes in §4
raise each flag under every remaining hypothesis except the null ones (H-P6). Each recipe carries a
GETBRK control that fails visibly when the flag is not raised.

---

## 1. What each rig did, and what the raw log shows

### 1.1 PAT

**P-I (S-branch, JPAT/JNPAT).** The setup is loaded to cog `SN_SLOT` = `$0A0` and called after a
`GETBRK c_snap0 WC` (PI:954-958):

```
s_pats  modcz   _clr, _set   wcz   ' PI:1102  C=0 (INA), Z=1 (==)
        setpat  #0, #0             ' PI:1103  mask 0, match 0
        waitx   #16                ' PI:1104
        ret                        ' PI:1105
s_patc  modcz   _clr, _clr   wcz   ' PI:1108  C=0, Z=0 (!=), the CLEAR setup
        setpat  #0, #0
```

After the setup: `GETBRK c_snap WC`, `TESTB c_cv,#0 WC`, `JMP c_ent` to the near or far form
(PI:958-960). Nothing between SETPAT and the branch touches PAT.

- Encoding checked by the first reader against the listing (pi-analysis §3): `FD7C1E6F` decodes to
  MODCZ with D = `$00F` (cccc `0000` = `_clr`, zzzz `1111` = `_set`) and WCZ, so C=0, Z=1. `FBFC0000`
  decodes to `EEEE 1011111 1LI` with L=I=1, D=S=0, which is `SETPAT #0,#0` (encoding as
  `language/pasm2/setpat.yaml:4`). I re-derived both from the bit fields: they agree.
- **Pins:** none. With mask 0, `(INA & 0)` is 0 whatever any pin does, so the board's undriven
  (floating) pins cannot matter. The SET condition `(INA & 0) == 0` is **true from the SETPAT on and
  never changes**. The CLEAR condition `(INA & 0) != 0` is **never true**.
- **Clears between setup and read:** none. Each case runs in a freshly started worker (COGINIT). The
  setup itself, which includes the SETPAT, is the last thing before the read.
- **Raw:** JPAT near under SET fell through (class 4) in both modes, all repeats. `snap0` and `snap`
  are both `$0000_0070`, bit 8 never set (log-PI:314-316, hub 774-776). JNPAT near under SET took
  the branch (class 1, ret `$C1`, log-PI:322-323, hub 782-783). The CLEAR setup also left the flag
  clear: JNPAT under CLEAR branched (log-PI:322), as the rig intended.

**P-K (cog lifecycle, F04 PAT).** In this variant cog 0 drives the pin and the event cog only reads.

```
' cog 0, before COGINIT of the event cog:  pinhigh(P_PAT)           PK:722-723, P_PAT = P0 (PK:266, 274)
l_base: modcz _clr,_set wcz ; setpat #0,#1 ; xinit #0,#0 ; ... ; mov dira,#0   PK:2391-2396 (park, own pins off)
l_evt:  ...
        testb   ina, #P_PAT  wc    ' PK:2488  pin read high (stored as I_PIN bit 0)
        wrc     i_ph
        mov     i_t, i_patm        ' 1 << 0
        and     i_t, #PA_MASK
        modcz   _clr, _set   wcz   ' PK:2492  C=0 (INA), Z=1 (==)
        setpat  i_t, i_t           ' PK:2493  mask = match = %1: (INA & 1) == 1, TRUE now
        waitx   #16
        wrlong  #1, ptra[I_PATQ]   ' PK:2495  cog 0 now drives P0 low (wait_svc, PK:573-575)
.pl     testb   ina, #P_PAT  wc    ' PK:2497-2504  wait until P0 reads low, store it
        ... COGATN, GETQX, TRGINT1 (ISR i_trap1 = ADD + RETI1, PK:2228-2229) ...
        getbrk  i_t          wc    ' PK:2518  printed only
        jmp     #\i_det            ' PK:2521 → SC_JMP: wait i_hold, JMP #\i_r00 (PK:2214-2217)
i_r00:  ... getbrk i_bkc wc ... getxacc ... call #i_polls  ' PK:1960-1981, POLLPAT among the 16 polls
```

- **Pin premise held:** T_PIN = 1, read high before and low after (pk-analysis §3.3). The pin is
  driven by cog 0 (DIR=1, OUT=1, then OUT=0), so IN is defined, not floating.
- **Condition:** true at the SETPAT and for at least 16 clocks after it, then false for good. Under
  the SD's level reading the flag is raised within a few clocks of the SETPAT and stays raised
  (sticky) until a POLL, WAIT or Jxx consumes it.
- **Clears between setup and read:** none. Between `l_evt` and the pass-1 POLLPAT the code runs no
  SETPAT, POLLPAT, WAITPAT, JPAT or JNPAT: `l_base` with its park SETPAT runs **before** `l_evt`, and
  `i_r00` reaches `i_polls` only through the instructions listed above.
- **Raw:** the pass-1 control word is `$0000_FAFF` (log-PK:84, 86, 156, 158), so bit 8 = 0 and the
  four documented flags and SE/FBW/XFI/XRO are set. The restart rows read `$0000_1AFE`
  (log-PK:88-93, 160-165).

**Verdict on PAT rig mistakes: none found.** Neither rig's SETPAT condition was ever *false then true*
after the SETPAT. P-I's was constant-true, and P-K's was true at the SETPAT and then went false.

### 1.2 XMT

**Decode of `$4000_0004`** (SD:1313-1327, 1401, 1439, 1443-1454). D[31:16] = `$4000` =
`0100 0000 0000 0000`:
- mode `0100` = "imm 32 x 1 → 1-pin + 1-DAC1" (SD:1327), a valid mode
- dddd `0000` = no streamer DAC output (SD:1421)
- e = 0 = no pin output (SD:1439)
- ppp `000` with D[19:17] `000` = pin 0, which is not driven because e = 0
- a = 0

D[15:0] = 4 rollovers, so the command is valid and terminating. At NCO `$8000_0000`, which is one
rollover per clock (SD:1296), it runs for about 4-6 clocks. `XINIT` starts it immediately
(SD:1282, 1405).

**P-I (JXMT/JNXMT).** The SET setup `s_xs` is shared with XFI and XRO (PI:490-491, `ST_XS` three
times):

```
s_xs    xinit   c_xs, #0      ' PI:1126  c_xs = XS_D = $4000_0004 (PI:235, 989)
        waitx   #64           ' PI:1127
        ret
s_xmc   setxfrq #0            ' PI:1137  CLEAR setup: NCO stopped
        xinit   c_xp, #0      ' $4000_FFFF perpetual (PI:236)
        xcont   c_xp, #0      ' PI:1139  queued
        waitx   #64
```

- **NCO:** no SETXFRQ in `s_xs`. The cog-start default is `$8000_0000` (SD:1296). The command ran:
  `snap` = `$0000_1870`, bits 11 (XFI) and 12 (XRO) set (log-PI:346-348). So the NCO was not left at
  0 by an earlier `s_xmc` in the same cog.
- **Read timing:** at least 64 clocks after the XINIT, by which point the command had finished
  (XFI set). The read came after the command was active, never before.
- **Clears between setup and read:** none. Only GETBRK, TESTB and JMP run between them (PI:958-960).
- **Raw:** JXMT near under SET fell through in 3 of 3 repeats in both modes, and JNXMT near under SET
  branched (log-PI:346-348, 363-365, hub 806-823). Bit 10 appears in no snapshot of the log. The
  CLEAR setup `s_xmc` cleared XFI/XRO (`$1870` → `$0070`, log-PI:349, 360), so its XINIT executed.
  **By-product:** the `XCONT` behind a perpetual XINIT at NCO 0 did not stall the cog: every
  XMT-clear run reported, none HUNG.

**P-K (F04 XMT).** `l_evt`: `xinit i_xl, i_xld` (XRL), `waitx #64`, `xinit i_xs, #0` with
`i_xs = $4000_0004` (PK:2460, 404), `waitx #64`, then FBW/SE/CT/PAT/ATN/QMT/INT set-ups, none of which
is a streamer instruction (PK:2458-2512). The read is the pass-1 POLLXMT (PK:2036). There is no
SETXFRQ in this path, and XFI/XRO = 1 in `$FAFF` shows the command ran. **Raw:** bit 10 = 0 in
`$0000_FAFF` (log-PK:84, 86, 156, 158).

**P-O (arm W, WAITXMT).** Worker entry: `xinit #0,#0`, `pollxmt wc` (PO:3355-3356). The states:

```
w_s0  setq  w_fq          ' PO:3377  $8000_0000 (PO:3459), via SETQ (SD:1307)
      xinit w_cs, #0      ' PO:3378  $4000_0004 (PO:3460)
      waitx #200          ' PO:3379
      → poll (premise P0): pollxmt wc, C required = 1     PO:3397, 1802
w_s1  setq w_fq ; xinit w_cl,#0 ($4000_0100, 256 rollovers) ; xcont w_cs,#0   PO:3381-3383
w_s2  = w_s0 + getct/add w_far (SETQ timeout 100_000)                          PO:3385-3389
w_s3  setxfrq #0 ; xinit w_cx,#0 ($4000_FFFF) ; xcont w_cx,#0 ; timeout 400   PO:3391-3395
```

- **Raw:** P0 premise: POLLXMT 200 clocks after the lone XINIT read C = 0 (log-PO:637-638). The
  state-2 event-first control ran to its 100 000-clock timeout (`$1_868D` = 99 981 clocks,
  log-PO:644, 648, 652), so no XMT event arrived in 100k clocks after a lone XINIT. Without a SETQ,
  WAITXMT in state 0 hung at the 50 ms step limit (log-PO:657-676). State 3: XCONT behind a perpetual
  XINIT at NCO 0 did not stall the cog, and WAITXMT timed out at `$181` = 385 clocks (log-PO:646,
  650, 654). This agrees with P-I's by-product.
- **State 1 is the one positive datum.** POLLXMT immediately after the XCONT read C = 0 (premise P1
  held, log-PO:640). WAITXMT with no SETQ was released after `$0000_00F0` = 240 clocks, identical in
  all six runs (log-PO:682, 684, 688, 690, 694, 696). From the XINIT to `getct w_t0` the code runs
  XINIT, XCONT, JMP, TJZ (taken), TESTB, TESTB, JMP and GETCT, about 20 clocks (my estimate from the
  instruction list, not measured). The event therefore lands about 258-262 clocks after the XINIT.
  The handover from the 256-rollover XINIT to the queued XCONT is at about 256-258. The end of the
  4-rollover XCONT is at about 260-262. **The two are 4 rollovers apart, so this datum supports
  "set by the queued command" but cannot tell handover from end.** It is raw, not accepted: arm W
  is RIG FAIL as a whole.

**Verdict on XMT rig mistakes: none found.** In every rig the command was valid, ran at full rate,
finished (XFI/XRO set), and was read well after it finished with no XMT-clearing instruction in
between. The common element is the premise that a lone completed command leaves XMT set. Three rigs
measured that premise false.

---

## 2. Hypotheses

### 2.1 PAT

The "doc condition" is the comparison SD:2158-2161 selects with the C and Z values at SETPAT.

| Id | Hypothesis | State after the run |
|---|---|---|
| H-P1 | Level, as documented: the flag is set on every clock the condition holds after SETPAT | **Refuted by the raw run** (P-I SET, P-K). The probe re-tests it in case the rigs erred (arms PA1, PA3, PG). |
| H-P2 | Level with the Z sense reversed (Z=1 → `!=`) | Refuted: P-I CLEAR (Z=0, then `==` with mask 0, always true) left the flag clear, and P-K's fall makes `!=` true |
| H-P3 | **A transition into the condition:** set when the doc condition goes false→true after SETPAT | **Remains.** It fits P-I (constant true or false) and P-K (true→false). |
| H-P3r | H-P3 with Z reversed | Refuted by P-K: P0 falling makes `(INA&1) != 1` become true, and the flag stayed clear. Re-tested by PA3-PA6. |
| H-P5 | Any change of the condition, either direction | Refuted by P-K |
| H-P6 | Not raised by SETPAT in any of these forms | **Remains** (the null hypothesis) |
| H-P7 | **Change-qualified level:** the comparison is made only when a masked input changes, and sets the flag if the doc condition then holds | **Remains.** It fits P-I (mask 0, so no masked change) and P-K (the change made the condition false). It differs from H-P3 only when a masked input changes while the condition stays true. |

A lead from internal study notes, not evidence and never cited, leans toward H-P3 or H-P7.

### 2.2 XMT

| Id | Hypothesis | State after the run |
|---|---|---|
| H-X0 | As documented, read plainly: set whenever the streamer can take a command, which includes when idle or when the buffer is empty | **Refuted by the raw run** (three rigs: an idle streamer after a lone command, flag clear; P-O waited 100k clocks). Re-tested by X-N and X-A. |
| H-X1 | **Set when a queued command is taken from the buffer into execution** (the buffer goes empty while the streamer continues). A command issued to an empty, idle streamer (XINIT) raises nothing visible, because its own clear coincides. | **Remains.** It fits all three lone-XINIT readings and the P-O state-1 timing. |
| H-X2 | **Set when a command that was taken from the buffer ends** | **Remains.** It also fits P-O state 1, where handover and end are only 4 rollovers apart. |
| H-X4 | Level "active and buffer empty" | Refuted by the run: a 4-rollover command ran with an empty buffer and the flag stayed clear. X-B re-tests it with a 1 024-rollover command. |
| H-X5 | The acceptance pulse masked by the issuing instruction's own clear, so XMT is never visible | Contradicted by P-O state 1's raw release at 240 clocks (unaccepted). The probe's X-C would refute it outright (the flag would never rise). |

---

## 3. The discriminating probe

**One program, bare board, two families (PAT, XMT), each with its own gate.** Suggested name:
`tests/test-evidence-trust-event-premise-probe.spin2` (the builder decides). The builder writes the
`.spin2`. This section is its specification.

### 3.1 Frame

- `_clkfreq = 200_000_000`. Build with `pnut-ts -d`.
- **Pins:** P0, P1 (INA bits 0, 1) and P32 (INB bit 0) only, all on the bench free list. The worker
  drives them as outputs (DIR=1), so IN is never read from a floating pin. Exception: in arm PA11
  cog 0 drives P0. No other pin is touched. A stopped worker releases its pins, and the supervisor
  `pinfloat`s P0 after PA11.
- **Supervisor** = cog 0 (Spin2, DEBUG). For every arm × repeat (`NREP = 3`) it:
  1. fills a 24-long hub record with `$5E5E_5E5E` and clears `done`
  2. starts a **fresh** worker with `coginit(COGEXEC_NEW, @w_ent, @rec)` and stores the cog id
  3. waits for `done` with a **step limit of 20 ms**, measured by `getct()`; on timeout it prints
     `HUNG <arm> <rep>` and the arm is NO READING
  4. `cogstop`s the worker
- **Worker** = one PASM image that dispatches on `rec[ARM]`. Every arm begins with the same
  **preamble**, because event flags other than INT, XRL, ATN and QMT survive a COGINIT
  (pi-analysis §5(b)4, log-PI:347) and streamer state may too:
  ```
  xinit   #0, #0              ' XSTOP: clears XMT XFI XRO (SD:2174, 2181, 2188)
  setxfrq ##$8000_0000        ' explicit full rate; do not rely on the cog-start default
  modcz   _clr, _clr  wcz
  setpat  #0, #0              ' park: (INA & 0) != 0, never true (seen clear in P-I's CLEAR setup)
  pollpat
  pollse1
  drvl #0 ; drvl #1 ; drvl #32   ' PAT arms only: all three pins driven low
  waitx   #32
  getbrk  g0  wc              ' CLEAN reading
  ```
- Each **GETBRK loop sample** is: GETBRK WC, GETCT, then "if bit k is set and `f_k` = NONE, store
  elapsed in `f_k`", for k = 10, 11 and 12, plus an iteration count. The worker reports the
  iteration count and the elapsed window, and the supervisor prints the **loop period `p`**, which
  is the time resolution (expected 20-30 clocks).
- The supervisor computes **every verdict**. The worker only records raw values.

### 3.2 Controls (each can fail)

| Id | What | Pass | On fail |
|---|---|---|---|
| CTL-PIN | For P0, P1 and P32: `drvl`, `waitx #32`, `testp` → 0; `drvh`, `waitx #32`, `testp` → 1 | all six reads as expected | PAT family **RIG FAIL** (pin not free or not driven) |
| CTL-SE | P0 low, `setse1 #%001_000000` (P0 rises, SD:2255), `waitx #16`, `pollse1`, `getbrk gA wc`; `drvh #0`, `waitx #32`, `getbrk gB wc`, `pollse1 wc` → cS | gA bit 4 = 0, gB bit 4 = 1, cS = 1 | PAT family **RIG FAIL**: the pin transition does not reach the cog's event logic, or GETBRK's view is not as assumed |
| CLEAN | `g0` from the preamble | PAT arms: bit 8 = 0. XMT arms: none gated (bit 10 at idle is X-N's reading). | that arm **RIG FAIL** |
| PIN-PREMISE | each PAT arm records the IN bits of its masked pins at start, after toggle 1 and after toggle 2 | equal to the intended levels | that arm **RIG FAIL** |
| CTL-XFI | X-A: `f11` ∈ [0, 40+2p] and `f12` ∈ [0, 40+2p]. X-B: `f11` ∈ [1004, 1064+2p]. | both | XMT family **RIG FAIL** (the streamer did not run as commanded) |
| CTL-NCO0 | X-E before the SETXFRQ: `gE1` bits 11 and 12 = 0. After it: `f11` ∈ ≈1024. | both | arm X-E NO READING |
| REP | 3 repeats: PAT signatures identical; XMT times within ±2p of repeat 1 | agree | that arm NO READING |

### 3.3 PAT arms

**Common sequence** for PA1-PA10. Parameters: port (A/B), C, Z, mask, match, start levels and
toggle mask.

```
0  preamble; set the masked pins to their start levels (OUTA/OUTB write); waitx #32; record pins0
1  testb sel,#0 wc ; testb zsel,#0 wz     ' C := port select, Z := ==/!=
   setpat mask, match
   waitx #32 ; getbrk r1 wc
2  pollpat wc → c1 ; waitx #32 ; getbrk r2 wc
3  xor out[ab], tmask ; waitx #32 ; getbrk r3 wc ; record pins1
4  pollpat wc → c2 ; waitx #32 ; getbrk r4 wc
5  xor out[ab], tmask ; waitx #32 ; getbrk r5 wc ; record pins2
6  pollpat wc → c3
```

**Signature** = 8 bits, MSB first: `r1.8 c1 r2.8 r3.8 c2 r4.8 r5.8 c3`. The worker also stores the raw
r1 and r3 words.

For a doc-condition sequence (start, after toggle 1, after toggle 2) = (a, b, c), the predictions are:
- **H-P1 level:** `a a a (a|b) (a|b) b (b|c) (b|c)`
- **H-P3:** sets only at a false→true transition
- **H-P7:** sets at any masked-input change after which the condition holds
- **H-P6:** all 0

| Arm | Port, C/Z, mask/match | Pins start → t1 → t2 | Doc cond | H-P1 | H-P3 | H-P3r | H-P7 | H-P6 |
|---|---|---|---|---|---|---|---|---|
| PA1 | INA, C0 Z1, 0/0 | none (P-I's SET) | T T T | `$FF` | `$00` | `$00` | `$00` | `$00` |
| PA2 | INA, C0 Z0, 0/0 | none (P-I's CLEAR) | F F F | `$00` | `$00` | `$00` | `$00` | `$00` |
| PA3 | INA, C0 Z1, %1/%1 | P0 L → H → L | F T F | `$1F` | `$18` | `$03` | `$18` | `$00` |
| PA4 | INA, C0 Z1, %1/%1 | P0 H → L → H (P-K's shape) | T F T | `$FB` | `$03` | `$18` | `$03` | `$00` |
| PA5 | INA, C0 Z0, %1/%1 | P0 H → L → H | F T F | `$1F` | `$18` | `$03` | `$18` | `$00` |
| PA6 | INA, C0 Z0, %1/%1 | P0 L → H → L | T F T | `$FB` | `$03` | `$18` | `$03` | `$00` |
| PA7 | INB, C1 Z1, %1/%1 | P32 L → H → L (P0 held L) | F T F | `$1F` | `$18` | `$03` | `$18` | `$00` |
| PA8 | INB, C1 Z1, %1/%1 | P32 H → L → H (P0 held L) | T F T | `$FB` | `$03` | `$18` | `$03` | `$00` |
| PA9 | INA, C0 Z0, %11/%00 | P1:P0 = %01 → %11 → %01 (toggle P1 only) | T T T | `$FF` | `$00` | `$00` | **`$1B`** | `$00` |
| PA10 | INB, C1 Z0, %1/%1 | P32 H → L → H (P0 held L) | F T F | `$1F` | `$18` | `$03` | `$18` | `$00` |
| PA11 | as PA3, but **cog 0** drives P0. The worker does not drive P0. It writes `req=1` after step 1; the supervisor `pinhigh(0)` and acks; then `req=2` → `pinlow(0)`. The worker's own ack wait has a 1 000 000-clock timeout. | P0 L → H → L | F T F | `$1F` | `$18` | `$03` | `$18` | `$00` |

Why the arms are there:
- PA1 and PA4 reproduce P-I and P-K exactly.
- PA3 separates H-P1 from H-P3/H-P7 from H-P6.
- PA9 separates H-P3 from H-P7.
- PA3-PA8 with PA10 cover both Z senses on both ports. In INB arms P0 is held low, so a silicon that
  ignored C and read INA would give `$00`, which no hypothesis column predicts for the F-T-F arms.
- PA11 checks the cross-cog drive that the P-K recipe (§4.2) depends on.

**PG (PAT view):**
1. Build PA3's set state (P0 L, `==` %1, drive H, `waitx #32`). Then `getbrk g1 wc` → `pollpat wc`
   c1 → `waitx #32` → `getbrk g2 wc` → `pollpat wc` c2.
2. Rebuild. `jpat #.t`: record taken/not taken in jp, then `getbrk g3 wc`.
3. Rebuild. `getct`/`add` 200, `setq`, `waitpat wc`: record cw and the elapsed time dt.
4. Rebuild with P0 kept **low** (no drive H). `jnpat #.t`: record jn (expect taken).

| Hypothesis | g1.8 | c1 | g2.8 | c2 | jp | g3.8 | cw, dt | jn |
|---|---|---|---|---|---|---|---|---|
| H-P1 | 1 | 1 | 1 (re-set) | 1 | taken | 1 | 0, ≤10 | taken |
| H-P3 / H-P7 | 1 | 1 | 0 | 0 | taken | 0 | 0, ≤10 | taken |
| H-P6 | NO READING (premise: g1.8 = 0) | | | | | | | |

This arm also confirms that bit 8 of GETBRK WC is the flag POLLPAT, JPAT and WAITPAT consume. That
check is needed because pi-analysis §5(b)3 found the CT bits of GETBRK in a different order from
SD:2581-2583.

**PAT verdict line.** A hypothesis is consistent if every non-gated arm's signature equals its
column. Print the consistent set:
- exactly one → `PAT READING H-Px`
- none → `PAT OTHER, see raw`
- several → `PAT UNRESOLVED <set>`

The family is gated on CTL-PIN, CTL-SE and the per-arm CLEAN, PIN-PREMISE and REP checks.

### 3.4 XMT arms

**Common sequence:**
1. Preamble; SETXFRQ f0.
2. `getct t0`.
3. Issue the arm's commands. Around each XCONT/XZERO: `getct s0` / instruction / `getct s1` →
   `stall_k = s1 − s0 − pair`.
4. `getbrk gX wc` right after the last issue.
5. (X-E only) `waitx #200`, `getbrk gE1 wc`, `getct t0`, `setxfrq ##$8000_0000`.
6. Run the GETBRK loop for `window` clocks, recording `f10`, `f11` and `f12` relative to t0
   (NONE = `$FFFF_FFFF`).
7. Then `getbrk gF wc`, `pollxmt wc` → cP1, `getbrk gP wc`, `pollxmt wc` → cP2.
8. `xinit #0,#0`.

| Arm | Commands (all mode `$4000`, no DAC, no pin) | Window |
|---|---|---|
| X-N | none (idle after the preamble's XSTOP) | 2 000 |
| X-A | `XINIT $4000_0004` (4) — the rigs' setup | 2 000 |
| X-B | `XINIT $4000_0400` (1 024) | 3 000 |
| X-C | `XINIT $4000_0100` (256), then at once `XCONT $4000_0400` (1 024) | 3 000 |
| X-D | X-C plus a third `XCONT $4000_0004`, which must wait for a buffer slot | 3 000 |
| X-E | `SETXFRQ #0`, `XINIT $4000_FFFF` (perpetual), `XCONT $4000_0400`; then the step-5 sequence | 2 000 from the SETXFRQ |
| X-F | lone `XCONT $4000_0400` on the idle streamer | 2 000 |
| X-F2 | lone `XZERO $4000_0400` on the idle streamer | 2 000 |

Windows for the predictions: "≤40" = [0, 40+2p]; "≈N" = [N−20, N+40+2p].

| Arm, quantity | H-X0 | H-X1 | H-X2 | H-X4 |
|---|---|---|---|---|
| X-N `f10`, g0.10 | ≤40 / 1 | NONE / 0 | NONE / 0 | NONE / 0 |
| X-A `f10` | ≤40 | NONE | NONE | ≤40 |
| X-B `f10` | ≤40 or ≈1024 | NONE | NONE | ≤40 |
| X-C `f10` | ≈256 | **≈256** | **≈1280** (with `f11`) | ≈256 |
| X-C `gX.10` (just after the XCONT) | 0 | 0 | 0 | 0 |
| X-E `gE1.10` (NCO 0, XCONT queued) | 0 | 0 | 0 | 0 |
| X-E `f10` (from the SETXFRQ) | ≤40 | **≤40** | **≈1024** | ≤40 |
| X-A/X-B `f11` (controls) | ≤40 / ≈1024 under all | | | |
| X-C `f11` | ≈1280 under all | | | |

These arms are characterization only and do not take part in the verdict:
- X-C `stall2` and X-E `stall`: expected ≤4 clocks. The XCONT goes into the empty buffer (SD:1311),
  as the P-I/P-O by-products showed.
- X-D `stall3`: expected ≈ 250. The third command waits for the first to finish (SD:1311).
- X-D `f10`: either ≈ the end of `stall3`, if the handover pulse survives the stalled XCONT's own
  clear, or ≈1280, the next handover.
- X-F and X-F2: whether a command taken from idle raises XMT.

**XG (XMT view):**
1. Build X-C's state and `waitx ##1500` (past both commands). Then `getbrk g1 wc`, `pollxmt wc` c1,
   `getbrk g2 wc`, `pollxmt wc` c2.
2. Rebuild. `jxmt #.t` → jx, then `getbrk g3 wc`.
3. Rebuild. SETQ CT+200 / `waitxmt wc` → cw, dt.
4. Rebuild without the XCONT (lone XINIT 256, `waitx ##1500`). `jnxmt #.t` → jn.

Predicted under any hypothesis in which X-C raises XMT:
- g1.10 = 1, c1 = 1, g2.10 = 0, c2 = 0
- jx taken, g3.10 = 0
- cw = 0 with dt ≤ 10
- jn taken (lone XINIT: flag clear)

If g1.10 = 0, the arm is NO READING.

**XMT verdict line**, as for PAT, over X-N, X-A, X-B, X-C and X-E: `XMT READING H-Xn`, `XMT OTHER` or
`XMT UNRESOLVED <set>`. Gated on CTL-XFI, CTL-NCO0 (X-E only) and REP.

### 3.5 Output and budget

One line per arm (repeat 1's raw values plus an agree count), short tags, and `uhex_word_` /
`ubin_byte_` where 16 or 8 bits suffice.

| Lines | Example | Bytes (est.) |
|---|---|---|
| 1 header | `EVTP PAT/XMT premise probe; P0 P1 P32; 200 MHz; NREP 3` | 60 |
| 2 controls | `CTL PIN %111111 1` / `CTL SE gA $xxxx gB $xxxx cS 1 pass 1` | 110 |
| 12 PAT (PA1-PA11, PG) | `PA3 g0 $0070 sig %00011000 pins %010 r1 $xxxx r3 $xxxx ag 3 hyp %xxxxx` | 12 × 95 = 1 140 |
| 1 PAT verdict | `PAT READING H-P3 (consistent %00100 of P1 P3 P3r P7 P6)` | 70 |
| 9 XMT (X-N..X-F2, XG) | `XC gX $xxxx st $xx f10 $xxxx f11 $xxxx f12 $xxxx p $xx gF $xxxx cP %10 ag 3` | 9 × 110 = 990 |
| 1 XMT verdict | `XMT READING H-X1 (consistent %0100 of X0 X1 X2 X4)` | 60 |
| HUNG lines, at most a few | `HUNG XD 2` | ≤ 60 |
| **Total** | | **≈ 2.5 KB**, well under 5 KB |

---

## 4. Recipes the three rigs can use now, without waiting for the probe

### 4.1 PAT: a pulse into and out of the match, after SETPAT

This raises the flag under H-P1, H-P2, H-P3, H-P3r and H-P7. Under H-P6 no recipe can raise it, and
the control fails visibly. The condition becomes true after SETPAT (H-P3, H-P7, H-P1) and its
reverse also becomes true (H-P3r, H-P2). It then ends with the condition false, so a level sensor
cannot keep re-setting the flag after a consume.

```
' P = a free pin the cog may drive (P0..P7 → INA, C=0; P32..P47 → INB, C=1, bit P−32)
        drvl    #P                  ' away from the match; IN is defined (driven), not floating
        waitx   #32                 ' pin input lag + margin
        modcz   _clr, _set   wcz    ' C = 0 (INA), Z = 1 (==)
        setpat  #1<<P, #1<<P        ' mask = match = the pin's bit: condition FALSE now
        waitx   #16                 ' > the arming latency
        drvh    #P                  ' condition becomes TRUE
        waitx   #32
        drvl    #P                  ' and FALSE again (the match is gone before the read)
        waitx   #32
        getbrk  t            wc     ' CONTROL: bit 8 must be 1, else RIG FAIL "setup did not raise PAT"
```

**CLEAR setup:** keep P-I's `s_patc` (C=0, Z=0, `setpat #0,#0`), which was seen to leave the flag
clear (log-PI:322). The control is GETBRK bit 8 = 0.

**P-I.** Replace `s_pats` (PI:1101-1105) with the recipe on P0, without the GETBRK, because P-I's
own `c_snap` takes it after the call. That is 10 longs with the RET, which fits `SN_N = 12` (PI:179). Change its `sname` (PI:444). The rig then uses P0, so its *Applicability*
changes from "no pins used". **Control:** make the existing post-setup `c_snap` (PI:958) a gate.
Under the SET setup bit 8 must be 1, and under the CLEAR setup it must be 0. Otherwise print
`RIG FAIL, the setup did not raise/clear the flag`. This is a separate reason from the near-form
control, so a failed flag and a failed branch read differently.

**P-K.**
- Cog 0 holds P0 **low** before the COGINIT (PK:723: `pinlow`, not `pinhigh`).
- In `l_evt` (PK:2488-2504): `testb ina` must read 0 (premise), then `modcz _clr,_set wcz` and
  `setpat i_t,i_t` (mask = match = P0), then `waitx #16`.
- Request 1 (`I_PATQ = 1`): cog 0 drives P0 **high**. Wait until P0 reads 1, then `waitx #32`.
- Request 2 (a third `I_PATQ` state): cog 0 drives P0 **low** and holds it low through the restart.
  Wait until P0 reads 0.
- **Control:** `getbrk i_bkp wc`, store it, gate on bit 8 = 1. The pass-1 plain-jump control stays.
  With the match gone at the restart, a level flag cannot be re-set there, so KEPT and CLEARED stay
  distinguishable, as P-K intended.
- `wait_svc` (PK:562-578) needs the high and low requests.

### 4.2 XMT: a queued command behind a running one, waited past both

This raises the flag under H-X0, H-X1, H-X2 and H-X4. Under H-X5 it does not, and the control
catches that.

```
        setxfrq ##$8000_0000         ' explicit: one rollover per clock (SD:1296); or SETQ before XINIT
        xinit   x256, #0             ' x256 = $4000_0100: 256 rollovers, no DAC, no pin output
        xcont   x4, #0               ' x4   = $4000_0004: queued while the first runs (no stall)
        waitx   ##400                ' past the handover (~256) and the end (~260) with margin
        getbrk  t            wc      ' CONTROL: bit 10 (XMT) = 1 AND bit 11 (XFI) = 1, else RIG FAIL
```

The first command must be long. With `XINIT $4000_0004` the first command may already have finished
when the XCONT issues, and the XCONT then starts from an idle streamer, the case X-F probes. Do not
use the 4-rollover form as the first command.

**CLEAR setup:** a lone XINIT (seen clear in all three rigs) or P-I's `s_xmc` (perpetual XINIT at
NCO 0 + XCONT, seen clear, log-PI:349-351). The control is GETBRK bit 10 = 0.

**P-I.**
- Add `s_xms` with the recipe: 6-7 longs, fits `SN_N`. Add registers `c_x256` = `$4000_0100` and
  `c_f80` = `$8000_0000` to the worker image.
- Add one `ST_` constant (PI:232) and entries in `snp` (PI:456-458) and `sname` (PI:446-448).
- Put `ST_XMS` in the **e = 10** position of the SET list (PI:490-491). XFI and XRO keep `s_xs`.
- **Control:** gate on `c_snap` as in 4.1, bit 10.

**P-K.** Replace `xinit i_xs,#0 / waitx #64` (PK:2460-2461) with the recipe, using a new register
`i_x256`. **Control:** `getbrk i_bkx wc`, stored and gated on bits 10 and 11. Pass-1 control
unchanged. XFI and XRO are still set by the recipe (XRO by the XCONT's rollovers, XFI at its end),
so their F04 cells are unaffected.

**P-O.**
- In `w_s0` and `w_s2` (PO:3377-3379, 3385-3387) use `xinit w_cl,#0` (the existing 256-rollover
  `$4000_0100`, PO:3461), then `xcont w_cs,#0` and `waitx ##400`. This is the state-1 pair that
  already released WAITXMT, now waited past.
- **Control:** keep premise P0, which must now read C = 1 (PO:1802). Add a non-destructive
  `getbrk ... wc` immediately before the WAITXMT in every state-0 and state-2 run, store bit 10, and
  gate each run on it. The P0 premise run is a different run from the one read. POLLXMT consumes the
  flag, so it cannot be the in-run control.

### 4.3 Rules for the control in every rig

- Prove the flag with **GETBRK D WC**, which clears nothing (SD:2557-2584). Never use POLL, WAIT or
  Jxx as the proof, because they consume the flag.
- Read the proof **after** the setup and **before** the branch or wait under test, in the same run,
  and gate that cell on it.
- Use bits 8 and 10 as SD:2574, 2576 give them, and let the probe's PG/XG arms confirm the bit
  mapping. P-I found CT1/CT3 in GETBRK in the opposite order from the SD (pi-analysis §5(b)3). Bits
  11 and 12 matched the SD in the same run.

---

## 5. Served YAML statements the run contradicts, or a remaining hypothesis would

All of the following are **unaccepted**: the PAT/XMT cells are RIG FAIL. They are for planning and
the corrections register. Do not edit them from this design.

**PAT**: the level wording. The raw P-I and P-K data contradict it for a condition that holds from
the SETPAT on, and H-P3/H-P7 contradict it generally.
- `deliverables/ai/P2/language/pasm2/setpat.yaml:16-17`: "The PAT event flag (POLLPAT/WAITPAT/JPAT/JNPAT) is cleared on SETPAT and is then set whenever the selected condition holds"
- `deliverables/ai/P2/language/pasm2/pollpat.yaml:10-11`: "After a SETPAT D,S the pin-pattern-detected event flag is set whenever the condition selected by the C and Z flag values when SETPAT executed holds"
- `deliverables/ai/P2/language/pasm2/waitpat.yaml:26-28`: the same sentence
- `deliverables/ai/P2/architecture/event_system.yaml:122`: `set_by: "After SETPAT: (INA & D) != S with C=0, Z=0; (INA & D) == S with C=0, Z=1; ..."`
- `deliverables/ai/P2/architecture/event_system.yaml:283-286`: "C=0, Z=0  ->  event set whenever (INA & D) != S" (and the three others)
- `deliverables/ai/P2/architecture/event_system.yaml:338-340`: the example `SETPAT mask, pattern` / `WAITPAT ' Wait for (INA & mask) == pattern`. Under H-P3/H-P7, if INA already equals the pattern at the SETPAT, this WAITPAT waits for the next entry into the match, which may be never.
- `deliverables/ai/P2/language/pasm2/concepts/event_interrupt_config.yaml:127`: "SETPAT clears the PAT event flag and sets the pattern; the flag is then set whenever (INA & D) != S (C=0, Z=0), ..."
- Not contradicted (neutral wording): `jpat.yaml:6-8`, `jnpat.yaml:7-9` ("set according to the pin pattern match or mismatch configured by SETPAT"), `getbrk.yaml:45` ("D[08] pin pattern match occurred").

**XMT**: "ready for a new command". The raw run contradicts it for an idle streamer after a lone
command, in three rigs.
- `deliverables/ai/P2/language/pasm2/pollxmt.yaml:9-10`: "The streamer-empty event flag is set whenever the streamer is ready for a new command."
- `deliverables/ai/P2/language/pasm2/waitxmt.yaml:26-27`: the same sentence
- `deliverables/ai/P2/language/pasm2/jxmt.yaml:6-7` and `jnxmt.yaml:8-9`: "The flag is set whenever the streamer is ready for a new command."
- `deliverables/ai/P2/language/pasm2/xcont.yaml:46`: "WAITXMT: Wait for the streamer-empty event (set whenever the streamer is ready for a new command)"
- `deliverables/ai/P2/architecture/event_system.yaml:132`: `set_by: "The streamer being ready for a new command"` (the name at `:39` and `:131`, "command buffer empty", is closer to H-X1)
- `deliverables/ai/P2/language/pasm2/concepts/event_interrupt_config.yaml:98`: `10: "Streamer is ready for another command, established by XINIT/XZERO/XCONT"`. "Established by XINIT" is contradicted: no lone XINIT raised it.
- `deliverables/ai/P2/architecture/interrupts.yaml:108` ("10 = streamer ready for another command") and `:339` ("Streamer ready for a new command (event 10)")
- `deliverables/ai/P2/language/pasm2/getbrk.yaml:43-44`: "D[10] streamer ready to accept a new command"

**XCONT/XZERO "waits"**: a by-product, raw and unaccepted. A single XCONT behind a running command
did not stall the cog (P-I `s_xmc` runs all reported; P-O state 3 reached its WAITXMT and timed out
at 385 clocks; P-O state 1's XCONT returned at once). This agrees with SD:1311 and
`architecture/streamer/overview.yaml:43-44`, but contradicts the unqualified instruction-wait wording:
- `deliverables/ai/P2/language/pasm2/xcont.yaml:36`: "Waits for the prior command's last clock cycle; if the streamer count has already run down to 0 it proceeds at once. If the prior command used count $FFFF (perpetual), it waits only for the next NCO rollover, at which point the streamer begins executing the new command."
- `deliverables/ai/P2/language/pasm2/xzero.yaml:32-36`: "XZERO waits for the prior command's last clock cycle. ..." XZERO was not run. The same buffer is predicted, and X-D/X-F2 measure it.
- `deliverables/ai/P2/architecture/streamer/overview.yaml:100, 105`: `purpose: "Issue command on final NCO rollover (waits) ..."`. This is ambiguous between the command waiting and the cog waiting. X-C/X-D `stall` values decide it.

---

## 6. Not checked here

- Nothing was run. The probe and the recipes are untested.
- The P-O state-1 instruction-to-GETCT estimate (≈20 clocks) is from the instruction list, not
  measured.
- Whether COGINIT resets SETPAT's configuration or the streamer's NCO and buffer. Only indirect
  evidence exists: in P-I, `s_xs` after `s_xmc` still produced XFI, so the NCO was not left at 0.
  The probe's preamble makes the design independent of this.
- The HDL study lines are cited only as a source of hypotheses (lead tier). No claim here rests on
  them.
