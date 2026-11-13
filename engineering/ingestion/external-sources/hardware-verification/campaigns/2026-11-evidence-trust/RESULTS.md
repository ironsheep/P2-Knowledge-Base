# Campaign 2026-11 evidence trust — Visit 1, Visit 1B, Visit 2, Visit 3 and Visit 4 results (2026-11-12, 2026-11-13)

Visit 1 and Visit 1B: bare Rev C board, 200 MHz from the 20 MHz crystal, `pnut-ts` v1.55.10 `-d`, run by Stephen on
2026-11-12. Visit 2, Visit 3 and Visit 4 (`pnut-ts` v1.55.12 `-d`, run on 2026-11-13) are in their own sections below. Each
accepted result is an entry in [`../../P2-EMPIRICAL-FINDINGS.md`](../../P2-EMPIRICAL-FINDINGS.md) under
"2026-11 evidence-trust campaign — Visit 1", "— Visit 1B", the Visit 2 and Visit 3 section or "— Visit 4", and a row in
[`../../EF-INDEX.md`](../../EF-INDEX.md). Every
entry was derived from the raw log by a first reader and re-derived by a second reader, and carries the
second reader's wording corrections. Raw logs are not versioned.

**Source versions.** The `.spin2` files of P-A, P-B, P-C, P-J and P-L in the working tree were changed after
the Visit-1 run (fixes for the held items below). The source and `.bin` that ran in Visit 1 are those of commit
`5a73787f`; the `.bin` size and SHA-256 in each Visit-1 entry are that run's. The Visit-1B runs used the sources of
commit `922c5b28`, with the `.bin` size and SHA-256 recorded in each Visit-1B entry.

## Entries recorded, per program

| Program | Log | EF ids | Facts |
|---|---|---|---|
| P-A instruction flow and cog | `debug_261112-134335` | EF-124 .. EF-130 | COGATN upper mask bits ignored; self-strobe attention interrupt; COGINIT S to PTRB 32 bits; SETQ to PTRA 32 bits; taken branch plus next instruction 6; hub `JMP D` 15..22; cog CALLA/CALLB/RETA/RETB +1 at an unaligned PTRx |
| P-B E1 map | `debug_261112-134346` | EF-131 .. EF-135 | ten ALTx between SETQ and a block RDLONG; N-field family; ALTD at seven pointer forms; ALTD at five transfer kinds; AUGS index and absolute, assembler AUGD fill |
| P-I S-branch `##Label` | `debug_261112-134407` | EF-136 .. EF-137 | 42 S-branch instructions other than DJNZ: cog lands at PC plus the field, hub lands on the label |
| P-J SETQ spans, block limits and timing | `debug_261112-134418` | EF-138 .. EF-144 | non-adjacent SETQ not applied by 44 span instructions; RDLONG after separated SETQ; count above 511 wraps; LUT `$1FC` wraps; ALTD `$204`; FIFO delays block writes; block rate and start-up |
| P-K cog lifecycle | `debug_261112-134124` | EF-145 .. EF-149 | COGINIT clears DIR/OUT/C/Z/STALLI/selectors; keeps PA/PB/Q/LUT/CT; stack entries; Goertzel totals kept at D[5] = 1; event flags INT/XRL/ATN/QMT cleared, SE/FBW/XFI/XRO kept |
| P-L interrupt and execution timing | `debug_261112-134433` | EF-150 .. EF-167 | hub 2 clocks per instruction; hub REP cost; hub JMP to cog; interrupt branch 4 / 13..20; CT1 latency 8..9; ATN flag not cleared; deferral; REP hold-off; WAITX; entry and save; skip resume; nested REP; REP edges; SKIP across REP; call forms under skip; SKIPF patterns; TRGINT1 under STALLI in hub |
| P-O bit-exact, LUT and CORDIC | `debug_261112-134447` | EF-168 .. EF-186 | XORO32 is xoroshiro32++; `??` width; SEUSS maps; RGBSQZ bit 31; ALTI; second AUGS/AUGD; RDLUT/WRLUT PTRx and register forms; SETLUTS boundary; LUT block sizes; CORDIC one held result per channel; empty reads; QSQRT GETQY; CORDIC across COGINIT; hub operations in CORDIC loops; over-range QDIV; QDIV/QFRAC exact; QVECTOR angle unit; crossing access +1 |
| P-D streamer and Goertzel | `debug_261112-134311`, `debug_261112-134323` | EF-187 .. EF-192 | debug-enabled cog without BRK reads the same; BRK delay; GETXACC residue across COGINIT; GETXACC clears nothing in seven non-Goertzel classes; SINC2 accumulation; a read inside a SINC2 burst |
| P-C E7 map | `debug_261112-134501` | none | the whole run is gated by a rig defect (see below); re-run in Visit 1B (EF-207 .. EF-213) |

## Visit 1B — re-run of the held items (2026-11-12, 15:31–15:34)

Entries EF-193 .. EF-218, in the ledger section "2026-11 evidence-trust campaign — Visit 1B". Sources of commit
`922c5b28` (P-K: `0550d36a`); each `.bin` equalled a fresh compile of its source when it was run; PNut-Term-TS v1.1.2.
The P-K entries are from a later load (21:37, P-K alone, board power-cycled), after the 15:31–15:34 loads.

