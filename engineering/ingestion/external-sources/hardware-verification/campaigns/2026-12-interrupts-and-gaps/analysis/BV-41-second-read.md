# BV-41 second read (AUTHORITATIVE-SOURCES §1.5.3)

Rows VO-J-217 (G-069) and VO-J-218. Log
`campaigns/2026-12-from-chip-bench/bench/logs/headless_261226-112759.log` (L = log file line), program
`tests/test-bv-41-interrupt-return.spin2` (S = program line). One board, one load, 200 MHz, 2026-12-26. Second reader.

**Order kept.** No other file in `analysis/` was opened. There is no comparison with a first reading here.
**Method.** `/tmp/claude-1000/s/073422578145/scratchpad/bv4041.py`: line count; every map expanded to its cells and
classed again; the raw records' clocks checked; the maps outside the asked ranges compared with "the first instruction
boundary 4 clocks or more after the target" (EF-154).
**Clocks.** V = the first clock on which a POLL reads the flag. d = `RETI1`'s start less V. x = `SETINT1`'s start less V.
y = CT1 target less the `WAITX`'s start.

## 0. Log integrity
- Report lines L21 to L126 = 106; the closing line (L127) says 106. `=== END ===` at L128. No line cut, none lost.
- The source read here compiles (`pnut-ts -d`) to the `.bin` in `tests/` and in `bench/build/`: md5
  `9a9728fa1e451fa2e0d1b5ffa8552f27`, three times the same, and the build named in the rig review's closing note.
- 20 rows, 1,047 places a run, 4,188 trials. No cell differs between the 4 runs. No cell reads `?`, L, M, T, D, `!`, X, H or `-`.

## 1. Legs and controls
| Leg or control | Raw | Held |
|---|---|---|
| CAL, both sources: one knee, 128 of 128 cells | 0 at x -16..-1, 1 at 0..15 | yes, L31, L34, L94, L108 |
| Knee near its nominal place, for (c) and (d) | 0 clocks off | yes, L95, L109 |
| CT1 is a level | POLL read 1: 64, set again 64 | yes, L96 |
| XFI is not a level | POLL read 1: 64, set again 0; read 0: 64, set later 64 | yes, L110 |
| - leg, no event | 0 in 8 places, both | yes, L37, L40 |
| - leg, source cleared by the ISR | 1 in 8 places, both | yes, L43, L46 |
| + leg (b), events set ahead | 4 entries for 4 events, both; ISRs 146 clocks apart in the raw line | yes, L49-L53 |
| CT1 latency (EF-154) | 8..9 | yes, L42, L48, L100 |
| + leg, event still to come, LATE d -24..-6, NAMED x -24..-6 | a number in every cell | yes, L62, L65, L69, L72 |
| + leg TRG, `WAITX` #20, #200 | p = 1 in 8 trials; ISR `GETCT` 4 clocks after the wait | yes, L76, L79 |
| - leg WOFF, #20, #200 | 0 at every y; row 410 and 590 clocks | yes, L82-L86 |

The liveness event interrupted once in every raw record, and no cell reads D.

## 2. VO-J-217
Cells = places x 4 runs.

| Arm | CT1 | XFI | L |
|---|---|---|---|
| (a) flag left set at `RETI1` | **REENTERS after 1**, 32 cells, equal at all 8 entries | **WAITS**, 32 cells | 55, 58 |
| (c) next event before `RETI1`, d >= 0 | **REENTERS after 1**, d 0..44, 180 cells | **WAITS**, d 0..43, 176 cells | 62, 65 |
| (c) `ADDCT1` names a target already passed | **REENTERS after 1**, d 47..60, 56 cells | no such form | 62 |
| (d) `SETINT1` names a flag already set | **REENTERS after 2**, x 0..60, 244 cells | **WAITS**, x 0..60, 244 cells | 69, 72 |

- **CT1 (a), raw** (L56): IRET1 index 7, 8, 9 ... 14 and markers 7 to 14, so one more instruction each time. ISR starts are
  90 clocks apart: 80 to `RETI1`, 4 for it, 2 for one `ADD`, 4 for the branch.
- **CT1 (d), raw** (L70): `SETINT1` at T0 + 30, IRET1 index 15 against `SETINT1`'s 12, so two `ADD`s ran; ISR at T0 + 40.
  "REENTERS" is the registered name; it is the first entry, not a second one.
- **XFI, raw** (L59, L67, L74): one entry in (a) and (c), none in (d); the flag is still set at the window's end (`$180D`,
  `$180C`, bit 11), more than 4,000 clocks later.

**All seven verdicts match what I get from the maps.** Nothing falls under CLEARED or OTHER.

## 3. VO-J-218
| Wait | y | p | Cells | Registered outcome | L |
|---|---|---|---|---|---|
| `WAITX` #20 | -1..18 | 2 | 80 | **ONE-LATER** | 88 |
| `WAITX` #200 | -1..198 | 2 | 800 | **ONE-LATER** | 91 |

