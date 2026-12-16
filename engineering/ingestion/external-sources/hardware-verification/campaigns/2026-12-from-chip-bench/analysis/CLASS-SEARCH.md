# From-Chip bench (2026-12): served-line class search of the campaign's EFs

Working record for «#542», 2026-12-16. `FILING-PLAN.md` §4 class-searched only the EFs behind F-742…F-749 and the
updated entries; "the other ~100 new EFs have no class search yet". This record closes that: every accepted entry
of the campaign (EF-252…EF-382) is read against what the Knowledge Base serves (`deliverables/ai/P2/`), three ways
(by the entry's served files, by mnemonic/mode/register, by the subject's words; sprint-plan overlay).

**Method.** Read-only survey agents (`task-survey`), one batch at a time; each returned per-entry searches and
verdicts (CONTRADICTS, ANSWERS-SILENCE, OVERSTATES, AGREES, BENCH-OWED, STALE CITATION). The arbiter re-opened every
served line and entry behind a CONTRADICTS, ANSWERS-SILENCE, OVERSTATES or BENCH-OWED claim before ruling below. A
second agent samples the batches afterwards (dispatch contract: a sweep is not done until one sample read).

| Batch | Entries | Status |
|---|---|---|
| 1 | EF-261…EF-300 | returned 2026-12-16, verified |
| 2 | EF-301…EF-340 | returned 2026-12-16, verified |
| 3 | EF-341…EF-382 | returned 2026-12-16, verified |
| 4 | EF-252…EF-260 (Group B, filed before the main batch; also never class-searched) | returned 2026-12-16, verified |

## Batch 1 (EF-261…EF-300)

Covered by an existing F-entry with its class search: EF-262 (F-701), EF-269 (F-664), EF-270…EF-275 (F-702),
EF-277, EF-278 (F-746), EF-280 (F-736), EF-281 (F-738), EF-293 (F-740). Searched: the other 27.

**To file (new F-entries):**

| EF | Class | Served lines (re-opened) | Ruling |
|---|---|---|---|
| EF-297 | CONTRADICTS | `language/pasm2/coginit.yaml:14-15` ("WC … success (0) or fail (1)"), `:17` ("C: Set if no cog available (failure), cleared on success") | An explicit odd cog 3 started its program with C = 1 while cogs 2, 4, 6 ran (C = 0 when none ran); C = 1 is not "not started" for the explicit form. Which condition sets C is not separated (the entry). Scope the C rule to the new-cog forms; add the explicit reading. |
| EF-298 | ANSWERS-SILENCE | `language/pasm2/cogid.yaml:5` (Dest[3:0] or Dest[2:0]); `language/pasm2/locknew.yaml:13-15`, `architecture/locks.yaml:148-152` (D after a failure unstated) | `COGID n WC`, n = 8..15, read C = 0 with cogs 0, 1 running: no alias, the Dest[3:0] reading. A failing `LOCKNEW` (15 of 16 taken) set C = 1 and wrote D = `$F`, which is also the held lock 15's number (debugger) and COGINIT's failure value (not separated). |
| EF-283 | ANSWERS-SILENCE | `architecture/cog_state.yaml:112` (`across_skipped_instruction`, SKIP only) | Under SKIPF an `ALTR` applies to the next executed instruction (CARRIES-ON); pattern `%010`, ALTR only. |
| EF-287 | ANSWERS-SILENCE, narrowed by the arbiter | `architecture/cog_state.yaml:198` (`free_cog`: "the state of the other twelve flags"); `architecture/event_system.yaml:77-78`, `:89`, `:94`, `:99` (CT1..CT3), `:104`, `:109`, `:114`, `:119` (SE1..SE4) `cleared_on_cog_start: "Not documented"` | Only the never-used cog's reading answers the cog-start question: CT1..CT3 set, SE1..SE4 clear at its first instruction. Cog 0's post-load reading is not served: the entry cannot say whether the boot ROM, the Spin2 start-up or the debugger left it. |
| EF-288 | ANSWERS-SILENCE | `architecture/cog_state.yaml:196-198` (what a cog start clears) | A `SETSE1` setting survived the cog stopping itself and an explicit `COGINIT` restart; the flag was clear on entry (3 of 3, one cog, SETSE1 only). |
| EF-268 | OVERSTATES | `architecture/streamer/pin-capture.yaml:147` (`base_reads`: P32..P46, P32/P36/P40/P44); `architecture/streamer/pin-selection.yaml:114`, `:212` (sources: EF-105, P32..P46) | EF-105's capture clause was taken on pins this board does not break out (P0–P31 only) and is re-filed as EF-268 on bases P16..P31. Restate the bases measured, cite EF-268. Separate from F-703 (EF-228's lanes). |
| EF-299 | scope note | `architecture/locks.yaml:134`, `:184`, `:193`, `:321`; `language/pasm2/lockrel.yaml:6`, `:27`; `multi_cog_synchronization.yaml:39` ("C := 1 if the lock is currently taken") | The holder's own `LOCKREL D WC` read C = 0, D = its id; another cog's while held read C = 1, D = the holder's id. Add the two cases; the mechanism is not isolated (the entry). |

