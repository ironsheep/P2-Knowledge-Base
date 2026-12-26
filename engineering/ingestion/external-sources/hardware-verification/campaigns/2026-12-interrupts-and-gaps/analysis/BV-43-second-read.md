# BV-43 second read (operand-rules: VO-J-221, 224, 225, 226)

Log `campaigns/2026-12-from-chip-bench/bench/logs/headless_261226-112818.log` (L = log file line). Program
`../tests/test-bv-43-operand-rules.spin2` (S = program line). One board, 200 MHz (L23), 2026-12-26. Second reader.

**Independent.** No first reading was opened. **Method.** The whole log was read, then every printed value was judged again
by a scratch script, `/tmp/claude-1000/s/073422578145/scratchpad/sr4346.py`, written from the header's rules and not from
the printed verdicts.

## 0. Log and binary

- Closing line says 440 report lines (L461); L21 to L460 is 440. `=== END ===` is last (L462). No `[CUT]`, no `FAILED`.
- 133 leg and control lines, all held: P 10, I 37, J 37, A 49. That is every one the program prints.
- The bench `.bin` equals `tests/` (`cmp`) and a scratch rebuild (`pnut-ts` 1.55.13 `-d`): 23,875 bytes, SHA-256 `ed35a70e...`.

## 1. Arm P, VO-J-221

**Legs.** + leg, 4 `NOP`s between: BOTH 288 of 288 in each run (L41, L56, L71). - legs, second and first left out: held in
each run (L43-L44, L58-L59, L73-L74). The first-left-out leg reads the FIRST-LOST value, so the rig can see a loss.
Control L75.

**Raw.** All 24 printed trials were worked again from the instruction table: DIRA and OUTA right in 24 of 24. Example L30:
`DRVL` P4 then `DRVH` P5, no `NOP`, DIRA `$30`, OUTA `$20`; a lost first change would read `$20`.

| `NOP`s between | BOTH | FIRST-LOST | OTHER | OUTA off the table |
|---|---|---|---|---|
| 0 | 864 | 0 | 0 | 0 (L76) |
| 1 | 864 | 0 | 0 | 0 (L77) |
| 2 | 864 | 0 | 0 | 0 (L78) |

**Matched outcome: BOTH**, all 36 ordered pairs at all three distances, no exception in 2,592 trials.

**What this rests on.** Only 9 of the 2,592 question trials print DIRA. The rest are the program's class counts. The class is
an equality on the whole of DIRA, and any OTHER or wrong OUTA would have printed its own line; none did.

**Scope.** `DRVL`, `DRVH`, `DRVC`, `FLTL`, `DIRH`, `DIRL` with an immediate pin field, cog execution, P4 to P7, the two
instructions on **different** pins, four pin sets, C 0 and 1. Read 18 clocks or more after the pair.
**Not tested:** an instruction that **reads** DIRA straight after a `DRVx`; `OR DIRA` and other ordinary instructions as
either half; both on the same pin; port B; a register D; `WCZ`; a `SETQ` span; LUT and hub execution; the other `DRVx`/`FLTx`.

**Against the documents.** PM:2245 and PM:2466 say an instruction that "reads or modifies DIRx" must be at least two
instructions after. For the "modifies" half, in the forms above, no loss was seen. The "reads" half is not answered, so the
served note (`drvl.yaml`, `encoding_notes`) is only partly met by this reading.

## 2. Arm I, VO-J-224

**Legs**, per form, run, memory and read: the read one instruction later is STEPPED, a step of 0 leaves the index unchanged,
all held (first L85-L86, last L170-L171). Control L172.

**Raw.** All 54 rows (L82 to L169) give the same figures: next instruction +1, -1, 0 read as S and as D (ALTI-D +512, -512, 0);
one later the same; index at the end the same. No OTHER line.

**Matched outcome: STEPPED**, for `ALTB`, `ALTD`, `ALTS`, `ALTR`, `ALTI` stepping D[8:0] and `ALTI` stepping D[17:9], read as S
and as D, in cog, LUT and hub (L173-L178): 216 of 216 question trials.

**Scope.** The reading instructions were `MOV` (as S) and `WRLUT`, or `ADD` for `ALTR` (as D). Steps of one unit, register S.
**Not tested:** `BITC 0,idx` or any `BITx`/`TESTB`, which is the row's own example, so its result is an inference from
`WRLUT` and `MOV`; `ALTGN` to `ALTSW`; other step sizes; an immediate S under an `AUGS`.

**Consequence.** With a step, the instruction after `ALTB idx` sees the stepped index. This agrees with the caution served in
`altb.yaml` (do not auto-increment there) and gives it a cause.

## 3. Arm J, VO-J-225

**Legs**, in every run and memory: `JMP #$` 0, `JMP #$+4` 4, `JMP #$-2` -2, `NOP` 1 (first L181-L188). Control L325.

**Raw.** 108 of 108 landings derived again from the counters agree with the print. The three runs are identical.

