# BV-04c second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160309.log` (L = log file line), program
`tests/test-bv-04c-hub-fifo-ops.spin2` (S = program line). Bare board, nothing attached, 2026-12-15, Rev C, N = 1 board,
3 fresh-cog runs per case. Source at HEAD (`git status` on `tests/` is clean) is the version run; the binary hash is not in the log.
Second reader: every verdict re-derived from the raw log lines with the program's own classification code
(`s_read` S:642-694, `v_read` S:736-771, `w_read` S:787-815, `s_leg`/`s_legs` S:1089-1149, `c_leg`/`r_legs` S:1151-1203,
`w_legs` S:1205-1240, `x_op` S:1245-1338, verdict printers S:1340-1448, engine S:1538-1624).

**Order kept.** This file was written without opening `CF/analysis/BV-04c.md`, `BV-05.md` or `BV-06.md`. I did not read any other
reader's analysis or scripts; the only prior second read opened is `BV-15-second-read.md`, as the form.

**Method.** One script, `/tmp/claude-1000/s/525132025012/scratchpad/s3/recompute_bv04c.py` (reads the log only). It checks the integrity
counts, rebuilds the 2612-byte hub-code buffer from the program's constants (S:314-349, templates S:1511-1528), re-runs the
construction controls on the rebuild, re-applies `s_read`'s class rule to every printed run line and every printed leg line, and
re-derives every value reading (`AT-j`, `NOT-IN-REGION`, `j`) by searching the rebuilt buffer. One input is taken from the log, not
from the program text: the high 12 bits of a trace long (`$F54`); the printed RFLONG value `$F546_22C1` (L73) fixes them, and the
formula then reproduces that value exactly. Nothing in this file depends on those 12 bits except the RFLONG `j`; the byte, word and
RFVAR readings use bytes `$C1`/`$22` that the program's constants fix.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Title line `=== BV-04c` | L21 |
| Closing line | L151 `--- end of report: 130 lines above ---`, whole, on one line |
| Report lines L21..L150 | 130, contiguous (no gap, no foreign line); N = 130: **matches** |
| Checkpoint before arm D (L89) | prints 68; lines L21..L88 = 68: matches |
| Checkpoint before arm W (L110) | prints 89; lines L21..L109 = 89: matches |
| Truncation | `[CUT]` 0; longest report line 253 characters after the prefix against LINE_MAX 400 |
| Engine failures | no "did not report" / "cog 0 stopped it" line; no `NEITHER-REPORT-NOR-MARK`, `NO-REPORT`, `FLUSH-STALL` class anywhere |
| End marker | `=== END ===` L152 (96 ms after the closing line; the program waits 100 ms), then the runner's shutdown lines |
| Run time | 2.6 s (first loader line L13 to `=== END ===` L152), inside the header's "about 3 s"; the header's "about 132 lines" is an estimate, the count is 130 |
| Preamble | L13-L20 (loader, `* Hi! from FLASH *` of the image already in flash, `Prop_Ver G`, the `.Cog0 INIT` of the new load) precede the title and are outside N, as the header says |

LOG TAIL LOST does not apply. Every checkpoint stands, so every line stands.

## 1. Rig controls (all three arms print them; `x_ctl`, S:1078-1087)

Re-derived from L23: E = `$55E0` (mod 32 = 0, >= `$400`); buffer 2612 bytes, so it ends at `$6014`; canary `$6020` is at or after that;
`blk $48E8`, `lineBuf $5430`, `lineCount $55C8` and B `$496C` all lie below E; cog-0 stack `$6094` is past the 16-long canary
(`$6020` + 64 = `$6060`); S = E + 1284 = `$5AE4` (printed). All held.

Construction, re-checked on my rebuild for every op long (RFBYTE..RFVAR, RDFAST, NOP, JMP D): no byte of V (`$21 $23 $25 $27`), of
`$5A` or of B (`$30..$3F`) in the buffer or in the two template longs (0 hits for every op); from E+8 every byte at position 0, 1 or 2
of a long, and every pad and data byte, has a high nibble of 2, 4, 8, A, C or E (0 exceptions). So the cancelled-long argument
(S:103-108) holds on the bytes. Held; reproduced.

## 2. Stream legs (S:1127-1149), from the printed last-run raw values

Class rule `s_read` applied to each printed line (IRET1 - E, mod 4, masks A and L):

| Leg | Arm lines | IRET1 - E | mod 4 | A | L | My class | Printed | Needed |
|---|---|---|---|---|---|---|---|---|
| + JMP D to trace 3 | L40, L94, L115 | 728 | 0 | %11111000 | 0 | GAP | GAP | GAP, A = traces 3..7 |
| + JMP D to trace 3 + 1 | L42, L96, L117 | 729 | 1 | %00000000 | 0 | NOT-LONG-ALIGNED | same | NOT-LONG-ALIGNED, mod 1, no trace |
| + JMP D to S (arm D) | L99 | 1984 | 0 | %00000000 | %11111111 | MOVED-TO-S | same | MOVED-TO-S |
| - NOP | L45, L101, L120 | 740 | 0 | %11111111 | 0 | IN-ORDER | same | IN-ORDER, no zone L trace |

