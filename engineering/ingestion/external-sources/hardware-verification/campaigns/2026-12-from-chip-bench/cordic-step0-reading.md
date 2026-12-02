# CORDIC result latency: a reading of three held runs (first read)

**Question.** How many clocks after a CORDIC command is handed to the solver is its result available to
`GETQX`/`GETQY`? The documents give two figures: **55** in the prose (`SD:184`, `SD:3315`) and **52** in the overlap
demo (command 00 ticks at clock 2, `SD:3445`; *"result 00 is ready at 54"*, `SD:3466`; the legend, `SD:3441`-`:3442`).
The same section also calls the pipeline *"54 clocks long"* (`SD:3413`).

**Verdict: DOES NOT SETTLE.** The three runs agree on one measured interval, **58 clocks from the end of the `QMUL` to
the end of a stalled `GETQX`**, and every clock between the two is cited. That interval holds two quantities no
ingested document gives in clocks: where the hand-off falls against the `QMUL`'s end, and how the end of a stalled
`GETQX` stands against the clock its result became available. Either document figure fits some placement of those
two; the runs cannot choose between 52 and 55.

## Sources and abbreviations

| Short | Path |
|---|---|
| `CSV` | `engineering/ingestion/sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv`; clocks from the column *"Clock Cycles (8 cogs) - Cog Exec Mode -"* (header `CSV:10`-`:13`) |
| `SD` | `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt` |
| `HM` | `engineering/ingestion/sources/p2-hardware-manual/p2-hardware-manual-text.txt` |
| `LEDGER` | `engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md` |
| `T053` | `campaigns/2026-08-manual-corrections/tests/test-f263-cordic-pipeline-depth.spin2` |
| `T117` | `campaigns/2026-11-kb-contract-gaps/tests/test-contract-gaps-p2-cog-lifecycle.spin2` |
| `T178` | `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-po-bitexact-lut-cordic.spin2` |

(`campaigns/` is `engineering/ingestion/external-sources/hardware-verification/campaigns/`.) All three programs run
in cog execution: `T053:173` (`org`, started by `coginit(NEWCOG, …)` at `T053:169`), `T117:1176` (`org 0`,
`COGEXEC_NEW` at `T117:235`), `T178:2970` (`org 0`, started by `run`, `T178:515`). The `QMUL` source operand is a
register in each (`T053:210`; `k_ones` `T117:1419`; `c_ones` `T178:3456`), so no `AUGS` sits between.

## The frame

- **T**: the clock the `QMUL` ends (the next instruction begins).
- **E**: the clock the timed `GETQX` ends (the `GETCT` after it begins).
- **Premise P1 (`GETCT` stamping).** No document says at which clock inside a `GETCT` the counter is read. Two
  `GETCT`s are taken to read it at the same point of their own execution, so a stamp interval equals the clocks from
  the start of the first `GETCT` to the start of the second. Corroboration: the back-to-back pair measured 2
  (`T117` log `debug_261109-123239.log:131`; `T178` log `debug_261112-134447.log:258`), the `GETCT` count in
  `CSV:284`. Every row below inherits P1; it is a premise of the frame, not a clock in the sum.

## Run 1 — EF-053, the control arm

Sequence (`T053:208`-`:217`): `mov vx,#7` · **`qmul vx,vx`** (`:210`) · `getct t0` (`:211`) · **`getqx rx`** (`:212`) ·
`getct t1` (`:213`) · `sub t1,t0` (`:214`), stored and printed raw (`:215`-`:217`, `:72`). No pair overhead is
subtracted in this program.

Measured: **58** (`LEDGER:710`; the same in each of seven logs, e.g. `campaigns/2026-08-manual-corrections/tests/logs/debug_260813-232222.log:25`, `debug_260814-125458.log:25`).

| Instruction (T → E) | Clocks | Citation | Assumed? |
|---|---|---|---|
| `GETCT t0` (inside the stamp interval) | 2 | `CSV:284` | no |
| `GETQX rx` (remainder of the interval) | 56 | measured 58 less the 2 above | no |

E − T = 58, read directly from the interval, since the first `GETCT` starts at T (P1). The `GETQX`'s own clocks are
56, not 58: the 58 holds the first `GETCT`.

## Run 2 — EF-117, arm M