**Citation re-grounding (one F-entry; the served wording stands):** EF-013 → EF-263 at
`smart-pin-00110-nco-frequency.yaml:32`, `:171`; EF-015 → EF-265 at `smart-pin-10010-time-x-a-events.yaml:101`;
EF-011 (its test60..63 part) → EF-261 at `language/pasm2/wypin.yaml:73`, `architecture/smart_pins.yaml:105`,
`smart-pin-00100-pulse-cycle-output.yaml:170`, `smart-pin-00110-nco-frequency.yaml:172`; EF-105 (capture clause) →
EF-268 at `pin-capture.yaml:103`, `:135`, `:151`, `:188`. To check against F-664, F-701, F-702 and F-703 before filing.

**Not filed (arbiter rulings):**
- EF-292 (`GETCT WC`): not a contradiction of `language/pasm2/getct.yaml:17`. The entry measures the (GETCT, GETCT WC)
  pair as read and does not separate an offset from the two instructions' 2-clock spacing; the served order (WC
  first) was not run.
- EF-279 → EF-253 (`pin-drive-configuration.yaml:185`, `:269`, "a per-pin current or impedance figure beyond these
  eight rungs"): EF-253 measures the DAC modes against a nominal 1.5 kohm drive, inside the documented rungs; it does
  not answer "beyond". EF-279 → EF-258 (hysteresis at `io_pin_timing.yaml:208-212`) is batch 4's.
- EF-293's remainder (GETQY, other CORDIC commands, `cordic.yaml:117` "2...58"): a documented figure (the
  instruction table) confirmed for `QMUL`; not bench-owed.
- EF-300 ("fair turn", `locktry.yaml:22-23`, `locks.yaml:39`, `:113`, `:197`), EF-284 (WAITCT1, WAITCT3): documented
  rules, one case run, no source conflict; not bench-owed. EF-267 (32-pin capture rate): no code depends on it.

**Bench-owed (→ VO rows):** EF-297's explicit even cog with other cogs running; EF-298's failing `LOCKNEW` with no
debugger lock held; EF-283's `ALTD`/`ALTS`/`ALTI` under SKIPF.

## Batch 2 (EF-301…EF-340)

Covered: EF-330 (F-737). Cited with served lines but no recorded command, so searched: EF-304, EF-305 (F-745),
EF-337 (F-743), EF-339 (F-744). Searched: the other 35. Agent deviation: several (b)/(c) greps were scoped to
`architecture/` and `language/pasm2/`; `language/spin2/` and `guides/` were not searched for EF-302…EF-318 (the
sample read covers it).

**To file or update:**

| EF | Class | Served lines (re-opened) | Ruling |
|---|---|---|---|
| EF-304 | OVERSTATES | `architecture/xbyte_engine.yaml:326` ("PB the hub address of the next bytecode"), `:335` ("GETPTR PB: get the next bytecode address") | Same claim as F-745's lines; after an RDFAST block wrap GETPTR keeps counting linearly. **Update F-745 in place** to add the two lines (XBYTE with a block count was not run: scope note only). |
| EF-337 | CONTRADICTS | `language/spin2/methods/wxpin.yaml:147` ("Z is set to zero during reset") | The F-743 claim on a third page. **Update F-743 in place.** The "phase written during reset is kept" clauses are F-707's (EF-232), which already lists `:147`; EF-337's PRESET row corroborates. |
| EF-333 | ANSWERS-SILENCE | `architecture/smart-pins/smart-pin-00101-transition-output.yaml:46` ("the time from the write to that first base period boundary is not documented") | A `WYPIN` starts the train at the first grid point after it, 1 to X clocks later (X = 3, 4, 5, 7, 12; Y = 1); the grid runs from one clock after DIRH. The lead's frame against DRVH's is not measured (the entry). |
| EF-338 | ANSWERS-SILENCE | `architecture/smart-pins/smart-pin-00101-transition-output.yaml:35` (`z_register`: "Not documented") | RDPIN/RQPIN read Z = `$0000_0001`, C = 0 after a Y = 3 train, a Y = 4 train and with no train (X = 4, three runs); RQPIN leaves IN set, RDPIN clears it. Z during a train and other counts not tested. |
| EF-319 | ANSWERS-SILENCE, partial | `architecture/p2-architecture-mental-model.yaml:111` ("Not documented: whether a word or long that crosses a hub long boundary is one atomic operation") | No mixed read for crossing writes by an unloaded writer; a split of 9 or more clocks excluded; 1 to 8 clocks not. The line stays true; add the measured bound. |