| Program | Log | EF ids | Facts |
|---|---|---|---|
| P-P PAT and XMT event premises (new) | `debug_261112-153208` | EF-193 .. EF-197 | the PAT flag is set on a false-to-true transition of the SETPAT condition, not while it holds, and not again after a consume (EF-193, EF-194); the XMT flag is not set by an idle streamer, an empty buffer or a lone `XINIT` (EF-195); it was set after a queued `XCONT` took over, within 10 clocks of an NCO start, and after a lone `XCONT` or `XZERO` (EF-196); an `XCONT` into an empty buffer returns in 2 clocks, a third command waited 249 (EF-197) |
| P-A instruction flow and cog | `debug_261112-153221` | EF-198 | hub `JMP D`, `CALLA D`, `CALLB D` to a target +1..+3 bytes past a long at two slot phases cost the same as to a long-aligned target; the documented extra clock was not observed (`NOT-OBSERVED`) |
| P-B E1 map | `debug_261112-153240` | EF-199 | lone `AUGD`: the three further longs written are the guards after the probe long, record slots 9..11, each `$1357_9AAA`; no mechanism |
| P-I S-branch `##Label` | `debug_261112-153248` | EF-200 .. EF-201 | JPAT, JNPAT, JXMT, JNXMT: cog lands at PC plus the field, hub lands on the label; with them the 46 other S-branches are complete (cog 46 PC+FIELD, hub 46 LABEL) |
| P-J SETQ spans, block limits and timing | `debug_261112-153305` | EF-202 .. EF-203 | hub longs for cog `$1F8..$1FD` equal the values set in PTRA, PTRB, DIRA, DIRB, OUTA, OUTB; the longs for `$1FE` and `$1FF` hold `$0000_01F8` and `$4000_0200`, not INA or INB |
| P-L interrupt and execution timing | `debug_261112-153319` | EF-204 | COGATN to the attention flag is exactly 2 clocks; the ISR's first GETCT reads 8..9 clocks after the COGATN's start |
| P-O bit-exact, LUT and CORDIC | `debug_261112-153332` | EF-205 .. EF-206 | `WAITXMT WC/WZ/WCZ` without SETQ writes 0 to the named flag(s) and leaves the other; the CORDIC hub-operation arm read different costs in the 1B build than in the Visit-1 build (regression mismatch against EF-182) |
| P-C E7 map | `debug_261112-153348` | EF-207 .. EF-213 | write window k = 0..8; every single-read gap 2..16; second start phase; SETQ block read d = 4, 6..16; followers (`NOT-OBSERVED`); SETQ-first; SETQ2 block read |
| P-K cog lifecycle (P-K-only load, 21:37, commit `0550d36a`, `.bin` 27,917 bytes) | `debug_261112-213740` | EF-214 .. EF-218 | a pending AUGS / AUGD is not seen after a COGINIT of a running or stopped cog (self restart: none seen, cause not separable); Goertzel totals kept at D[5] = 0 (20 of 20 restart rows); PAT and XMT flags kept (12 of 12 restart rows each); COGINIT to the target's first GETCT 537 + ((4 - k) mod 8) loaded, 30 + ((4 - k) mod 8) hub start; a lock number stays allocated at the census taken at once after COGSTOP, COGINIT and a self stop, its hold released. EF-145 .. EF-149 reproduced cell for cell, no supersession; XFI / XRO read kept again by a new route (a second observation of EF-149) |

**Reproduced, not filed again.** The first readers found every other P-A, P-B, P-I, P-J, P-L and P-O reading of Visit 1 reproduced in
Visit 1B with no disagreement except EF-182 (EF-206); differences are addresses only (P-A cog `ptrx` +5, hub placement +`$60`; P-B
hub `before`/`after` +`$104`; P-L hub code +`$64`, one slice, with every hub reading unchanged). These regression comparisons were
made by the first readers; the second readers re-derived the new items and the EF-182 table, not the full regression tables of P-A, P-B, P-J and P-L.

**Not filed.** The P-O arm A sweep: seven cog pairings x four start lags read NO READING by design (no torn value in 28 crossing
phase-cases; both byte-by-byte controls tore in every phase); its text must not be turned into "never torn". P-K: its first 1B load ran
nothing (a layout check, fixed in `0550d36a`); the P-K-only re-run is filed (EF-214 .. EF-218). Not filed from that re-run: the F04 CT1, CT2
and CT3 flags (18 cells, NO READING by design) and the F21 no-load cog `$000` form (NO READING, foreign code in the cog).

## Visit 2 and Visit 3 (2026-11-13, 10:29–10:33)