- **Raw.** #20 at y 10 (L89): IRET1 index 15, 13 markers, ISR at T0 + 60; the wait ended at T0 + 54. #200 at y 100
  (L92): 15, 13, T0 + 240; ended at T0 + 234. The + leg's figures are 14, 12, T0 + 58 and T0 + 238 (L77, L80).
- **The wait was not cut short.** Row lengths 468 - 4 and 648 - 4 less the ISR's 54 are 410 and 590, the - leg's.
- **It is a property of the wait, not of the latency.** The ordinary rule (EF-154) gives every place of both WON maps except
  exactly y -1..18 and y -1..198, where p is one higher than the rule.
- **Lower edge.** At y -3 and -2 the event is there by the wait's start, and p = 1, as for the `TRGINT1` before it.

## 4. Scope
**What the evidence carries.** One Rev C board, bare, 200 MHz, one load; INT1 only; ISR and main code in cog RAM; 2-clock
`ADD`s at the entry; cogs 1, 2, 3 and 6.
- CT1, whose flag is set again while CT is past the target: with the target passed at `RETI1`, one instruction of the
  main code ran and the ISR was entered again, for each of 7 returns in a row.
- XFI, whose flag is set once: with the flag still set at `RETI1` or already set at `SETINT1`, no entry came in the window.
- CT1 passing its target during a `WAITX` of 20 or 200: one instruction after the `WAITX` ran before the branch.

**Limits a claim must keep.**
- **WAITS says "until a new event" only for a new event after the flag was cleared.** The liveness step does `ADDCT1` and
  `POLLXFI` before its event (S:1415-1422). Whether a new event interrupts while the old flag is still set was not run.
- The `ADDCT1` target was 1 to 14 clocks in the past when the `ADDCT1` started (d - 46). A target further back was not run.
- In (c) CT1 overran once a trial, by at most 60 clocks. The repeat of the loop is shown by (a) only, 8 entries, then the forced exit.
- A level and a flag set once are represented by one source each. A rule for "level sources" or "edge sources" would be
  an inference. For CT1, "still set" and "set again" are not told apart.
- (d) covers flags set up to 60 clocks before `SETINT1`.
- Not run: INT2, INT3; hub or LUT; `RESI1`; longer instructions at the entry; other `WAITX` lengths, other `WAITxxx`;
  other sources during a wait.

## 5. Against the ledger
- No contradiction found. EF-154, EF-158 (now also at #20), EF-280, EF-284 and EF-383 are reproduced where they overlap.
- EF-125 (ATN flag left set, one entry) and EF-155 (the ATN flag stays set after the branch) go the same way as XFI here.
- EF-285 (one instruction runs after `WAITINT`) is the same shape as ONE-LATER.
- EF-158's open item is answered: the held observation, h 6 against 4 (`campaigns/2026-11-evidence-trust/RESULTS.md:217`),
  is reproduced at both lengths: 60 - 54 and 240 - 234 against 58 - 54 and 238 - 234.
- Served text the result touches: `architecture/interrupts.yaml:521` ("taken when the holding condition ends") is one
  instruction short for a CT1 event during a `WAITX`. The practice `same_level_events_ignored` ("misses that event")
  fits XFI; with CT1 the ISR is entered again after one instruction.

## 6. Anomalies, however small
1. **XFI is already lost before d = 0 and x = 0.** At d -2 and -1 (L65) and x -2 and -1 (L72) the cells read W, 8 cells
   each: an event whose flag a POLL reads 1 or 2 clocks after the instruction's start gives no entry. At -4 and -3 it does.
   These places lie outside the registered ranges and change no verdict. A claim "from `RETI1`'s start on" would be
   2 clocks off.
2. CT1 reads the same number on both sides of zero: n = 1 at d -4..60, n = 2 at x -4..60. The maps show no edge at 0. The
   cells d 45 and 46 (inside the `ADDCT1`) also read 1.
3. p = 2 also at y 19, 20 and 199, 200, outside the asked range. There the ordinary latency gives 2.
4. The program's `WAITX` takes its count from a register (`waitx m_w`, S:1522). The rows and verdicts write `#20`, `#200`.
5. The flags word also shows bits 2 and 3 (CT2, CT3) in every record and bit 12 (streamer rollover) in the XFI rows. The
   program uses CT2 and the streamer, sets no CT3 target, and judges bits 1 and 11 only.
6. For CT1 (a) the flag reads clear at the window's end (`$000D`, L56) because the forced exit on entry 8 clears it.
7. One raw record a row is printed, from run 1. Runs 2 to 4 are seen through the maps, where every run agrees.
8. L15 `* Hi! from FLASH *` is the board's flash program, before the download. L8 is stamped 1 ms before the session header.

## 7. Summary
| Row | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| VO-J-217 CT1 | (a) REENTERS after 1; (c) after 1, both readings; (d) after 2 | yes, L103-L106 | none |
| VO-J-217 XFI | (a), (c), (d) WAITS | yes, L116-L118 | none |
| VO-J-218 | ONE-LATER, #20 and #200 | yes, L122, L126 | none |

## 8. NOT CHECKED
The compiled words against the listing; the engine code beyond the paths these readings use; a second load or board.