The - leg also needs the buffer unchanged, canary intact and RF destination `$5A5A_5A5A` (L45, L101, L120 print `NO-CHANGE`,
`bytes changed 0`, `canary intact 1`, `RF destination $5A5A_5A5A`). The unaligned-target control (no trace ran from it) reads A = L = 0
on L42, L96, L117. Only the last run of each leg is printed; "every run" rests on the program's own `bHeld` (S:1113-1117), see NOT CHECKED.

The class names themselves have a reach check: IRET1 - E = 728 and 740 are both inside zone A's pad (E+84 .. E+1284), so the
`D2` window (IRET1 at E+40 or later) is satisfied by every printed line.

## 3. Arm R, g2-10 (RFBYTE, RFWORD, RFLONG, RFVAR from hub RAM at E+4)

**Value legs** (S:1186-1203), re-derived from the rebuilt buffer (cog RDFAST #0 at E+40 then the op; B = bytes `$30..$3F`):

| Op | + leg value (L47-L50) | From the source bytes at E+40 | Unique offset | j | - leg value at B (L52-L55) | In buffer? |
|---|---|---|---|---|---|---|
| RFBYTE | `$0000_0080` | `$80` | E+40 | 36 | `$0000_0030` | no |
| RFWORD | `$0000_8180` | `$8180` | E+40 | 36 | `$0000_3130` | no |
| RFLONG | `$8382_8180` | `$8382_8180` | E+40 | 36 | `$3332_3130` | no |
| RFVAR | `$1060_8080` | bytes `$80 $81 $82 $83` decode to `$1060_8080` | E+40 | 36 | `$0000_0030` | no |

All eight held: the values equal the bytes the read form takes, the unique match is at j = 36, and B's bytes are nowhere in the buffer.

**Op rows** (L57-L59, L65-L67, L73-L75, L81-L83; three runs each, all identical within an op):

| Op | Value (every run) | My search of the rebuilt buffer | j | Stream: IRET1 - E, A, L | My class |
|---|---|---|---|---|---|
| RFBYTE | `$0000_00C1` | one hit, E+12 | 8 | 740, %00000001, 0 | GAP |
| RFWORD | `$0000_22C1` | one hit, E+12 | 8 | 740, %00000001, 0 | GAP |
| RFLONG | `$F546_22C1` | one hit, E+12 | 8 | 740, %11111101, 0 | GAP |
| RFVAR | `$0000_1141` | one hit, E+12 (`$C1`, then `$22` ends the number: `$41 + ($22 << 7)` = `$1141`) | 8 | 740, %00000001, 0 | GAP |

The twelve run lines match my re-derivation in class, value class, j and IRET1 - E (script: "run lines differing: 0"). D2: 3 of 3
runs reached the hub mark and reported past the trace window for every op (L60, L68, L76, L84). Canary changed after 0 of 3 runs.

**Reproduced:** RFBYTE, RFWORD, RFLONG, RFVAR stream **GAP**, value **AT-j, j = 8**, in every run.

**What the raw masks add (not a verdict).** The masks fit "the op took bytes from the instruction stream": RFLONG takes 4 bytes, and
exactly trace 1 (E+12) is missing (A = %11111101); RFBYTE, RFWORD and RFVAR take 1, 2 and 2 bytes, after which every following long
is decoded off its alignment and is cancelled by construction, so only trace 0 ran (A = %00000001). The value at j = 8 is trace 1's
first bytes in all four cases. I state this as the reading that fits all eight numbers; the program's pre-registered classes do not
claim a mechanism, and neither do I in the table below.

**Wording that the raw lines do not support.** The verdict text says "caught long-aligned in zone A's pad". That is `IRET1 mod 4`,
the program counter; it was 0 for RFBYTE, RFWORD and RFVAR even though, on the fit above, the byte stream was shifted by 1 or 2 bytes.
"Long-aligned" describes the PC only; it must not be quoted as the stream's alignment.

## 4. Arm D, g4-15 (RDFAST #0,S from hub RAM, S = zone L)

Legs and controls: section 2 (all held; L89-L109 print `held`). Arm D is gated by the NOT-LONG-ALIGNED leg as well (S:1484): it
held (L97).

Op rows L103-L105 (3 runs identical): IRET1 - E = 712, mod 4 = 0, A = %00000001, L = %11111111. `s_read`: zone L mask non-zero, `bMoveOk`,
L = $FF, mod 0, caught below S: **FETCHED-FROM-S**. Reproduced. D2: 3 of 3 (L106).

Cross-check from the legs: the JMP D to S leg shows every zone L trace runs when the PC goes to S (L99), and the NOP and JMP-to-trace-3 legs
show the PC is caught in zone A's pad otherwise (L94, L101); the op's row has both. IRET1 - E = 712 against 740 for the NOP: 28 bytes
earlier, about 14 clocks at 2 bytes a clock (EF-150), as a blocking RDFAST that takes longer than a NOP would give. Consistent, not proof.

## 5. Arm W, g2-18 (WFBYTE, WFWORD, WFLONG of V = `$2725_2321` from hub RAM at E+4)

**+ leg** (cog WRFAST #0 at E+44, then the op, then the end path's blocking RDFAST; L122-L124): V's low bytes found at E+44 (j =
44 - 4 = 40) with bytes changed 1, 2, 4 for width 1, 2, 4, first at op+40, canary intact. The comparison used for the hub runs sees a
write: held. The footnote (L126) is honest: for WFBYTE and WFWORD the leg rests on the RDFAST committing a part-filled long; it held.

**Op rows** (L127-L129, L135-L137, L143-L145): reported 1, mark 1, IRET1 - E = 740, A = %11111111, L = 0, `write -> NO-CHANGE`, bytes changed 0,
canary intact 1, in all nine runs. Stream class IN-ORDER (A = $FF, mod 0, L = 0): my class **IN-ORDER**. D2: 3 of 3 (L130, L138, L146). The
three ops took no instruction-stream bytes (A = $FF), unlike the RF ops.

**Reproduced:** WFBYTE, WFWORD, WFLONG stream **IN-ORDER**, write **NO-CHANGE**.

## 6. Alternative paths the controls do not exclude

- **NO-CHANGE is an absence**, and the program says what it excludes and does not: V's bytes are in no buffer byte, so a write of V
  anywhere in the 2612 bytes would show as a changed byte, and the + leg proves the same comparison and end path see a FIFO write. Not
  excluded, as the verdict text says: a write outside the buffer and canary, and one that lands after the report. That caveat belongs in
  anything that quotes NO-CHANGE.
- **GAP is a class, not a mechanism.** The masks fit byte consumption (section 3); a different cause that also removes traces 1..7 and
  returns the bytes at E+12 as the op's value is not shown by any leg to be impossible. No leg executes an RF op with the stream known
  unconsumed.
- **FETCHED-FROM-S names two readings only** (S:171); the program says so.
- **Stability, not coverage.** Three identical runs from one entry address and one hub phase show stability under that condition
  (§1.5.5); they add no input coverage. The program lists the phase and the FIFO fill as not varied.
- A byte match of `$C1` (RFBYTE) is a one-in-many coincidence by itself; it is the four ops together, the exact trace-1 missing in RFLONG,
  and the RFVAR decode that make the j = 8 reading firm.

## 7. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| Log integrity | whole; N = 130 = count; both checkpoints match | yes | no |
| R g2-10 RFBYTE stream | GAP | yes | no |
| R g2-10 RFBYTE value | AT-j, j = 8 | yes | no |
| R g2-10 RFWORD stream | GAP | yes | no |
| R g2-10 RFWORD value | AT-j, j = 8 | yes | no |
| R g2-10 RFLONG stream | GAP (A = %11111101) | yes | no |
| R g2-10 RFLONG value | AT-j, j = 8 | yes | no |
| R g2-10 RFVAR stream | GAP | yes | no |
| R g2-10 RFVAR value | AT-j, j = 8 | yes | no |
| D g4-15 RDFAST stream | FETCHED-FROM-S | yes | no |
| W g2-18 WFBYTE stream / write | IN-ORDER / NO-CHANGE | yes | no |
| W g2-18 WFWORD stream / write | IN-ORDER / NO-CHANGE | yes | no |
| W g2-18 WFLONG stream / write | IN-ORDER / NO-CHANGE | yes | no |

**VOID list:** none.

**Points where I could not reproduce a printed value:** none. Every IRET1 offset, mask, class, value, j, byte count, D2 count and
checkpoint count recomputes from the raw lines. The one input taken from the log rather than the program text is the `$F54` prefix of the
trace longs (above).

## 8. NOT CHECKED

- That the built binary is the HEAD source: no hash in the log; `bench/build/test-bv-04c-hub-fifo-ops.bin` (21,599 bytes, 16:02) was built
  before the run, but no hash was compared or recompiled.
- Legs and run lines for runs 1 and 2 of each leg: only the last run of each leg is printed; "every run" rests on the program's `bHeld`.
- Runs of the arms at other entry addresses, other hub phases, or other FIFO fill; RFVARS and ops with WC/WZ (not run by the program).
- A write outside the buffer and canary, or after the report (excluded by no leg).
- That the board was the Rev C board named in the dispatch (the log prints only `Prop_Ver G`).
- Why an RF op at E+4 returns the bytes at E+12 rather than E+8 (the FIFO's read-ahead depth); the program does not predict it.