Visit 2: bare Rev C P2 Edge, nothing attached, no jumpers, 200 MHz from the 20 MHz crystal, five RAM loads in the order
of `RUN-SHEET-VISIT-2.md` with no power-cycle between them (P-E 10:29:05, P-F 10:29:16, P-M 10:29:30, P-N 10:29:46,
P-G 10:30:48). Visit 3: the same board 2 min 21 s later with jumpers P0→P2 and P1→P3 (P-G3, 10:33:09). All programs
built with `pnut-ts` v1.55.12 `-d`; each `.bin` equals a fresh compile of its source (hash of the container file
equals the first reader's rebuild); the logs carry the size and the load's modification time only, never the hash,
so the downloaded image is tied to the hash by size and mtime. Accepted results are EF-219 .. EF-240, each derived
from the raw rows by a first reader and re-derived by a second reader; the second readers' wording corrections are
carried in the entries. The corrections-register findings these runs file are F-696 .. F-715 (YAML held).

| Program | Log | Binary (commit) | EF ids | Facts |
|---|---|---|---|---|
| P-E DAC ADC enable | `debug_261113-102905` | 22,238 B (`afb8d9a5`) | EF-219 .. EF-221 | in `%00010` and `%00011` with TT = `%00`, OUT high shows no ADC on either the read state or `RQPIN`, on both pin pairs, while TT = `%01` runs it (EF-219); EF-071 holds on P2/P3 (EF-220); in the ADC-off conditions IN still rises and `RQPIN` reads 0 (EF-221) |
| P-F sync-serial first word | `debug_261113-102916` | 23,926 B (`927c1f54`) | EF-222 .. EF-224 | the order of the first write against DIRH decides; the gap (2 to 100,004 clocks), rate (10 to 1,000 clocks per transition), history and pre-load word do not (EF-222); a word written while DIR is low is sent first also across `WRPIN #0` and a re-configuration, partly superseding EF-090's "W2 sent twice" (EF-223); start-stop controls (EF-224) |
| P-M smart-pin modes | `debug_261113-102930` | 33,434 B (`65e67b23`) | EF-229 .. EF-235 | `%10101` Z below X after a late first rise (EF-229); `%11010` Z bits 31..8 zero in PASM2 (EF-230) and the ADC input mode needed (EF-231); `%00111`/`%00110` phase written in reset kept (EF-232); `%11100` with B = own pin shifts once and stops (EF-233); `%11101` with B = own pin clocked by its own output (EF-234); `%00110` mean period X·2^32/Y (EF-235) |
| P-N streamer pin capture | `debug_261113-102946` | 28,802 B (`2f464885`) | EF-225 .. EF-228 | filt0 lag at taps 1..7, phase-dependent, the phase offset not one constant across taps (EF-225); filt1..3 equal filt0 at taps 0 and 3 (EF-226); the as-found filters equal Table 30 (EF-227); 32-pin wrap groups `%101..%111` WRAP (EF-228) |
| P-G USB pair, Visit 2 | `debug_261113-103048` | 30,138 B (`435ce3c1`) | EF-236 .. EF-240 (with Visit 3) | error bit [6] set by an EOP SE0 of 4 bit periods, not 3 (EF-236); status bits [2]..[0] follow the line, [3] steady state (EF-237); one `WRPIN` on both pins or one per pin gives the same start (EF-238); D[14] alone exchanges the driven J and K levels, the host IDLE reads `%00` (EF-239) |
| P-G3 USB D[14], Visit 3 (jumpers) | `debug_261113-103309` | 22,746 B (`435ce3c1`) | (EF-239, EF-240) | the jumpered pads agree with the routed monitors on transmit, IDLE and known words (second observer of EF-239); a sniffer pair classifies J and K by its own D[14] (EF-240) |

Binary SHA-256: P-E `9e69d041c0e08df9a923752ec140906044b2b787e5ba19d1f3d14ceb1d70575a`; P-F
`a1e88a2ae4c0f20371334b11686e3acccba4ab457bc4b8aebb878a4ced475e6b`; P-M
`e961fb0e3ebe8ab07c4c5379999393b1a6cf0a3960defde5546d12336d5ea458`; P-N
`49af4e0f770ee88c5447de2d45410e9023f1229b6572a7503d9301068163c269`; P-G
`400a8b7efc3d4c50e0beeb1f171a995a9d1a7d5a75250b7f0c3326767b98a1e0`; P-G3
`eef10240264095d8f2fb91bcecf03d9b0f3969c7a38f2c23ede8ef67c0e5edb4`.

**Findings filed.** P-E F-696 .. F-699, P-F F-700 .. F-701, P-N F-702 .. F-703, P-M F-704 .. F-710, P-G F-711 .. F-715
(`../../../../operations/P2KB-CORRECTION-FINDINGS.md`). F-696 needs Stephen's ruling on the wording of erratum E6
(AUTHORITATIVE-SOURCES §1.6).

### Non-results and held items — Visit 2 and Visit 3

| Program | Item | Cause | Status |
|---|---|---|---|
| P-M | M4-out mode arms (`%11000`, `%11001`, `%11010`, `%11011`, `%11101`, `%11111`, arms 3 to 8) | **VOID: rig defect at S571**, `cells[n * CL + 4] := o * F_OUT \| pr * F_PRE`. In Spin2 `\|` binds tighter than `*`, so the line computes `o * (F_OUT \| pr) * F_PRE`: flag words 0, 0, 2, 2, and every mode cell ran with OUT = 0, with the pre-charge following the nominal OUT bit instead of the nominal pre-charge bit (a scratch `pnut-ts -l` build gave `K00` 0, `K01` 0, `K10` 2, `K11` 2) | no EF. Re-run after the fix below; no served line may use these arms |
| P-M | five `NOT SEPARABLE` lines (`%11000`, `%11001`, `%11010`, `%11101`, `%11111`) | the in-cell float control (P6) read the same pre-charge in both cells of every pair, so it refused a verdict; the control caught the pre-charge half of the defect only, and OUT = 0 is invisible to it | void with the arms above |
| P-M | `%11011` USB pair "HELD WITH TT=%00 ... codes L H L H" (two lines) | **false reading.** The pair has no in-cell control (`ctl := FALSE`); the raw rows show both pads reading 0 after a low pre-charge and 1024 after a high one, at TT `%00` and `%01`, with OUT 0: they followed the pre-charge and were not held. The line must feed nothing, including "consistent with SD:4583's 15k pull-downs" | void with the arms above |
| P-M | (h) M4R ADC loading (EXERCISED, LOAD SEEN class X at OUT 0 and OUT 1) and (i) DOC cells (`%11100\|P_OE` held low, `%11110\|P_OE` held high, TT = `%01` only) | valid readings (DAT-table cells, flags verified, P6 F in every pair), but not standalone ledger entries: (h) is the premise reading that fixes how an ADC-mode HELD may be worded, (i) answers no open question and changes no served line | **held**: fold into the M4-out record after the fixed re-run ((h) as the premise reading, (i) under Controls, with these rows as the first observation) |
| P-M | RX-a (own pad undriven, `%11101`) | NOT OBSERVABLE as pre-registered: no B edge, IN stayed 0 in 3 of 3 | not a result by design; nothing is served for the undriven own pad |
| P-G | bit time (f): V2 W0, W1, W2 and V3 W1, W3 read `NO READING` (five BIT TIME lines) | **rig defect: the exact-equality repeat rule on a whole-sample span is too strict.** The span is a whole number of samples (66.7 samples at baud 3932, 123.2 at 491), so each repeat lands on one of two neighbouring counts (132 or 134 half-samples at 3932, 246 or 248 at 491: bit time 165/167 or 1332/1343 tenths of a clock) by the sampler's phase; every one of the 24 single runs lies within -1.00 % .. +0.64 % of the baud field, inside the 3 % band, but a withheld verdict is not overridden from the raw lines (§1.5.3). Three of eight cells read (V3 W0, V3 W2, V2 W3), none by both observers, and D[14] = 0 at baud 3932 (W1) read in neither program | **HELD**, no EF; re-run both V2 and V3 after the fix below |
| P-G | record-B DP IN count (the upper pin's IN high 4,000 clocks after the first J written after DIRH, 177 of 177 runs; low in the 3 LOWER runs; record A low 180 of 180) | printed, not judged: no pre-registered reading, so it grounds no served text (F-715) | to be pre-registered on the re-run |
| P-G | G3-LOWER `SYNC FAIL` × 3 | expected (design risk 8): P1 is a plain pin, so its IN never rises and the SYNC times out three times; G3 records the sync as a field, not a void run | not a non-result of any verdict |
| P-N | model readings at taps 10, 14, 19 and 22 (PREMISE `NOT TESTED`, four LONG lines `NO PREDICTION`) and DEF filt1, filt2, filt3 `NO PREDICTION` (DEF filt1 at tap 5) | the pre-registered `INCONSISTENT ACROSS TAPS` reading (EF-225) switches every model reading beyond tap 7 off by design (S:176-194); no gate failed, no CAR failed, no reading fell outside the registered set. The coarse-tap raw lags are raw values only. AF filt2 and filt3 (taps 19, 22) do have a verdict (AS FOUND = TABLE 30 DEFAULT), which needs no model | the program working as designed; a re-run must pre-register a model that admits a tap-dependent phase term before taps 10, 14, 19, 22 can be judged (planning item, not done) |
| P-N | N4 1-pin `%110` and `%111`: LOW EXCLUDED, `NOT COMPARED` | pre-registered: WRAP's pins there (P48..P63) are not driven on this bench | accepted as an exclusion only (EF-228) |

**Fix requirements for the P-M re-run** (second reader, `pm-second-read.md` B3 Q1; none made yet): (1) parenthesise
S571 as `(o * F_OUT) | (pr * F_PRE)`. (2) `pins_ok()` must call `m4build` itself (it runs before the first arm) and
check the eight built flag words in the order the loop builds them, **`{2,0,3,1}` per TT**, not the first reader's
`{1,0,3,2}`, and check the TT bit of each word (`w | (tt * TT01)`, S566). (3) A pre-charge premise for **every** M4
cell, not only the USB pair: read P4's pad (P3), P5's pad and P6 once after the release and before the WRPINs (between
S2204 and S2208), store the three bits in the record, and make the classifier refuse a pair whose two cells did not
have opposite pre-charges (NOT SEPARABLE, pre-charge premise failed). (4) Print each cell's built flags and stored
pre-charge bits on its RAW line, and give the cells where the pad cannot show OUT (TT `%00` everywhere; `%11011`, whose
OUT is overridden) an OUT premise: the worker stores its own OUTA bit for P4/P5 after the OUTC (S2205-2207). (5)
Pre-register the shape of the ADC arms' TT `%00` class X, not a numeric band fitted to this run: TT `%00` pre-high
1024 and pre-low strictly inside 0..1024 with P6 F, and M4R LOAD SEEN (class X) at the same OUT in the same run reads
"TT=%00: THE ADC INPUT MOVES THE FLOATING PAD (as M4R)"; otherwise X stays OTHER; under §11 such a reading still
claims no drive. (6) A constructed trace of `m4build`'s output in the design (§1.5.2 rule 7 extended to run-time
stimulus builders), a new build and hash, a design §12 entry and a delta review of the changed pre-registrations
(§1.5.2 rule 2); §11's served-text constraints are unchanged. (7) The header's grid rule (S:195-199) keeps 36 cells and
the arm table runs 31 (`Y = $2000_0000` only at X = 1): correct the text. Every other family repeats; their readings
then carry Support "repeated (2)", which adds stability and not coverage (§1.5.5).

**Fix requirements for the P-G bit-time re-run** (second reader, `pg-second-read.md` B3 Q2; none made yet): in both
programs apply the REP rule to the per-repeat class, not to the raw tenths: each repeat classifies BAUD FIELD (within
3 %) or MOVED (with its ratio); the cell reads only when all three repeats read and give the same class (for MOVED,
ratios within 3 % of each other), otherwise `NO READING` (VARIES) with the per-repeat values printed first; print the
per-repeat spans and their min..max on the verdict line; pre-register this in both headers and correct the header
text "within 3 % of 65536/baud" to "655360/baud tenths" (S2:290, S3:170; the code compares tenths, S2:2046, S3:1038),
and the V3 header's "a constant few" release clocks (S3:96); hand-trace constructed records first (167, 167, 165 at
3932 reads BAUD FIELD; 167, 1334, 167 reads NO READING VARIES; 1334, 1334, 1343 at 3932 reads MOVED, ratio about 8.0).
The same pass should pre-register the record-B DP IN reading ("DP IN after the first J written after DIRH: RISES /
DOES NOT RISE"; record A, 180 of 180 low, is the ready negative control; add one timing point and a SOP-first
alternative). The BIT TIME, TRANSMIT, IDLE and KNOWN WORDS paths do not otherwise change. The first reader raised this
design gap (§7 risk 13 named only a SOPS miss as a route to VARIES); its planning-gap paragraph is not written here.

