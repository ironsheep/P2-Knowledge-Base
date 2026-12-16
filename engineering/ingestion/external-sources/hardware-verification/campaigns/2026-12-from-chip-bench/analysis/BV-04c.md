# BV-04c hub-fifo-ops: first-reader analysis (2026-12-15)

First reader. Method (AUTHORITATIVE-SOURCES §1.5.3, plan §6): header and verdict code read first (the program's `VERDICT` lines were in view when I read the log, so independence is in the arithmetic, not in order of reading); log integrity; every leg and control; then each reading re-derived from the printed raw values by `/tmp/claude-1000/s/525132025012/scratchpad/a3/bv04c_check.py` (a re-implementation of `s_read`, `v_read` and the leg tests, with the hub-code buffer rebuilt from the header's template longs); then compared with the printed verdict.

Log (cited `L<n>`, the file's own line numbers): `.../campaigns/2026-12-from-chip-bench/bench/logs/headless_261215-160309.log` (156 lines).
Program (cited `S<n>`): `.../campaigns/2026-12-from-chip-bench/tests/test-bv-04c-hub-fifo-ops.spin2` (1,650 lines). `git log 19258cef..HEAD` over the three Group A sources prints nothing and `git status` shows no change under `tests/`: HEAD is the version run.
Registers: VO-J-116 (arm D), VO-J-117 (arm R), VO-J-118 (arm W), all OPEN (`VERIFICATION-OPPORTUNITIES.md:169-171`). Hint rows named in the header are leads only; none is cited here as agreement.

## 0. Binary, board, run, log integrity

| Item | Value |
|---|---|
| Run | Group A, bare board, no wires, headless runner, 2026-12-15 16:03:09 to 16:03:12 (L1, L152); `pnut-term-ts` v1.1.4 (L2); `pnut-ts` v1.55.13 (`bench/run-summary.md:144`); PropPlug `P6yh4spg` (L10) |
| Binary | `bench/build/test-bv-04c-hub-fifo-ops.bin`, 21,599 bytes (`run-summary.md:165`; file size agrees), mtime 2026-12-15 16:02:15 (before the run), SHA-256 `0275a5669fbe7d85901a6770bdb92d5023c569a96c1cf5d606a78d7532ad0320`. The log carries name only; the tie is name, size and mtime. I did not rebuild it. |
| Board | Rev C, N = 1, bare board, no wires: from the dispatch, not from the log. 200 MHz from the 20 MHz crystal (`_clkfreq`, S:284). |
| Download and end | download completed (L19); `=== END ===` at L152 (L153 the runner's detection); exit 0, PASS (`run-summary.md:185`); report spans 16:03:10.266 to 16:03:12.147, far under the 30 s hang limit |

### 0.1 Log integrity (LOG TAIL LOST test, S:78-83)

- Closing line `--- end of report: 130 lines above ---` (L151), present and whole.
- Report lines from the `=== BV-04c` title (L21) to the line before the closing line (L150): 150 - 21 + 1 = **130**; N = 130. The script's count agrees (130 of 130). The program's own estimate was "about 132"; 130 is the printed count (no engine was stopped by cog 0, so the "one more per stopped engine" term is 0).
- Checkpoints: `before arm D: 68 lines above` (L89) = L21..L88 = 68; `before arm W: 89 lines above` (L110) = L21..L109 = 89. Both whole and equal. **Not LOG TAIL LOST.**
- No `[CUT]` line; timestamps rise; no repeated line. No "an engine cog did not report" line anywhere, no `NO-REPORT`, `ELSEWHERE`, `OTHER`, `EARLY` or `FLUSH-STALL` class in any raw line: each of the 24 op runs printed `reported 1 mark 1 kind 1` (kind 1 = the INT1 ISR ran); the legs print only their last run, but a leg is judged on all 3 runs reading the expected class (S:1113), which needs each to have reported with kind 1, and every leg held. No runaway: the hub-execution arms, including RDFAST (which redirected the fetch) and WFxxxx (which could write), caught the cog inside the buffer every time (IRET1 at E+712 to E+740, E = $0000_55E0, buffer 2,612 bytes). The canary past the buffer was intact after every run (the `sub-reading` lines read "had changed after 0 of 3 runs", L61, L69, L77, L85, L107, L131, L139, L147; the leg lines print `canary intact 1`).
- I can see nothing about pins from a log (the rig attaches nothing and reads none); the program has no pin instruction. The tail shows nothing disturbed.

## 1. Summary

| Arm | Op | Verdict (re-derived) | Printed verdict agrees | VOID | VO row |
|---|---|---|---|---|---|
| R stream | RFBYTE | GAP (A %00000001, L %00000000, IRET1 - E 740, mod 4 0), 3 of 3 runs | yes (L63) | no | VO-J-117 |
| R value | RFBYTE | AT-j, j = 8 (value $0000_00C1) | yes (L64) | no | VO-J-117 |
| R stream | RFWORD | GAP (A %00000001, off 740, mod 0) | yes (L71) | no | VO-J-117 |
| R value | RFWORD | AT-j, j = 8 ($0000_22C1) | yes (L72) | no | VO-J-117 |
| R stream | RFLONG | GAP (A %11111101, off 740, mod 0) | yes (L79) | no | VO-J-117 |
| R value | RFLONG | AT-j, j = 8 ($F546_22C1) | yes (L80) | no | VO-J-117 |
| R stream | RFVAR | GAP (A %00000001, off 740, mod 0) | yes (L87) | no | VO-J-117 |
| R value | RFVAR | AT-j, j = 8 ($0000_1141) | yes (L88) | no | VO-J-117 |
| D stream | RDFAST #0,S | FETCHED-FROM-S (A %00000001, L %11111111, off 712, mod 0) | yes (L109) | no | VO-J-116 |
| W stream | WFBYTE | IN-ORDER (A %11111111, off 740) | yes (L133) | no | VO-J-118 |
| W write | WFBYTE | NO-CHANGE | yes (L134) | no | VO-J-118 |
| W stream | WFWORD | IN-ORDER | yes (L141) | no | VO-J-118 |
| W write | WFWORD | NO-CHANGE | yes (L142) | no | VO-J-118 |
| W stream | WFLONG | IN-ORDER | yes (L149) | no | VO-J-118 |
| W write | WFLONG | NO-CHANGE | yes (L150) | no | VO-J-118 |

Every re-derived reading equals the printed one. No arm is NO VERDICT, INCONCLUSIVE or VOID. Every result is one of the pre-registered outcomes; none is outside them (section 6).

## 2. Controls and legs (all arms; re-derived by the script)

Controls (rig lines L23, L37-39, L91-93, L112-114): E = $0000_55E0, mod 32 = 0, above $400 (S:559); every cog-0 variable below E (blk $48E8, lineBuf $5430, lineCount $55C8, B $496C), canary $6020 after the buffer (the program's own check S:560-562 prints "held"), cog-0 stack near $6094 past the canary; no forbidden byte (V's, $5A, B's $3x) in any template long or the built buffer. Held in all three arms.

Stream legs, each run three times, last run printed (rows of the script's first block; arms R, D, W alike):

| Leg | Expected (S:1140-1149) | Read (L40-46, L94-102, L115-120) | Held |
|---|---|---|---|
| + JMP D to zone A trace 3 | GAP, A %11111000, L 0, mod 0 | GAP, A %11111000, L %0, IRET1 - E 728, mod 0 | yes, 3 arms |
| + JMP D to trace 3 + 1 byte | NOT-LONG-ALIGNED, mod 1, no trace | NOT-LONG-ALIGNED, A 0, L 0, IRET1 - E 729, mod 1 | yes, 3 arms |
| control: no trace from the unaligned target | A = L = 0 in the same runs | held | yes, 3 arms |
| + JMP D to S (arm D) | MOVED-TO-S, A 0, L %11111111 | MOVED-TO-S, A 0, L %11111111, IRET1 - E 1984 | yes (L99-100) |
| - NOP | IN-ORDER, A %11111111, L 0, no byte changed, canary intact, RF dest $5A5A_5A5A | exactly that, IRET1 - E 740 | yes, 3 arms |

I re-derived each class from the printed fields with the source's `s_read` rules (kind 1, IRET1 inside the buffer, IRET1 bits 31..30 = 0 so C = Z = 0 at the catch, trace-clean 1, masks, mod 4): all agree with the printed class. The unaligned + leg held, so the stream readings of arms R, D and W are not gated off (S:1355-1357 not taken).

Value legs (arm R, L47-56): cog RDFAST #0 at E+40 then each op read $80, $8180, $8382_8180, and RFVAR $1060_8080; I rebuilt the buffer and each value matches exactly one byte offset, E+40 (j = 36), for every op (RFVAR decoded as S:696-714: $80,$81,$82,$83 give 0 + $80 + $8000 + $83 << 21 = $1060_8080). The - leg (RDFAST at B, bytes $30..) read $30, $3130, $3332_3130, $30: none of them is in the buffer, NOT-IN-REGION for every op. Held (L51, L56).

W + leg (L121-126): after a cog WRFAST #0 at E+44, WFBYTE, WFWORD and WFLONG wrote V's low 1, 2 and 4 bytes at E+44 (`bytes changed` 1, 2, 4; first at op+40), canary intact, the end path's blocking RDFAST having committed the part-filled long. Held; the source's own note (L126) says that WFBYTE and WFWORD rest on a commit no document states, and the leg shows it for these three widths on this board.

D2 (S:1316-1322): every op reached its hub mark in 3 of 3 runs, reported, and was caught past its trace window (IRET1 at E+40 or later) in 3 of 3: L60, L68, L76, L84, L106, L130, L138, L146.

## 3. Arm R: RFBYTE, RFWORD, RFLONG, RFVAR from hub RAM (VO-J-117)

Raw per run (L57-59, L65-67, L73-75, L81-83), identical in all 3 runs of each op:

| Op | value read | A mask | L mask | IRET1 - E | derived value class |
|---|---|---|---|---|---|
| RFBYTE | $0000_00C1 | %00000001 | 0 | 740 | AT-j, one match at E+12, j = 8 |
| RFWORD | $0000_22C1 | %00000001 | 0 | 740 | AT-j, E+12, j = 8 |
| RFLONG | $F546_22C1 | %11111101 | 0 | 740 | AT-j, E+12, j = 8 |
| RFVAR | $0000_1141 | %00000001 | 0 | 740 | AT-j, E+12, j = 8 (bytes $C1 $22: $41 + $22 << 7) |

Each value is the buffer's bytes at the op's width starting at E+12 (j = 8 past the op's own address E+4), i.e. the first bytes of zone A trace 1. The register was not left at $5A5A_5A5A (not UNCHANGED). `nHit == 1` for each (the script's search over all 2,609 start offsets), so AT-j, not IN-PAD or AMBIGUOUS.

Stream: GAP for all four, caught long-aligned in zone A's pad at E+740 (the NOP leg's own catch address), C = Z = 0. Beyond the program's classes, the printed masks fit one picture without needing any other: the op took the bytes it returned from the instruction stream. RFLONG's missing trace is exactly trace 1 (A %11111101), the long whose bytes it returned; RFBYTE, RFWORD and RFVAR, which returned 1, 2 and 2 bytes of trace 1, left only trace 0 running. That picture is my reading of consistent numbers; the program does not measure the mechanism and it does not rank it against others (section 4).

Re-derived verdicts: all 8 lines agree.

## 4. Arm D: RDFAST #0,S from hub RAM, S in zone L (VO-J-116)

Raw (L103-105), identical in 3 of 3 runs: reported 1, mark 1, kind 1, IRET1 $0000_58A8 (E + 712, mod 4 0), A %00000001, L %11111111, traces clean. By `s_read` (S:673-686): A-pad catch, L mask full and long-aligned, `bMoveOk` true: FETCHED-FROM-S. The two halves are each read by a leg: every zone L trace ran (the JMP D to S leg reads all eight, L99), and a catch long-aligned in zone A's pad (the NOP and trace-3 legs, L94, L101). The op took the stream to S (all eight zone L traces ran) while the PC (IRET1) kept counting through zone A: only zone A trace 0 ran after the op. The catch is at E+712, 28 bytes (7 longs) earlier than the NOP leg's E+740 for the same 400 clocks: consistent with the blocking RDFAST costing about 14 more clocks than a NOP, which I note and do not gate. Verdict agrees (L109).

## 5. Arm W: WFBYTE, WFWORD, WFLONG of V = $2725_2321 from hub RAM (VO-J-118)

Raw (L127-129, L135-137, L143-145), identical in 3 of 3 runs for each op: A %11111111, L 0, IRET1 - E 740 (the NOP leg's), `write -> NO-CHANGE; bytes changed 0`, canary intact. D2 for an absence (S:1435-1436): every run's hub mark landed and every run reported from past zone A's traces, so it ran the end path (a blocking RDFAST, then 40 clocks of X_SETTLE) before the comparison; and the + leg's write, which ran the same end path, was found by the same comparison (1, 2, 4 bytes at E+44). Both D2 conditions are met. Verdicts agree (L133-134, L141-142, L149-150).

## 6. Alternative paths the controls do not exclude, and results matching no pre-registered outcome

1. **W, NO-CHANGE and the missing control.** No hub run executed a WRFAST. In hub execution the FIFO is in read mode, so a WFxxxx there has no write FIFO to feed. The rig has no leg that runs WFBYTE/WFWORD/WFLONG from cog code after a read-mode RDFAST and shows whether they write: so NO-CHANGE here cannot be told from "a WFxxxx writes nothing unless a WRFAST is active". The result is true as stated ("these three ops, run from hub RAM with no WRFAST, changed no byte of the buffer or canary, by the report time"), and says less than "hub execution bars the write". The header names this partly ("not excluded": a write outside the buffer and the canary; a write that lands after the report).
2. **R, the mechanism.** AT-j says where the value came from (E+12 for all four), and the masks say which following longs did not run. They do not say why. A stolen stream and an op that cancels the following longs by another route both fit the masks; the AT-j values favour the first, since RFLONG's value is the missing long. One entry address, one hub phase, one fresh-cog start, N = 1: not varied (header, S:158-162). A value matching a different offset at the op's width is excluded here by `nHit == 1`.
3. **D, mechanism.** FETCHED-FROM-S names two readings only (header S:169-172); it does not say the FIFO was re-aimed, only that the executed longs came from S while the PC counter kept its linear course. A no-wait RDFAST (D[31] = 1), another block count, and an S outside the buffer are not run (header).
4. **GAP is the program's word for "some zone A traces did not run"**, a mask observation. Neither the fetch nor the PC increment was observed directly.
5. **Nothing here is outside the pre-registered outcomes.** All 15 verdict lines are named classes; no INCONCLUSIVE, NO VERDICT or OTHER. The values printed (the +8 offset, 740 against 712) are new facts inside named classes, not unregistered classes.

## 7. EF candidates (one line each, strength as measured; nothing drafted or filed)

1. RFBYTE, RFWORD, RFLONG and RFVAR executed from hub RAM (buffer E = $55E0 entered by JMP at 400 clocks before a CT interrupt, op at E+4, C = Z = 0, C/Z unchanged at the catch) returned the buffer's bytes starting 8 bytes past the op's own address (first bytes of the second long after the op), at the op's width, in 3 of 3 fresh-cog runs; the destination register's $5A5A_5A5A sentinel was overwritten. One entry address and one hub phase. VO-J-117.
2. In the same runs the long-aligned PC reached the interrupt in zone A's pad having run zone A trace 0 only (RFBYTE, RFWORD, RFVAR) or all traces but trace 1 (RFLONG): the instructions after the op did not all run. VO-J-117. (The mechanism, a stream consumed by the op, is not measured.)
3. RDFAST #0,S (blocking) executed from hub RAM with S = a second code zone in the buffer: the eight longs at S ran after the op while the interrupt's PC read inside the first zone's pad (E+712, long-aligned), 3 of 3 runs; one zone-A trace ran after the op. VO-J-116.
4. WFBYTE, WFWORD and WFLONG executed from hub RAM with no WRFAST in force changed no byte of the 2,612-byte buffer or the 64-byte canary after the end path's blocking RDFAST and 40-clock settle, and the instructions after them all ran in order, 3 of 3 runs; the same ops from cog code after a WRFAST wrote V's low 1, 2 and 4 bytes. Tested scope: no WFxxxx from cog code with a read-mode FIFO; no write outside the buffer or later than the report is excluded. VO-J-118.

## 8. Not checked, deviations

- **Not independently re-derived:** the engine's execution itself (INT1 timing, C and Z at the catch beyond IRET1's bits 31..30), the DEBUG transport, the pre-registered text lines L24-35 (read, not re-derived).
- **Binary:** not rebuilt; the tie to the run is name, size 21,599 and mtime, plus the SHA-256 above of the container file.
- **Operator facts** (Rev C, N = 1, bare board) are from the dispatch, not the log.
- **Order of reading:** I read the whole log, VERDICT lines included, before deriving; the script's re-derivation is independent in arithmetic only.
- **Process:** I wrote this file and one script, `/tmp/claude-1000/s/525132025012/scratchpad/a3/bv04c_check.py`; I ran no project gate, edited no other file and staged or committed nothing.