**Not filed (arbiter rulings):**
- EF-305 and `language/pasm2/rdfast.yaml:58`: AGREES. `:59` makes a long-aligned start a requirement of wrapping,
  so an offset start is outside the served claim.
- EF-332, EF-335 (IN rises 5 clocks before the pad edge; `smart-pin-00100-pulse-cycle-output.yaml:38`,
  `smart-pin-00101-transition-output.yaml:37`): not filed as OVERSTATES. The entries call the flag path
  uncalibrated against the read path. Bench-owed instead (below).
- EF-339: F-744 covers the sawtooth line; the triangle page (`smart-pin-01000-pwm-triangle.yaml:78-79`) was not run.

**Bench-owed (→ VO rows):** EF-332/EF-335, the IN flag against the pad edge with a calibrated read path (code that
reconfigures a pin on IN may cut its last edge; `smart-pin-00100-pulse-cycle-output.yaml:71`,
`smart-pin-00101-transition-output.yaml:53-54`, `:102-103`); EF-319, a crossing write split 1 to 8 clocks and a loaded
writer (with VO-J-063, still open); EF-308, the SE1 event after a block write ending at LUT `$1FF` against a single
access (`language/pasm2/setse1.yaml:23`); EF-339, when in the frame the Y = 0 highs fall, and the triangle case.

## Batch 3 (EF-341…EF-382)

Covered: EF-382 (F-702; EF-227, which it supersedes, is cited nowhere in the served YAML). Cited by F-742, F-747,
F-748 or F-749 without a recorded command, so searched: EF-355, EF-359, EF-380, EF-381. Searched: the other 37,
over all of `deliverables/ai/P2/`.

**To file or update:**