Sequence (`T117:1289`-`:1290`, `:1297`-`:1299`): **`qmul k_k3,k_ones`** (`:1289`) · `call #k_mread` (`:1290`) ·
`getct k_t0` (`:1297`) · **`getqx k_v`** (`:1298`) · `getct k_t1` (`:1299`). The program prints the interval less the
measured pair (`T117:769`). The second `QMUL` (`:1292`-`:1293`) has the same shape.

Measured: **52** for each pending read, `$34` (`T117` log `:132`, `:134`; `LEDGER:2048`), pair 2 (`log :131`), so
the raw interval is 54.

| Instruction (T → E) | Clocks | Citation | Assumed? |
|---|---|---|---|
| `CALL #k_mread` | 4 | `CSV:427` (`CALL #{\}A`, cog exec) | no |
| `GETCT k_t0` (inside the stamp interval) | 2 | `CSV:284` | no |
| `GETQX k_v` | 52 | measured | no |

E − T = 4 + 2 + 52 = **58**.

## Run 3 — EF-178, arm C sequence case 5 (and case 6)

Case 5 is the table row `1, 0, %00, 2` (`T178:4019`): one `QMUL`, no `WAITX`, two `GETQX` reads; the parameters
arrive as `c_p0` … (`T178:2973`-`:2975`; `R_MODE` 1, `R_P0` 2, `T178:261`-`:262`), so `c_p0` = 1 and `c_p1` = 0. With
two reads the code jumps to slot `cs8` (`T178:3016`-`:3017`, `:3030`-`:3032`).

Sequence (`T178:3033`-`:3059`): `pollqmt` · `mov c_kk,#3` · `rep #2,c_p0` (`:3035`) · **`qmul c_kk,c_ones`**
(`:3036`) · `add c_kk,#2` (`:3037`, last of the one-pass block) · `tjz c_p1,#.nd` (`:3038`, `c_p1` = 0, so it jumps)
· `getct c_tb` (`:3040`) · `jmp c_e` (`:3041`) · **`getqx cr8`** (`:3058`) · `getct ct8` (`:3059`). The first-read
figure is `ct8 − c_tb − pair` (`T178:1358`), so it holds the `JMP` and the `GETQX` (as its print line says,
`T178:1381`).

Measured: **50** (`T178` log `:258`, `:364`; `LEDGER:2811`), pair 2 (`log :258`), so `ct8 − c_tb` = 52. Case 6
(`T178:4020`, same entry) also 50 (`log :264`).

| Instruction (T → E) | Clocks | Citation | Assumed? |
|---|---|---|---|
| end of the one-pass `REP` block after `ADD` | 0 | `SD:755` (REP repeats "without branching delays"; it does not speak of the exit after a single pass) | **yes** |
| `ADD c_kk,#2` | 2 | `CSV:34` | no |
| `TJZ c_p1,#.nd`, jump taken | 4 | `CSV:198` gives "2 or 4" without saying which is the jump; 4 for the jump is read from `SD:286` (a branch flushes the pipeline) and `CSV:341`/`:426` (`JMP`, always taken, 4) | **yes** (which of the two is the taken case) |
| `GETCT c_tb` (inside the stamp interval) | 2 | `CSV:284` | no |
| `JMP c_e` | 4 | `CSV:341` (`JMP D`, cog exec); the same rig's case 14 measured `JMP` + `GETQX` with the result present as 6 (`log :312`, `:364`) = 4 + the `GETQX` minimum 2 (`CSV:282`) | no |
| `GETQX cr8` | 46 | measured 52 less the 2 + 4 above | no |

E − T = 0 + 2 + 4 + 2 + 4 + 46 = **58**, with two marked inferences.

**Supporting, outside the sum.** Cases with 2, 3 and 4 `QMUL`s in the same block read their first result at 42, 34
and 26 (`log :240`, `:300`, `:228`): each extra `QMUL`+`ADD` pass costs 8 clocks before the reads, the cog's
8-clock slot spacing (`SD:3413`), and the first result keeps its place against the first `QMUL`. These rows are not
summed: each extra `QMUL`'s own clocks within `2...9` (`CSV:259`) are not given by the table.

## Per run