| D | #0 | #1 | #2 | reg -2 | reg -1 | reg 0 | reg 1 | reg 2 |
|---|---|---|---|---|---|---|---|---|
| landing, cog, LUT and hub alike | 1 | 2 | 3 | -1 | 0 | 1 | 2 | 3 |

Run 1: cog L189-L196, LUT L205-L212, hub L221-L228. Register -1 loops on itself: no counter, way out taken, IRET1 at row long
6 (L193). Register -2 lands on the long before: 3,319 passes in cog and LUT, 1,244 in hub (L192, L208, L224).

**Matched outcome: FROM-NEXT**, immediate and register D, the same in cog, LUT and hub (L326-L329): 72 of 72.
D = 0 goes on to the next instruction; D = -1 is a jump to itself.

**Scope.** D of -2 to 2, a long-aligned hub row. **Not tested:** immediates of 3 to 511, larger D, a hub row off a long
boundary, `JMPREL` with a condition or under `SKIP`. D counts instructions in hub as well.

## 4. Arm A, VO-J-226

Value `$5A3C_96C7`, altered address `$023`. **Legs:** ALTx after the AUG, APPLIES, 24 of 24; no ALTx, value whole, 24 of 24
(first L333-L336). Control L452. The classes were derived again for all 72 trials and agree.

| Form, as written before a `##` | Read | Matched outcome (cog and hub alike, 3 of 3) | Lines, run 1 |
|---|---|---|---|
| `ALTD`, `MOV 0-0,##v` | r0 `$588C_96C7`, `$023` untouched | **VALUE-CHANGED** | L332, L337 |
| `ALTS`, `MOV 0-0,##v` | r0 `$5A3C_46C7`, `$023` untouched | **VALUE-CHANGED** | L342, L347 |
| `ALTR`, `MOV 0-0,##v` | r0 `$5A3C_96C7`, `$023` untouched | **USED-UP** | L352, L357 |
| `ALTD`, `WRLUT ##v,#n` | LUT `$588C_96C7` | **VALUE-CHANGED** | L362, L367 |

Verdict lines L453-L460. APPLIES was never read for the source order asked about.

**Reading.** In the three VALUE-CHANGED forms the value is exactly the one with `$023` in the field the `AUGS` or `AUGD` carries
in that place ([26:18] for `ALTD`, [17:9] for `ALTS`), and the instruction itself acted on its own field. So the write goes to
the wrong place **and** the value is wrong. With `ALTR` only the place is wrong. That the ALTx acted on the inserted
instruction is an inference from the values; it fits all four forms.

**Scope.** ALTx with an immediate `#$020` and no step; cog and hub. **Not tested:** LUT execution; `ALTB`, `ALTI`, `ALTGN` to
`ALTSW`; an ALTx with a register S here; an instruction with both `##D` and `##S`; other values.

## 5. Accepted entries

| Entry | Bearing | |
|---|---|---|
| EF-066 | the other order (AUG, ALTx, target) alters the target and keeps the augment | agrees (the + leg); arm A is the order it does not have |
| EF-066 | the stepped index read after the pair | agrees; arm I adds the next instruction |
| EF-131 | `ALTS` alters an immediate S | agrees (+ leg, r0 `$5A3C_9623`) |
| EF-156 | no interrupt between ALTx and its target | no bearing on the values |
| EF-154, EF-285 | the CT1 way out | worked in cog, LUT and hub |
| EF-247, EF-275, EF-363 | time a `GETCT` or a pin read after one `DRVx` | different question |

No contradiction found.

## 6. Anomalies and small points

1. The ALTI-D rows print `index $5A58_3010`, the value loaded for the first trial only. The other trials load another altered
   address in [17:9] by construction (S:967). The figures are differences from each trial's own load.
2. In arm I the indexes themselves are not printed, only differences.
3. `JMP #$-2` in hub counts 830 and 829 with IRET1 at row long 5; in cog 2,489 and 2,489 at row long 4 (L217, L185). That is
   where the interrupt fell in the loop, inside the rule of "within 1".
4. The three runs are one load on one board and are identical, so they show stability and add no coverage.
5. The flash image's banner before the load (L13-L17) is not this program's.

## 7. Summary

| Row | Matched outcome | Printed verdict reproduced |
|---|---|---|
| VO-J-221 | BOTH, 36 pairs, 0, 1 and 2 `NOP`s between | yes |
| VO-J-224 | STEPPED, six forms, S and D, three memories | yes |
| VO-J-225 | FROM-NEXT, immediate and register, three memories | yes |
| VO-J-226 | VALUE-CHANGED (`ALTD`, `ALTS`, `ALTD` with `##D`); USED-UP (`ALTR`) | yes |

## 8. Not checked

The interpreter's bytecode; the machine code against the listing (the rig review did that); the DIRA of the arm P trials that
print no line; whether the program's class code was right for them beyond reading it.
