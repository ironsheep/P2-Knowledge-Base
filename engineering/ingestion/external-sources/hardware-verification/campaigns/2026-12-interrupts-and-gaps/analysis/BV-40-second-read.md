# BV-40 second read (AUTHORITATIVE-SOURCES §1.5.3)

Rows VO-J-216 (arms A, B) and VO-J-220 (arm C). Log
`campaigns/2026-12-from-chip-bench/bench/logs/headless_261226-112755.log` (L = log file line), program
`tests/test-bv-40-nixint.spin2` (S = program line). One board, one load, 200 MHz, 2026-12-26. Second reader.

**Order kept.** No other file in `analysis/` was opened. There is no comparison with a first reading here.
**Method.** `/tmp/claude-1000/s/073422578145/scratchpad/bv4041.py`: line count; arm A classes from the printed entries
and D; all 96 raw lines parsed and compared run by run; arm B's IRET and latency lists against EF-153 and EF-154.
`x` = start of the NIXINT slot less the CT1 target. "Branch at +1" = IRETx is the instruction after the NIXINT slot.

## 0. Log integrity
- Report lines L21 to L285 = 265; the closing line (L286) says 265. `=== END ===` at L287. No line cut, none lost.
- The source read here compiles (`pnut-ts -d`) to the `.bin` in `tests/` and in `bench/build/`: md5
  `9f6e9c53994fa67b364117d20ed3103c`, three times the same.

## 1. Legs and controls
| Leg or control | Raw | Held |
|---|---|---|
| + leg, arm A (NOP for NIXINTx) | entries 1 1 1 1 in all 48 lines; D `$0C`, `$30`, `$C0` for INT1, 2, 3 | yes, L134, L136 |
| - leg, arm A | entries 0 0 0 0 in all 48 lines | yes, L135 |
| + leg, arm B (NIXINT alone, and STALLI) | class N at all 24 x, INT1, 2, 3 | yes, L228, L230 |
| - leg, arm B, 12 sweeps | class 0 at all 24 x | yes, L229 |
| Ruler | 72 in 12 trials, the table's 72 | yes, L139, L140 |
| Arm C, three levels | + leg 1,1; - leg 0,0; D[1] 1 and 0 | yes, L233 to L246 |
| Words exchanged | 7 of 7, three engines | yes, L28 to L30, L248 |
| Start states, window read back | no "not gated" line and no `CONTROL FAILED` line | yes |

The NOP rows also agree with values already held: branch at +1, 0, -1 after a lone `TRGINTx` (EF-153); first
instruction after a `REP` block (EF-157); ISR start 8 clocks after T at even x, 9 at odd x (EF-154). No difference at any x.

## 2. Arm A, VO-J-216: a single `TRGINTx`, 16 windows
The outcome is the same for INT1, INT2 and INT3 and in 4 of 4 runs in every window.

| Window | NIXINT row | NOP row's branch | Registered outcome | L |
|---|---|---|---|---|
| `TRGINT, NIXINT` | 1 entry, D `$0`, IRET `$18D` | +1 | **TAKEN-UNPROTECTED** | 34-48 |
| `TRGINT, NOP, NIXINT` | 1 entry, D normal | 0 | **TAKEN-NORMALLY**; branch before the NIXINT | 49-51 |
| `TRGINT, NOP, NOP, NIXINT` | 1 entry, D normal | -1 | **TAKEN-NORMALLY**; branch before the NIXINT | 52-54 |
| `REP #4,#1`, NIXINT last | 1 entry, D `$0`, IRET `$18D` | +1 | **TAKEN-UNPROTECTED** | 55-69 |
| `REP #4,#1`, NIXINT last but one | 0 entries | +2 | **CANCELLED** | 70-72 |
| `REP #4,#4`, NIXINT last | 1 entry, D `$0`, IRET `$18D` | +1 | **TAKEN-UNPROTECTED** | 73-87 |
| `REP #4,#4`, NIXINT last but one | 0 entries | +2 | **CANCELLED** | 88-90 |
| `STALLI`, the same seven, `ALLOWI` | 0 entries | +3 or +4 | **CANCELLED**, all seven | 91-111 |
| `STALLI`, `TRGINT, NIXINT`, 16 NOPs, `ALLOWI` | 0 entries | +21 | **CANCELLED** | 112-117 |
| `STALLI, TRGINT`, 4 NOPs, `ALLOWI, NIXINT` | 1 entry, D `$0`, IRET `$18D` | +1 | **TAKEN-UNPROTECTED** | 118-132 |