## Visit 4 (2026-11-13, 15:47–15:58)

Four RAM loads on the same bare Rev C P2 Edge, 200 MHz from the 20 MHz crystal, no power-cycle between them: P-M 15:47:09,
P-N 15:47:22, P-G (bare, routed monitors) 15:56:46, and 1 min 29 s later P-G3 with jumpers P0→P2 and P1→P3 (15:58:15).
All four programs were built from commit `9825e495` with `pnut-ts` v1.55.12 `-d`; each `.bin` equals a fresh compile of its
source (the container file's hash equals the first reader's rebuild); the logs carry the size and the load's modification
time only, so the downloaded image is tied to the hash by size and mtime. Accepted results are EF-241 .. EF-251, each
derived from the raw rows by a first reader and re-derived by a second reader, whose Part B rulings are carried in the
entries (reads in `engineering/analysis/2026-11-13-evidence-trust-v4-results/`). Every gate passed in every load, nothing
hung, and no log carried a non-result word outside its legend except the two expected P-G rate-cell NO READINGs per log.

| Program | Log | Binary (commit) | EF ids | Facts |
|---|---|---|---|---|
| P-M M4-out | `debug_261113-154709` | 21,678 B (`9825e495`) | EF-241 .. EF-243 | in `%11000`, `%11001`, `%11010` with `P_ADC_1X` and DIR low, TT `%00` left P4's pad floating (pre-high 1024 of 1024, pre-low 530–531, as normal-mode `P_ADC_1X`; attribution to the ADC input inferred) and TT `%01` read it 0 of 1024 at both OUT levels (EF-241); in the USB pair `%11011` neither pad was moved by a drive or a pull within about 62 µs, at both TT, both OUT and all four D[15:14] words (EF-242); in `%11101` and `%11111` TT `%00` floated and TT `%01` read low whatever OUT was (EF-243) |
| P-N long taps | `debug_261113-154722` | 28,454 B (`9825e495`) | EF-244 .. EF-247 | filt0 at taps 1..7 follows (N−1)·2^T + ((2^(T−1) − c − ψ) mod 2^T) + 2 with one c = 4 (EF-244); the same model, not refitted, predicts filt0 at taps 8..22 to within one sample, c fixed to the clock by a wrap pair (EF-245); filt1..3 equal filt0 at taps 1, 2, 4..7 and 10, 14, 19, 22 (EF-246); the rig's GETCT frame is the target + 6 after DRVH and DRVL and the relative-A REF pin is on the pin's own sample (EF-247) |
| P-G USB (bare) | `debug_261113-155646` | 30,978 B (`9825e495`) | EF-248, EF-249, EF-250 | D[14] alone leaves the bit time at the baud field's (EF-248, with the jumper load); the upper pin's IN stays low with nothing written and the first J written after DIRH raises it (EF-249); a SOP written first is output and raises IN, the pair's own receiver decodes nothing (EF-250) |
| P-G3 USB (jumpers) | `debug_261113-155815` | 25,822 B (`9825e495`) | EF-248 (second observer), EF-251 | the jumpered pads agree with the routed monitors on the bit time (EF-248); a sniffer decodes only with the driver's D[14] (EF-251) |