| EF | Class | Served lines (re-opened) | Ruling |
|---|---|---|---|
| EF-345 | OVERSTATES | `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml:35` (`function: "32-bit phase accumulator"`), with `architecture/smart_pins.yaml:460-461` (usage "Result/accumulator", read via RDPIN/RQPIN) | `RQPIN` on NCO frequency (X 1, Y `$0100_1234`) returned 256·Y, held between IN rises, then 512·Y, and the same after DIRL: not the running accumulator. The reset clause ("Z[15:0] set to zero", `:45`, `smart_pins.yaml:475`) concerns the accumulator, which the entry did not read: not contradicted. |
| EF-351 | OVERSTATES | `language/spin2/methods/pinclear.yaml:31-32` ("Clears all smart pin configuration") and the lines F-701 lists | A Y[0] written in reset in `%01110` survived DIRL and `WRPIN #0` plus a mode rewrite; another mode in between cleared it. **Update F-701 in place** (second datum; other modes and Y bits not tested). |
| EF-352 | ANSWERS-SILENCE (omission) | `language/pasm2/rdpin.yaml:21`, `language/pasm2/rqpin.yaml:12` (one pin, S[5:0]) | `RDPIN` over a two-pin span (ADDPINS 1) acknowledged both pins and returned the first pin's long, C = its bit 31; `RQPIN` over the span acknowledged neither. Two long repositories only. |
| EF-354 | ANSWERS-SILENCE (omission) | `architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml:22-26`, `:40` (the single-stage buffer) | A `WYPIN` into a buffer already holding a waiting word replaces it (`$55`, `$33`, `$0F` sent `$55`, `$0F`). One bit period, one word set. |
| EF-258, EF-259, EF-360 | ANSWERS-SILENCE | `architecture/io_pin_timing.yaml:207-212` ("hysteresis in millivolts … the hysteresis they produce is not documented") | Measured in DAC codes of a 990-ohm DAC, not millivolts: 75 codes on the pin's own Schmitt (EF-258) and on the Adj route (EF-360). One F-entry for the three; "millivolts" stays unmeasured. Batch 4 re-reads EF-258/259. |
| EF-365, EF-366 | ANSWERS-SILENCE (ambiguity) | `architecture/smart_pins.yaml:370` ("OTHER = even pin's NOT output state"), `:422`, `:424`, `:569`; the symbols page `:333` | For a plain even pin OTHER is NOT of the OUT bit, before `P_INVERT_OUTPUT` (TT `%10`); for an even pin in transition mode it follows the smart output, not OUT. TT `%11` not tested. |
| EF-368 | ANSWERS-SILENCE (omission) | `architecture/smart_pins.yaml:471`, `smart-pin-00010-dac-16bit-pseudo-random-dither.yaml:56` (reset rows give IN and Y, not Z) | First ruled an F-697 datum at `:415`; at filing F-697 was found to fill `:415` already (EF-219), and EF-368's subject is Z after DIRL, not OUT and TT. **Filed as F-771.** |
| EF-374 | ANSWERS-SILENCE (omission) | `language/pasm2/getptr.yaml:20` (read stream only) | In a WRFAST capture GETPTR less the buffer address read m + 1 at read m (8 pins, one sample per 128 clocks). |
| EF-375 | OVERSTATES | `language/pasm2/xinit.yaml:74` (XFI "set whenever the streamer runs out of commands"), `language/pasm2/waitxfi.yaml:20`, `language/pasm2/pollxfi.yaml:11` | `XINIT` with count 0 on an idle streamer raised no XFI within about 2,000 clocks; the count-1 forms did. A `WAITXFI` there would not return. F-686 is the XMT twin; its search did not reach the XFI pages. |
| EF-377, EF-378 | ANSWERS-SILENCE (omission) | `language/pasm2/setscp.yaml:12-14`, `language/pasm2/getscp.yaml:12` | A block switch reaches GETSCP in (2, 4] clocks; with D[6] = 0 GETSCP keeps returning the previous block's bytes, not zero. |
| EF-381 | ANSWERS-SILENCE | `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:212` ("Not documented: the C flag of RDPIN in this mode") | **Update F-749 in place**: it names `smart_pins.yaml:463` only, not the mode's own page. The external-clock page (`smart-pin-11001…:171`) is untested and stays. |
| EF-355 | correction to F-742 | F-742 lists `p2an003-dac-analog-signal-generation.yaml:131` as "Unaffected (filtering mode)" | EF-355's not-tested list names SINC2 filtering and SINC3 above 512. **Update F-742 in place**: "not tested", not "unaffected"; the wrap in filtering mode is bench-owed. |