- **Direct sight of the cancel** (L113, L115, L117), D just before `ALLOWI`: NOP row `$0A`, `$22`, `$82` (pending);
  NIXINT row `$02` (idle), as in the no-trigger row. 4 of 4 runs, each level.
- **In the TAKEN-UNPROTECTED cases** the ISR ran once and `RETIx` returned to the window (1 pass, not forced out).

**The two "after 1 or 2 instructions" windows say nothing about cancelling.** The branch had come before the NIXINT.

## 3. Arm B, VO-J-216: a CT1 event swept over x = -8 to 15
Same for INT1, INT2 and INT3, 4 of 4 runs.

| Window | Reading | Registered outcome | L |
|---|---|---|---|
| NIXINT alone, x -8..-1 and 4..15 | equal to the NOP row | **TAKEN-NORMALLY** | 143-145, 154-156, 165-167 |
| NIXINT alone, x 0..1 | ISR 2 clocks later (10, 11 for 8, 9), branch at +3 for +2 | **TAKEN-NORMALLY (later by 2)** | same |
| NIXINT alone, x 2..3 | entries 8, passes 7, forced out 1; IRET `$017`; ISR 4 clocks later (12, 13) | **REENTERED** | 146-153, 157-164, 168-175 |
| `SETINT #0, NIXINT`, x -8..1 | 0 entries, and 0 in the NOP row | **CANCELLED** (by `SETINT #0` alone) | 176, 187, 198 |
| the same, x 2..3 | 1 entry, D `$0`; NOP row 1 entry, normal | **TAKEN-UNPROTECTED** | 179-186, 190-197, 201-208 |
| the same, x 4..15 | equal to the NOP row; branch before the NIXINT | **TAKEN-NORMALLY** | 176-178 and alike |
| `SETINT #0, NOP, NIXINT`, x -8..3 | 0 entries, and 0 in the NOP row | **CANCELLED** (by `SETINT #0` alone) | 209-217 |
| the same, x 4..15 | equal to the NOP row; branch before the NIXINT | **TAKEN-NORMALLY** | 209-217 |
| `STALLI`, NIXINT alone, `ALLOWI`, all x | equal to the NOP row in class, IRET and clock | **TAKEN-NORMALLY** | 218-226 |

What these do and do not show:
- **x 2..3, REENTERED.** The 8 "entries" are starts of the ISR body, not 8 interrupts. IRET `$017` is the ISR's own first
  instruction. So a second branch came before that instruction ran and overwrote the return address, and each `RETIx`
  went back into the ISR until the forced exit. The first branch is not counted; it is inferred from IRET `$017` and from
  the 4 extra clocks (one branch, EF-153). First counted D `$10C` (executing), last `$100` (idle).
- **x 0..1.** The 2 clocks fit a cancel and a new interrupt from the level CT1 (EF-383). The program registered this as
  "a cancel may show as later by d". It is not a CANCELLED reading.
- **CANCELLED after `SETINT #0` is no evidence for NIXINTx**: the NOP rows read the same. In `SETINT #0, NOP, NIXINT` no x
  tests the NIXINT at all.
- **`STALLI` with CT1 tells nothing** about NIXINTx, as registered before the run. Arm A answers for `STALLI`.

## 4. Arm C, VO-J-220
Entries at the first count and at the end, runs 1 to 4:

| Level | `STALLI` | D before `ALLOWI` | + leg | - leg | Registered outcome | L |
|---|---|---|---|---|---|---|
| INT1 | 0,1 four times | `$0A` | 1,1 | 0,0 | **HELD** (as EF-112) | 232 |
| INT2 | 0,1 four times | `$22` | 1,1 | 0,0 | **HELD** | 237 |
| INT3 | 0,1 four times | `$82` | 1,1 | 0,0 | **HELD** | 242 |