Binary SHA-256: P-M `3fc6edbeecfc6e222e4c5da4a50587d533963a75017fa9329b0b80cd8e16777c`; P-N
`e586d0486f37ae38e1c296566952ab6667918b384030520a66e0d7e1bceec770`; P-G
`1fd8b16902b3784a1c60f47001aa8aacc33da0ae43eed638d2ae5ee62a4dc781`; P-G3
`ff9e31131f292d654d74e735c0335661e8b66e4cc848daca61ea9893f6047511`.

**Findings.** F-716 .. F-718 are new (P-M, the reset-state lines of `smart_pins.yaml`); F-702, F-714 and F-715 carry a
dated Visit-4 update with the revised proposed correction (`../../../../operations/P2KB-CORRECTION-FINDINGS.md`). The YAML is held.

**Held items of Visit 2 and Visit 3, settled.** The P-M M4-out arms (void, rig defect) were re-run with the fix: every one
of the 282 recorded condition words equals the intended word, and EF-241 .. EF-243 stand on them. Held item (h) (the M4R
ADC loading cells) is the premise reading of EF-241; held item (i) (the DOC cells) is the shared Controls of EF-242 and
EF-243, not an entry. The false `%11011` "HELD" reading of Visit 2 is replaced by EF-242 (both pins floated). The P-G
bit time (five NO READING lines) is EF-248, and the record-B DP IN count that grounded nothing is now pre-registered and
read (EF-249). The P-N model readings at taps 10, 14, 19 and 22, which had no verdict, are judged (EF-245, EF-246); the
post-hoc cross-tap fit recorded under Visit 2 as "not a result" is now a prospective, confirmed reading (EF-244, EF-245).
EF-225 and EF-226 are extended by the new entries, not superseded.

### Held, not run and not filed — Visit 4

| Program | Item | Status |
|---|---|---|
| P-N | filt1 at its Table 30 setting (3 flip-flops, tap 5) | not run (FT has L0 and L3 at tap 5 only); listed in EF-246's not-tested |
| P-N | taps 23..31; filt1..3 at the SWEEP taps; lengths 3 and 5 at taps 5..7; the B input | not run, listed in the entries |
| P-N | the INTERIM REPORT (L1460-L1599) | a complete earlier pass over runs #0-#1425, equal to the FINAL REPORT in every reading; the final is the record, nothing filed from it |
| P-G | rate cells W1 @491 and W2 @3932, both observers | NO READING by design (W1 no SOP pattern, W2 no structure); the decision THE BAUD FIELD SETS THE RATE rests on the own-cadence cells (EF-248) |
| P-G | own receiver FOLLOWS ITS OWN D14 (24 of 24), TRANSMIT, IDLE, KNOWN WORDS, RECEIVE | repeats of EF-239 and EF-240, filed as support lines in the index, not as entries |
| P-G | why the pair's own receiver decodes nothing after a SOP-first start | unexplained: the missing J and the host IDLE start change together (EF-250). The second reader's discriminating run, not built: from host IDLE write an SE0 (`WYPIN #1`), let its IN rise, then the SOP |
| P-M | an odd pin outside the USB pair; TT `%10` / `%11`; the state after DIRH; IN or Z in reset | not run (ruled out of this load), listed in the entries |

## Register findings settled by these runs

| Finding | State | Entry |
|---|---|---|
| F-651 (XORO32 algorithm name) | settled for xoroshiro32++ | EF-168 |
| F-652 (CORDIC results held per channel) | settled for one held result per channel | EF-178 |
| F-653 (a write is lost if another hub instruction follows) | not settled: P-C ran in Visit 1B, but the write-follower arm covers only a RDLONG and a NOP as followers, and arm F follows the RDFAST, not a released write; no run follows a released WRLONG with a WRLONG, WRFAST, SETQ, lock op, COGINIT or COGSTOP (a W3 arm would be needed) | EF-207 (the read-back and NOP followers only) |

## Held, RIG FAIL and no reading — status after Visit 1B