**Not filed (arbiter rulings):**
- EF-344 (`language/pasm2/wrpin.yaml:23-25`, `architecture/smart_pins.yaml:37`, "a WRPIN while DIR is high … gives
  unpredictable behavior"): the documents' warning. Three same-mode words on one NCO frequency pin changing nothing
  give no rule to state in its place.
- EF-359 and F-747: the survey asked to correct "1,586" in F-747. First ruled "F-747 does not contain it"; that was
  wrong (the check's output was cut before the figure). F-747 line 232 read "GIO pooled 1,250..1,586" where the
  ledger records 1,250..1,577: **corrected in place** at filing.

**Bench-owed (→ VO rows):** EF-353/EF-380, the busy flag read under 20 clocks after the WYPIN (the served "polled
starting three clocks after the WYPIN", `smart-pin-11110…:44`, `smart-pin-11111…:244`); EF-355, the raw-mode wrap
in SINC2 filtering and SINC3 above 512 (`p2an003…:131`, `smart-pin-11000…:214`, `smart_pins.yaml:561`); EF-342, an
acknowledge by a `WRPIN` with a NOP gap (the served `WRPIN / NOP / TESTP` example, `language/pasm2/wrpin.yaml:12-18`).

## Batch 4 (EF-252…EF-260)

None was cited in the register; all nine searched over all of `deliverables/ai/P2/`. No served line cites any of
them. One served line answered: `architecture/io_pin_timing.yaml:207-212` (hysteresis), by EF-258, already ruled above
with EF-259 and EF-360 (one F-entry, in DAC codes and fraction of VIO nominal; millivolts stay unmeasured). EF-259's
level comparators agree with `smart-pin-01010-pwm-smps.yaml:49-50` and the symbols lines; no served line gives a trip
point to correct. EF-252 (where a DAC pin's own ADC samples), EF-254 (full scale), EF-255 (null against gain), EF-256
(ADC input load) and EF-257 (rail recovery) meet no served claim and no "Not documented" line; EF-255 does not answer
`p2an001…:100` ("the pin-to-pin spread is unknown"; that is EF-359, F-747). EF-260 repeats EF-252…EF-257 and is cited
nowhere. No contradiction, no overstatement, nothing bench-owed.

## Second-reader sample (12 entries, blind to the rulings above)

Sample: EF-256, EF-290, EF-296, EF-302, EF-307, EF-309, EF-313, EF-322, EF-341, EF-350, EF-369, EF-375; weighted to
entries the first readers found nothing in, and to batch 2's unsearched `language/spin2/` and `guides/`. The second
reader agreed on 9 of the 12. Where they differ:

| EF | First reader | Second reader | Ruling |
|---|---|---|---|
| EF-307 | nothing (rdlong.yaml:13 silent on blocks) | ANSWERS-SILENCE, partial: `language/pasm2/concepts/setq_block_ops.yaml:208` ("Not documented: how those ranges apply to a block transfer") | **A first-reader miss; file it.** The entry: a misaligned 12-long block takes the crossing +1 once, not once per long (all 8 hub phases, 3 × 3 loads). It answers the block half of `:208` for the +1 only; the first-long clocks stay not documented (the entry's absolute clocks are program-measured and rotate with hub phase). |
| EF-375 | OVERSTATES (`xinit.yaml:74`, `waitxfi.yaml:20`, `pollxfi.yaml:11`) | none: "runs out of commands" is not claimed to cover a count-0 stop | **File as ANSWERS-SILENCE (omission), not OVERSTATES.** The served rule (Parallax's wording, `pollxfi.yaml:10-13`) does not say whether a count-0 `XINIT` raises XFI; XINIT clears XFI and, on an idle streamer, count 0 did not raise it (within about 2,000 clocks). A `WAITXFI` after `XSTOP` there would not return; the omission is what a reader needs. |
| EF-313 | AGREES (`ret.yaml:12` "4 / 13...20") | QUESTION: WRLONG's return adds 12, below the served "minimum of 13" (`cog_hub_execution.yaml:73`) | **No contradiction.** The add is the program-measured increase over the plain access, and the entry says whether the return overlaps the access's slice wait is not resolved; it is not the return's own clocks. Not bench-owed: the 13-clock minimum is Parallax's figure, not touched by an unresolved overlap. |
| EF-302 | nothing | OVERSTATES, weak (`rdlong.yaml:10` "9...16", unqualified for a pulling streamer) | **Not filed.** `hub.yaml:156` already says random access yields to the FIFO; the entry's clocks are program-measured (its idle set sits 2 above 9..16, unexplained). |
| EF-322, EF-350 | nothing | BENCH-OWED on the entry's own premise (end-stamp order = hub order; X = 0 lowered-then-re-raised) | **Not bench-owed.** The served lines (`hub.yaml:102`, `p2an006…:100` "the last writer wins"; `akpin.yaml:5-6`) state documented rules the entries do not dispute. |

**What the miss shows.** EF-307's line is a "Not documented" line on a concept page that the entry's `*KB:*` line
named but the first reader did not open to its `limitations:`. The forward search (entry → served lines) can miss a
served silence; the reverse direction (each served silence → the campaign's entries) closes that class. It runs next
over all 537 served "Not documented" lines (`grep -rn -i "not documented" deliverables/ai/P2 --include=*.yaml`).

## Reverse sweep (537 served silences → the 131 entries)

A third reader, blind to this record, walked all 537 lines against the entries' headings and opened the entry and the
served line for every candidate: 7 ANSWERS rows, 8 PARTLY, 20 NO. Against the rulings above:

- **Already ruled or already in the register:** the SETQ-separation lines on the WRPIN, WXPIN, WYPIN and AKPIN pages
  (F-664, whose re-run update re-grounds them on EF-269); `smart-pin-11000…:212` (F-749 update), `smart-pin-11110…:37`
  (F-748), `smart-pin-00101…:35`, `:46` (EF-338, EF-333), the `%00111` phase lines (F-707, EF-232), `smart_pins.yaml:235`
  (F-702), the CT/SE cog-start lines (EF-287, EF-288), `p2-architecture-mental-model.yaml:111` (EF-319),
  `io_pin_timing.yaml:208` (EF-258…), and `smart_pins.yaml:377`, `:415`, `silicon_errata.yaml:105` (F-697 already
  lists all three; EF-368 is the datum added in place).
- **New, to file:** `architecture/event_system.yaml:527` ("Detection-to-flag clock count: Not documented"), partly
  answered by EF-289 for SE1 on LUT accesses: POLLSE1 first sees a `RDLUT`'s event one instruction later and a
  `WRLUT`'s two instructions later. Stated in instructions as the entry does; the clock count stays not documented,
  and SE2…SE4 and other event sources were not run.
- **New data for F-749** (`smart_pins.yaml:463`, "which of the two C is in most other modes"): EF-338 (transition
  output read C = 0; what C means not tested) and EF-352 (a long repository read C = its bit 31).
- **New bench need:** `architecture/smart_pins.yaml:492` ("`%11000, %11001` … Not documented: the state during
  reset"). EF-357's "IN 0 on both pins in reset" is a printed-only sub-reading, not a verdict: not filed; a
  pre-registered reading of IN, Z and the output in reset for `%11000`, `%11001` and `%11010` goes to a VO row.
- **Not taken:** the reverse reader called `setq_block_ops.yaml:208` NO for EF-307 ("a relative +1 only"); the ruling
  above stands, because the entry's own Relation line states the block-level fact ("takes it once, not once per
  long"). EF-284 against `event_system.yaml:60`, `:531` (WAIT release latency) and EF-295 against `coginit.yaml:24`
  are program-measured, not clock counts of the instruction: not answered.

**The survey is complete.** Four forward batches, one blind sample, one reverse sweep. What it hands to filing is
summarized below.

## Filing list (B4)

New F-entries (from F-750): EF-297 (COGINIT C, contradicts); EF-298 (COGID width; LOCKNEW D on failure); EF-283
(ALTR under SKIPF); EF-287 (never-used cog flags); EF-288 (SETSE1 survives restart); EF-268 (capture base scope);
EF-299 (LOCKREL own/other); citation re-grounding (EF-013, EF-015, EF-011, EF-105); EF-333 (transition start lead);
EF-338 (transition Z); EF-319 (crossing-write bound); EF-345 (NCO RQPIN not the accumulator); EF-352 (RDPIN over a
span); EF-354 (async TX buffer replace); EF-258/259/360 (hysteresis in codes); EF-365/366 (odd-pin OTHER); EF-374
(GETPTR in write mode); EF-375 (count-0 XINIT raises no XFI); EF-377/378 (SETSCP latency, D[6] = 0); EF-307 (block
crossing +1 once); EF-289 (POLLSE1 lag).

Updated in place: F-745 (EF-304, `xbyte_engine.yaml:326`, `:335`); F-743 (`spin2/methods/wxpin.yaml:147`); F-701
(EF-351, `pinclear.yaml:31-32`); F-697 (EF-368); F-749 (`smart-pin-11000…:212`; EF-338, EF-352); F-742
(`p2an003…:131` "not tested", not "unaffected").

VO rows (bench-owed): EF-297 explicit even cog; EF-298 LOCKNEW failure without the debugger's lock; EF-283
ALTD/ALTS/ALTI under SKIPF; EF-332/335 IN flag against a calibrated pad read; EF-319 crossing split 1..8 clocks and a
loaded writer (with VO-J-063); EF-308 SE1 after a block write ending at `$1FF`; EF-339 Y = 0 highs in the frame and the
triangle case; EF-353/380 busy flag under 20 clocks; EF-355 raw-mode wrap in filtering; EF-342 WRPIN acknowledge with a
NOP gap; ADC-mode reset state (`smart_pins.yaml:492`). Each gets its ledger check by body at filing.

**Filed 2026-12-16** in `engineering/operations/P2KB-CORRECTION-FINDINGS.md`: F-750 … F-771, each with its own
class-search command; F-771 is EF-368 (see its row), not an F-697 datum. Updated in place: F-701 (EF-351, and it now
reaches `pinclear.yaml:32`), F-742, F-743, F-745, F-747 (the 1,577 correction), F-749. F-757's own command found three
EF-011 citations the survey had not (`concepts/basic-io.yaml` in both languages, `smart-pin-11100…:173`).

**VO rows filed 2026-12-16** in `VERIFICATION-OPPORTUNITIES.md`, each with its ledger check: VO-J-183 (F-750),
VO-J-184 (F-751), VO-J-185 (F-752), VO-J-186 (EF-332/335), VO-J-187 (EF-308), VO-J-188 (EF-339), VO-J-189 (EF-353),
VO-J-190 (F-742), VO-J-191 (EF-342), VO-J-192 (`smart_pins.yaml:492`). EF-319's remainder is not a new row: VO-J-063's
status already records the unloaded result and both open halves.