| Run | Measured (source) | Cited clocks, T to the `GETQX` | `GETQX` own | E − T | Rows assumed |
|---|---|---|---|---|---|
| EF-053 | 58 raw interval (`LEDGER:710`) | 2 | 56 | 58 | none |
| EF-117 | 52 less-pair (`LEDGER:2048`) | 4 + 2 = 6 | 52 | 58 | none |
| EF-178 | 50 less-pair, holds `JMP` (`LEDGER:2811`) | 0 + 2 + 4 + 2 + 4 = 12 | 46 | 58 | two (`REP` exit, `TJZ` taken) |

What the measured interval contains, in every run: E − T = (H − T) + L + c, where

- **H** is the clock of the hand-off. **Unknown U1.** `CSV:259` gives `QMUL` only as a total, `2...9`; `SD:3315`
  says the cog *"must wait for its hub slot … in order to hand off the command"*, which orders the wait before the
  hand-off but places the hand-off at no clock of the instruction, and does not say whether it can fall after the
  instruction's last clock.
- **L** is the latency asked for.
- **c** is the clocks from the result becoming available to the end of the stalled `GETQX`. **Unknown U2.**
  `CSV:282` gives `GETQX` as `2...58`; `SD:3315` *"will wait for the results, in case they haven't arrived yet"*;
  `HM:655` *"ready to be picked up at any moment"*. None says when a waiting `GETQX` ends against the arrival. If
  available means a `GETQX` begun then takes its minimum 2 clocks, c lies in 0..2; that is itself an inference.

So L = 58 − c − (H − T). With c in 0..2:

- **55** fits only if the hand-off falls 1 to 3 clocks **after** the `QMUL` ends (H − T = 3 − c).
- **52** fits only if it falls 4 to 6 clocks after (H − T = 6 − c).
- If the hand-off falls inside the `QMUL` (H ≤ T), L is at least 56, and neither figure fits.

The demo does not narrow this. Its legend (`SD:3441`-`:3442`) marks the tick with `!` in the running-sum column
but does not say whether that sum is the instruction's end or the hand-off clock. Read as the end, a `GETQX` begun
right after command 00 would end 52 to 54 clocks after the command (ready at 54, `SD:3466`, plus c), against 58
measured after a `QMUL`.

**Agreement worth recording, not a derivation.** E − T = 58 equals the `GETQX` maximum in `CSV:282` (`2...58`): a
`GETQX` placed directly after the `QMUL` would, on these runs, take 58. The table does not say that its maximum is
this case.

## Verdict

**DOES NOT SETTLE.** Not because a summed clock is missing — EF-053 and EF-117 reach 58 with no assumed row — but
because the measured 58 is the sum of an unknown hand-off offset (U1), the latency, and an unknown read-out offset
(U2), and no ingested document gives U1 or U2 in clocks. EF-178 also carries two assumed rows of its own.

**The range left open.** In the frame a cog can observe, a stalled `GETQX` ends **58** clocks after the `QMUL`'s
end (three runs). The clock from which a `GETQX` takes its minimum 2 lies at **56 to 58** clocks after the `QMUL`'s
end if c is 0..2, and at no more than 58 in any case. In hand-off terms, L = 56..58 − (H − T); the documents' 52 and
55 each need a hand-off after the instruction ends.

A run that delays the `GETQX` start by N clocks after the `QMUL` (stamped before and after it) and finds the
smallest N at which the `GETQX` takes 2 pins the observable point (closes U2); N should cover at least 50..60 after
the `QMUL`'s end. No instruction reports the hand-off clock, so U1 is closed only by a document that states where
the hand-off falls, or by stating the figure in the observable frame (clocks after the end of the CORDIC
instruction) rather than after the hand-off.

## Observations for whoever applies this reading

- EF-053's *"stalled 58 clocks, exactly the documented `GETQX` maximum"* (`LEDGER:710`): the 58 is the interval
  from the `GETCT` before the `GETQX` to the `GETCT` after it, with no pair subtracted (`T053:211`-`:214`); by the
  method EF-117 and EF-178 use, the `GETQX` itself took 56. The register texts that call it a `GETQX` *"right after
  the `QMUL`"* omit the `GETCT` between them.
- EF-117's 52 equals the demo's 52 by coincidence of number only: it is the `GETQX`'s own clocks after a `CALL` and
  a `GETCT`, not a latency from a hand-off.
- No hint file and no served KB content was consulted for this reading.