| Program | Item | Cause | Status |
|---|---|---|---|
| P-A | hub `JMP D` / `CALLA D` / `CALLB D` alignment null (a +1 for a target one byte past a long was not seen) | a negative measured once at one offset and one slot phase; the byte at which the unaligned fetch began was never checked from the bytes | settled by EF-198 (`NOT-OBSERVED`: three forms, offsets +1..+3, two slot phases; the fetch began at the target's byte in 72 of 72 passes) |
| P-A | hub `CALLA` costs 4 clocks more than hub `CALLB` | unexplained | re-run: costs reproduced (23 and 19 at +0); not filed; see the unexplained list |
| P-B | lone `AUGD` case `HA_AUGD` (setq, augd, rdlong ptra++) | the rig prints OTHER: three further slots outside the landed block were written (spill 3), location not printed | settled by EF-199 (the location: record slots 9..11, each `$1357_9AAA`); the why is not explained |
| P-C | everything (arms D, W, F, S, Q and the write window) | the "canaries and image unchanged" flag was never set TRUE, so the gate printed RIG FAIL whatever the hub held | settled by EF-207 .. EF-213 (the fixed gate held on raw evidence; EF-211 `NOT-OBSERVED`) |
| P-I | JPAT, JNPAT | the PAT flag was not raised by `MODCZ` + `SETPAT #0,#0` + `WAITX #16`, cog and hub | settled by EF-200 (cog) and EF-201 (hub): the pin-transition PAT set-up raised the flag and the GETBRK gate held |
| P-I | JXMT, JNXMT | the XMT flag was not raised after `XINIT $4000_0004` + `WAITX #64`, cog and hub | settled by EF-200 (cog) and EF-201 (hub): `XINIT` plus a queued `XCONT` raised the flag and the GETBRK gate held (the XFI half of the gate passed on a leftover in some repeats) |
| P-J | `SETQ #511` then `WRLONG` of hub from cog `$000`, hub longs for `$1F8..$1FF` | eight hub longs were written with values the rig did not identify; the registers were not printed beside them | settled by EF-202 (`$1F8..$1FD`) and EF-203 (`$1FE`, `$1FF`; identity open) |
| P-K | pending AUGS and pending AUGD after COGINIT (12 lines) | oracle constant wrong: `augs #K` queues bits 31:9 of K | settled by EF-214 (P-K-only load, constants corrected: running and stopped cogs CLEARED in 8 of 8 cells; self restart, AUGS and AUGD alike: none seen, cause not separable) |
| P-K | Goertzel after COGINIT with D[5] = 0 (12 lines) | the first Goertzel burst of the program reads 63 terms (EF-070), failing the model premise | settled by EF-215 (the priming burst fixed the premise; KEPT in 20 of 20 restart rows) |
| P-K | F04 PAT and XMT (12 lines) | the control did not read the flag set after its own route | settled by EF-216 (the control read both set; KEPT in 12 of 12 restart rows each) |
| P-K | F04 CT1, CT2, CT3 (18 lines) | no reading: the level flag is set again by its sensor; no fix by design | not a result: NO READING again in all 18 cells, by design; no release was seen in any pass or restart (the pass-2 control reads the flags set); no EF |
| P-K | F21 (3 lines) | the GETCT / SETQ / GETCT ruler read 0, so no form was a measurement | load and hub forms settled by EF-217 (ruler 4, now a measurement); the no-load cog `$000` form is not a result: NO READING, foreign code ran in the cog (see the unexplained list); no EF |
| P-K | F22 (control run 1 and the step verdicts) | six locks (0..5) were allocated, and not returned, when F22 began; cause unexplained | settled by EF-218; the leak was F21's: the census was whole before and between the F22 runs and short by locks 0..5 only after F21 (`$9 / $7FC0` against `$F / $7FFF`) |
| P-L | record F: COGATN to the flag "EXACT 2" and COGATN to the ISR "8..9" | the sender's `GETCT` stamps were not printed | settled by EF-204 (sender offset 4 in 24 of 24 passes; EXACT 2 and RANGE 8..9) |
| P-O | arm W (WAITXMT), 6 cells | the premise P0 missed and the state-0 steps hung | settled by EF-205 (6 of 6 cells CLEARED) |
| P-O | record E20 (no torn value at a crossing access) | held: the relative slot phases that occurred were not logged, and the detector control is a wide-window tear | re-run: NO READING by design (phase sweep over seven cog pairings x four start lags, 0 torn in 28 crossing phase-cases); not filed |
| P-O | RETIn | not measured by design | none |

The ATN-flag-not-cleared and ATN-INT-set results of P-L stand and are in EF-155; the two latency figures
that were held are EF-204.

## Unexplained observations (recorded, not chased)

- P-L: a CT1 event arriving during `WAITX #200` branches one instruction later than a `TRGINT1` raised before it (h = 6 against h = 4). Not an entry. Reproduced in 1B.
- P-L: `SKIPF` before a `REP #2,#4` leaves counts 4, 3, 2 in cog, matching none of the three models. Not an entry. Reproduced in 1B.
- P-C: every WRFAST follower run prints `data changed 16` with all cells clean; the end-of-run `hub data changed 0` stands. The 1B reads mark it as a counter artefact: 16 appears in all 16 WRFAST runs (the NOP control and the waiting form included), 16 is the run's trial count, and every cell reads `.`. The candidate cause is a counter incremented on every trial if the Spin2 `and` evaluates both operands (`wfOth > 0 and info[...]++`); the Spin2 `and` rule was not verified.
- P-C: in arm Q the LUT is written outside the destination after the SETQ2 release (four longs, the first at LUT `$000` holding a block-source long); unexplained. The destination and the guard longs are not printed (the printed X record is the cog-register block); to explain it the rig must print `R_LUT` and every changed LUT address with its old and new value for the first X trial of a run.
- P-A: hub `CALLA` costs 4 clocks more than hub `CALLB` at +0 (23 and 19; 24 and 20 at the second slot phase). Moving the target one slice later raised every CALLA and CALLB pass by 1 and rotated the `JMP D` sequence by one pass. A fit with the target-slice distance exists (6 slices after the call for CALLA, 2 for CALLB) and has not been tested: CALLA and CALLB were never run at the same relation. Compare CALLA with CALLA and CALLB with CALLB only.
- P-D: the first SINC1 zero burst of a fresh cog gained -19 (B1 - B0) where the previous run in that cog ended with a SINC1 burst and -4,864 (= 256 C) where it ended with a SINC2 burst; consistent with the first stage also surviving COGSTOP/COGINIT. Not pre-registered.
- P-K: GETBRK D[0] = 1 after a restart with D[5] = 1 at S = 0, 0 after a load start. The second read says this is probably expected: D[5] = 1 is the HUBEXEC bit, and `getbrk.yaml` says D[0] = 1 if the cog started in hub-exec. Not a finding unless a bench question shows otherwise.
- P-O: QDIV over-range, post hoc: Q = (S - 1 - hi) mod 2^32 fits 10 of 13 new cases and both EF-116 controls and fails 3; not a pre-registered reading.
- P-O: the CORDIC hub-operation arm read different costs in the Visit-1B build than in the Visit-1 build (EF-206); the cause is not tested.
- P-I, P-K, P-O (Visit 1): the PAT and XMT flags were not raised by the rigs' set-ups. Visit 1B: the pin-transition PAT set-up and the `XINIT` plus queued `XCONT` XMT set-up raise them (P-I gates, P-P), and the flags are not level flags (EF-193 .. EF-196).
- P-P: in arm X-D (a third command waiting for the buffer) no XMT flag was present at the first sample, 271, ten clocks after the third `XCONT` returned at 261; the flag was first seen at 1307. Observed and unexplained (EF-196).
- P-P and P-I: the constant background in the GETBRK word differs between the rigs: P-P `g0` reads `$0000_000E` throughout, P-I `snap0` reads `$0070` (bits 4..6 stale); the cause of the difference is not established.
- P-I: bit 8 (PAT) and bit 10 (XMT) are clear at the start of each next run after a run whose last post-set-up word had them set, while bits 11 and 12 (XFI, XRO) persist; whether the jump, the cog restart or something else clears them is not separated.
- P-J: the hub longs for cog `$1FE` and `$1FF` hold `$0000_01F8` and `$4000_0200` (the same two values in Visit 1 on a different `.bin`); their identity is open (EF-203).
- P-J: the single-run `clocks` of the count arm for ops 0 and 1 are 2 higher than in Visit 1 (op 2 unchanged); consistent with the swept start-up range for the op, not explained per run.
- P-B: after `SETQ #3` / `AUGD` / `RDLONG ptra++` the probe `WRLONG #imm` value appears in the three longs after the probe long; why the SETQ count appears to outlive the RDLONG while an AUGD is pending is not explained (EF-199 gives the location only).
- P-K, F21 no-load cog `$000` form (`debug_261112-213740`, L641-644; `S:` is a line of `tests/test-evidence-trust-pk-cog-lifecycle.spin2`; UNEXPLAINED rig finding, not a KB correction): the cog ran code that is not the target's, and **how control reached `l_ent` at cog register 14 is not established**. Established: the pad longs `trec[8..10]` read `0, 0, $AD60_2607` (L635-636), which is `IF_Z LOCKREL 19` (CSV:271) and equals cog registers 19, 20, 21 written by the lock worker's `setq #2 / wrlong l_num, l_p` when `l_ent` runs in place at cog 14 (the load image puts `l_ent` 14 longs after `tt_ent`, L634); the one launch with mark `$0000_0001` (phase 2, launch 1) is the worker's `wrlong #1, ptra[LR_READY]`; of 32 launches 5 never reported, 20 read a constant first long (t1 - t0 about -5.05e8; the hub form's last first long is 505,579,831, `$1E22_8937`, L636, so |t1| is small, not a clock read), 6 carried the hub target's mark. The same mechanism accounts for Visit 1's ruler 0, `tout[0] = $AD60_2607` and the six leaked locks (EF-218 places the leak in F21). Not explained: why a start with D[5] = 1, S = 0 reaches registers 14 onward here, when the same start worked in all 56 no-load F03/F04 rows, and why phases 0, 1, 4, 6, 7 mostly give the constant first long while phases 2, 3, 5 give the hub mark or hang (four launches per phase do not separate a timing dependence). The two readers' suggested bisecting rig, not built: (a) fill registers 7..39 of the F21 image with a distinct no-op pattern so execution cannot reach `l_ent`, or (b) write a different mark from each of the first instructions of `tt_ent`, so the entry point is read, not inferred. Related rig defects: the F21 image's 504 longs carry executable copies of `th_ent` and `l_ent`; the hung test precedes the mark test (`S:1567-1570`), so a launch that hangs and answers with another cog's mark prints only NO READING, and the pad longs are printed raw but never judged. Hypothesis, not claimed: condition `0000` is `_RET_` (CSV:434), so a cog running on past `tt_ent` would execute `tt_t` (the cog id 6) as `_RET_ ROR 0,6`.
- P-K rig labelling defect (explained; a label, not a measurement): `cls()` rewrites CLEARED to NOT KEPT for `IT_AUGS` only (`S:1057`), and the header text (`S:139-140`) gives the inseparability reasoning for AUGS only, so the AUGD self cell prints CLEARED (L309, L452) where the AUGS self cell prints NOT KEPT (L306, L449) from an identical construction (`AUGx; SETQ; COGINIT`, `S:2257-2260`, `S:2275-2278`) and identical readings. EF-214 records both as one reading. Fix for planning: extend the rewrite to `IT_AUGD` and add the AUGD sentence to the header.