Arm A supports it: in the NOP rows of the 16-NOP `STALLI` window INT2 and INT3 read 0 entries and pending before `ALLOWI`,
then 1 (L114 to L117).

## 5. Scope
**What the evidence carries.** One Rev C board, bare, 200 MHz, one load; main code and ISR in cog RAM; one level at a
time; cogs 1 to 4, one run each.
- `NIXINTx` stopped a pending interrupt when at least one more instruction ran between it and the point of the branch:
  last but one in a `REP`, or before `ALLOWI`.
- When `NIXINTx` was the last instruction before the branch, the ISR still ran, and `GETBRK` showed the level idle in it.
  That holds for `TRGINTx` directly before it, for the end of a `REP`, for `ALLOWI` directly before it, and after
  `SETINTx #0`.
- With CT1 still past its target, that ISR was interrupted by its own level before its first instruction.
- `STALLI` held `TRGINT2` and `TRGINT3` over 16 NOPs, and each branched once after `ALLOWI`.

**Not tested.**
- A second event during an unprotected ISR other than CT1's standing level. In arm A "unprotected" is the `GETBRK` state only.
- A NIXINTx for another level, or in an ISR (the other use the Silicon Doc names); nested levels.
- Hub or LUT code; sources other than `TRGINTx` and CT1; `REP` of other lengths; `SETINTx #0` under `STALLI`.
- `STALLI` longer than 16 NOPs or with `TRGINTx` given before it.
- Which NIXINT of `REP #4,#4` did the cancelling: each pass has its own trigger and its own NIXINT.
- "Last to run before the branch, inside `STALLI`..`ALLOWI`", read literally: the `ALLOWI` and one more instruction always
  follow. The `ALLOWI, NIXINT` window is the nearest case.

## 6. Against the ledger
- No contradiction found. EF-112, EF-153, EF-154, EF-157 and EF-167 are reproduced where they overlap; INT2 and INT3 are new.
- EF-383 (CT1 flag set again while CT is past the target) is needed for the reading of x 0..3 and fits it.
- Served text the result narrows: `architecture/interrupts.yaml:243-246` ("does not branch") has no exception for a
  NIXINTx that is last before the branch. `:177`, `:469` and `:538` tell the reader not to rely on `STALLI` for
  `TRGINT2` and `TRGINT3`; it held them here.

## 7. Anomalies, however small
1. The REENTERED figures are returns, not interrupts (section 3). A claim of "8 interrupts" would be wrong.
2. By-product, not registered: `SETINT1 #0` starting at T or later did not stop the interrupt; starting 1 clock or more
   before T it did (NOP rows, x 1 against 2 at L176, x 3 against 4 at L209; the same for INT2 and INT3).
3. By-product, not registered: after `ALLOWI` one more instruction ran before a held branch (branch at +3 with `ALLOWI`
   at +1, L91 to L117). After a `REP` none did.
4. Raw lines show `before ALLOWI entries 0 D $FFFFFFFF` in windows that never take that reading: "not written", not data.
5. Of the trials classed CANCELLED or TAKEN-NORMALLY, D is printed for run 1 only, and in arm B not at all. Runs 2 to 4
   rest on the program's class, which needs all four to agree. IRET and clocks are checked over the four runs.
6. The INT1, INT2 and INT3 verdicts of NIXINT alone wrap to a `(continued)` line (L269, L271, L273); read with them.
7. L15 `* Hi! from FLASH *` is the board's flash program, before the download. L8 is stamped 2 ms before the session header.

## 8. Summary
| Row | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| VO-J-216 A | 10 windows CANCELLED (2 `REP` last but one, 8 `STALLI`); 4 TAKEN-UNPROTECTED; 2 TAKEN-NORMALLY (branch first) | yes, L249-264 | none |
| VO-J-216 B | as section 3 | yes, L268-282 | none |
| VO-J-220 | HELD, INT1, INT2, INT3 | yes, L283-285 | none |

## 9. NOT CHECKED
The compiled words against the listing; the engine code beyond the paths these readings use; a second load or board.