Visit 2 and Visit 3 (2026-11-13), from the second reads in `engineering/analysis/2026-11-13-evidence-trust-v2-results/`:

- P-E, read-state duty above Z/P (`debug_261113-102905`): the mean read-state fraction (C2 count / 4,096) minus the mean Z(C2)/P is +0.87, +1.27, +0.64, +0.72, +1.03 and +0.28 percentage points in runs 1 to 6, always positive. In runs 1 and 4 (P = 65,536) every read-state sample lies above every Z/P (the smallest gap +0.44 and +0.43 points); in the P = 256 runs the ranges overlap (Z/P resolution 0.39 point); the read state also spreads 2 to 3 times wider than Z/P. Hypotheses only, none tested: a 6-clock-stride read aliasing against the bitstream; the two observables cover different windows (read state the first 24,576 clocks after the 10,000-clock settle, Z one full period one to two periods later); the two paths count different things. No reading depends on it.
- P-E, P4/P5 `%00001` C2 above EF-071's ranges: this run 2,129..2,158 (mean 2,142.4) against EF-071's 1,963..2,093 and 1,958..2,017; the lowest sample is 36 above EF-071 run 1's highest and 112 above run 2's (the mean is 114 and 155 above the midpoints); P2/P3 (2,091..2,113) meets run 1's top; EF-071's own two runs differ by 76 at the top. The rigs differ in X and Y written (here 0 and 0, EF-071 none), in waiting for two IN rises and an `AKPIN` between conditions, in binary and compiler (1.55.8 to 1.55.12) and in date; none separated. EF-071 published no value baseline, and the reading needs only 1..4,095, so this is a value difference and not a reading mismatch.
- P-N, post-hoc cross-tap fit (`debug_261113-102946`): the per-tap offsets e_T = 1, 0, 2, 14, 6, 22, 54 for T = 1..7 satisfy e_T ≡ 2^(T−1) − 10 (mod 2^T); equivalently lag = (N−1)·2^T + ((2^(T−1) + c − φ) mod 2^T) + 2 with c = −10, which fits all 414 filtered construction-P cells at taps 0..7 exactly (c = −10 is the only value in −64..63; no constant e in −128..127 fits) and the 24 coarse-tap raw cells at taps 10, 14, 19, 22 within one sample (exact at tap 10; at K = 128, 4,096, 32,768 the formula is K − 8 above the measured lag, arithmetic of the whole-sample capture). **Fitted after the run, not pre-registered, not a result, no EF, no mechanism** (the reading of a shift on the 0→1 transition of CT bit T−1 is the first reader's guess; c also contains this rig's WAITCT1 → DRVH → pin → REF path, so the absolute phase is not established). It is the natural pre-registered model for a re-run, and it must not enter a register entry or be read against SD:2780.
- P-M, `%11101` Z survives DIRL, `WRPIN 0` and a new mode write (`debug_261113-102930`, L98-115): across the RX arms Z reads `$A500_0000`, `$A5A5_0000`, `$A5A5_A500` (RX-K+), unchanged through RX-K− and RX-a (no clock), `$A5A5_A5A5` (RX-b), `$00A5_A5A5`, `$0000_A5A5`, `$0000_00A5` (RX-c0), `$FF00_0000`, `$FFFF_0000`, `$FFFF_FF00` (RX-c1): each word shifts in at the top and the previous run's bits move down by 8, across cog 0's PINCLEAR, the worker's `WRPIN 0`/DIRL, a fresh worker cog, a new `WRPIN`/`WXPIN` and a reset period before DIRH. IN does not carry over. No reading changes (every reading uses the top byte after a full word, or IN); the "byte" printed on the no-IN lines (RX-K−, RX-a) is stale. The Silicon Doc gives no reset condition for `%11101` (SD:4663-4681). Mechanism not established.
- P-M, NCO IN about one base period after the pad: in both `%00111` and `%00110`, IN rises about 112-120 clocks (about one base period, B = 100) after the pad shows the event (duty: pad 1496, IN 1616; with the phase 296 and 416; frequency N: Z[31] at 704 = 8 additions with the first near t = 0). The readings are relative and do not depend on it.
- P-M, M5 pad leading IN by about B + 20 (the same observation read as an offset): fpad is 120 clocks before fin in the N and A arms of both modes, and the offset is the same in N, A and K; both are sampled in the same loop iteration (S:2276-2279), so it is not poll lag. Cause not established; the overflow period 1,582 against 1,600 fits the poll granularity (plausible, not verified).
- P-M, `P_ADC_1X` floating pad drifting to about 54 % (normal mode, DIR low, OUT 0 or 1): the ADC's own bits (P3) converge from both sides to about 54 % in the second half of the window (pre-high 61.5 % to 53.7 %, pre-low 46.7 % to 54.1 %), and the pre-low pad is read high by P5 in only 16-17 of the first 512 reads and in all 512 of the second (the first half of the window is 512 reads of 12 clocks, about 6,100 clocks or 31 µs; the count does not locate the crossing, scattered reads near the threshold fit as well); the pre-high pad stays above the threshold on P5 while its ADC bits sit well below the driven rail. Mechanism (input load, bias, charge injection) not measured. Held with the M4R record.
- P-G, the J after the automatic EOP lasts longer on the jumpered pads (Visit 3) than on the routed monitors (Visit 2): 14-16 samples = 84-96 clocks against 5-6 samples = 30-36 clocks at baud 3932, 7-8 samples = 182-208 clocks against 5-6 = 130-156 at baud 491. The pad goes from driven J to IDLE, two 15k pull-downs not driven, so an RC decay is plausible and the extra capacitance of the jumper and second pad would lengthen it; not tested. No reading touches it (IDLE is read at sample 511; the bit-time span ends at the EOP SE0).
- P-G, the sync release clock steps by a deterministic amount per run (`debug_261113-103048`, `debug_261113-103309`): V2's low-speed block of 78 runs falls 133 to 59 by 1 clock per run, with three zero steps (123, 98, 73), and G5 at 491 continues the sweep (39 to 34); the full-speed block cycles 14..28 (about −9.7 modulo 16.67); V3 at 491 steps by −22 (PAD) and −52 (SNIFF), wrapping at about 134 clocks, one bit at 491. The values sweep the whole bit and wrap at its length, so the release waited for a real take at a bit boundary, which supports the early-release premise (an early release would sit at the instruction floor, about 14 clocks, in every run). Why the per-run step is 1, 22 or 52 clocks in the different blocks is not explained (it depends on cog 0's per-run timing against the fractional bit, which is not printed); no reading depends on it.
- P-M, `%11011` with OUT 0 showed no pull at TT `%00` or `%01` in the void rows (second read A8.4): not a result; if the fixed re-run confirms it, SD:4583's host pull-downs would not be active in reset in host mode with this X. Held with the M4-out arms. Visit 4 re-ran it (EF-242): neither pad moved within about 62 µs in any of the four words; SD:4583's resistors describe the IDLE state after DIRH and were neither measured nor contradicted, so nothing is said about them.

Visit 4 (2026-11-13), from the second reads in `engineering/analysis/2026-11-13-evidence-trust-v4-results/`:

- P-M, why the USB pair floats at TT `%01` (`debug_261113-154709`): the ADC modes, `%11101` and `%11111` read low at TT `%01`, `%11100` and `%11110` hold their documented level, and the pair `%11011` floats. The `*` (OUT overridden) marking of `SD:3843` does not sort them (`%11011`, `%11100`, `%11110` marked; ADC, `%11101`, `%11111` not). Recorded, not chased (EF-242).
- P-M, the pre-low total of the floating ADC pad: 530 or 531 in every one of the 24 pre-low cells (the 18 mode-arm cells and the 6 M4R loading cells), constant to ±1 within the build, and 2 above Visit 2's 528 / 529 (other build, `65e67b23`). The second reader's hypothesis: the condition word moved the release-to-first-read time from about 46 to about 84 clocks (design §V4.9), so a single monotone crossing would sit about 3 reads earlier, observed +2. A hypothesis only, not tested; a half-count print on the loading cells would close it. Not in any entry as a claim.
- P-N, the mechanism of the P/2 term (`debug_261113-154722`): the sawtooth's wrap sits at ψ ≡ P/2 − c (mod P) at every tap 1..22 with c fixed; that is consistent with a shift on the 0→1 transition of CT bit T−1 plus a fixed 10-clock path. An interpretation: this run read no CT bit, so which bit and which edge shifts is not established, and the absolute CT phase is not separated from the OUT → pin → IN path. It stays out of every entry and every served line. A direct CT-bit test, and taps 23..31, are not scheduled.
- P-N, the construction-T tap-3 lag changes between loads (EF-095 37, Visit 2 41, this load 35); all three are in S = {34..41} and the phase of construction T is not controlled or measured. Nothing depends on it.
- P-G, `glt` = 1 (a merged switching-glitch sample) in all 6 runs of the W1 rate cell (3 per log) and in no other run, although the FS cells switch J/K every 16.7 clocks under a 6-clock sample, so "bits shorter than a sample" alone does not explain it. No reading uses it.
- P-G, the sync release and rise clocks step by 10 clocks per run at baud 491 (the bare-board B-window 106, 96, 86 … 22; SOP-first 125, 115, 105), a per-run phase walk of cog 0 against the bit; the FS rise values (12..18, 14..17 clocks) sit at the instruction floor, so FS alone cannot separate a take at the bit boundary from a fixed latency. No reading uses either; the mechanism of the rise is not claimed (EF-249, EF-250).
- P-G, two SYNC tries in two runs of the load-4 W2 rate cell (`J:L157`, `J:L160`): the designed path (the 70-clock SYNC bound against a 133.5-clock bit), `sfail` 0, status OK.
- P-G, the post-EOP J is 5–6 samples on the routed monitors and 13–15 (FS) / 7–8 (LS) on the jumpers, as in Visit 2 and Visit 3 (see the Visit-3 bullet above); ruled not a reading by the design.
