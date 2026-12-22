# From-Chip follow-on bench (2026-12): served-line class search of EF-383 … EF-410

Working record for «#573», 2026-12-19. Form of `campaigns/2026-12-from-chip-bench/analysis/CLASS-SEARCH.md`. For each
accepted entry that contradicts, answers the silence of, or bears on a served line, the whole of
`deliverables/ai/P2/` was searched (read only) by mnemonic, mode number, subject words and the number served, and every
hit was read. Terms are the `grep -rniE` patterns named below (`--include=*.yaml`). Where a pattern's hit list is given,
every line in it was read and has a verdict. The register entries (F, E, G) carry the same searches in their text.

## Filed or updated

| EF | Class | Served lines (re-opened) | Ruling |
|---|---|---|---|
| EF-384 | ANSWERS-SILENCE | `architecture/cog_state.yaml:112` (`across_skipped_instruction`, SKIP, ALTD/ALTS/ALTR) | F-752 updated. ALTI is not named; SKIPF unstated. |
| EF-385 | ANSWERS-SILENCE | `language/pasm2/setse1.yaml:20-27`, `pollse1.yaml:17`, `architecture/lookup_ram.yaml:95`, `event_system.yaml:527` | F-770 updated. No served line gives a lag. |
| EF-386 | CONTRADICTS | `language/pasm2/coginit.yaml:5`, `:14`, `:17` (C as failure, every form) | F-750 updated. Lead, not measured: Spin2 `coginit.yaml:12`, `:53`; `cogspin.yaml:11`, `:53` ("0-7: Successfully started cog number") against the interpreter's `bitc x,#31`; VO-J-197. |
| EF-387 | CONTRADICTS | `conditional_execution.yaml:49-50`, `:194-200`, `:268`; `ret.yaml:30-34`; `instruction_encoding_key.yaml:93`; `cog_state.yaml:93` | F-778 filed; E-104; G-053 closed. |
| EF-389 | ANSWERS-SILENCE | `architecture/p2-architecture-mental-model.yaml:111` ("Not documented") | F-760 updated. |
| EF-390 | ANSWERS-SILENCE | `language/pasm2/locknew.yaml:13-15`, `architecture/locks.yaml:148-152` | F-751 updated. |
| EF-391 | ANSWERS-SILENCE | `smart-pin-11111-async-serial-receive.yaml:15`, `:33`, `:44`, `:48` | F-776 filed. |
| EF-392 | CONTRADICTS | `smart-pin-11110-async-serial-transmit.yaml:44`; `smart-pin-11111-async-serial-receive.yaml:244` | F-775 filed. |
| EF-395, EF-409 | ANSWERS-SILENCE | `smart-pin-00100-pulse-cycle-output.yaml:36` | F-777 filed. |
| EF-396 | CONTRADICTS | `smart-pin-01001-pwm-sawtooth.yaml:77`; `smart-pin-01000-pwm-triangle.yaml:78` | F-744 updated; E-102. |
| EF-399 | ANSWERS-SILENCE | `smart_pins.yaml:466-470`; `smart-pin-00001-long-repository-or-dac-noise.yaml:26`, `:37` | F-781 filed; F-743 updated. |
| EF-400, EF-401 | ANSWERS-SILENCE | `pin-drive-configuration.yaml:116-125`; `spin2-builtin-symbols-complete.yaml:647-658` | F-774 updated; G-054 closed. |
| EF-402 | CONTRADICTS (on the period reading) | `smart-pin-10010-time-x-a-events.yaml:34`, `:11`, `:16` | F-779 filed; E-103. |
| EF-403, EF-405, EF-410 | CONTRADICTS (comment) and ANSWERS-SILENCE | `smart-pin-11000-adc-internal-clock.yaml:125`; `smart_pins.yaml:492-493` | F-780 filed. |
| EF-406 | OVERSTATES (period wrap) | `smart-pin-11000…:21-22`, `:62` | F-742 updated. |
| EF-407 | ANSWERS-SILENCE | `smart-pin-11000…:212`; `smart_pins.yaml:463` | F-749 updated. |

## Searches, hits and verdicts

**EF-392 (F-775).** `three clocks (after|later)|3 clocks (after|later)|starting three|poll.{0,40}(three|3) clocks`: 9 lines.
`smart-pin-11110…:44` and `smart-pin-11111…:244`: CONTRADICTED, filed. `language/spin2/methods/pinhigh.yaml:39`, `pinfloat.yaml:40`,
`pintoggle.yaml:40`, `pinlow.yaml:39`, `pinwrite.yaml:50` and `architecture/io_pin_timing.yaml:82`, `:148`: pin-output
latency (DRVH), a different subject, no ruling. The `waitx   #1` poll examples (`…transmit.yaml:77`, `:108`, `:141`, `:168`,
`:182`; `…receive.yaml:193`, `:203`): SUPPORTED (poll at 5 clocks, read busy).

**EF-387 (F-778).** `did not branch|if no branch|pops stack\[|return if no branch|returns if`: 12 lines, 4 files.
`conditional_execution.yaml:49`, `:50`, `:196`, `:199`, `:200`, `:268`, `ret.yaml:32`, `instruction_encoding_key.yaml:93`: the
rule as served, CONTRADICTED for `PUSH`/`POP`, filed. `conditional_execution.yaml:218`, `:219`: quotations of the source
documents; stay as quotations. `call.yaml:75`, `:82` and `conditional_execution.yaml:220`: the `_RET_ CALL` case (EF-058),
SUPPORTED. `grep -rniE "_RET_ *(PUSH|POP)|PUSH.{0,40}_RET_|POP.{0,40}_RET_"`: `cog_state.yaml:93`, `:103`; the
`xbyte_engine.yaml` hits are `PUSH $1FF` then `_RET_ SETQ`, a non-stack instruction, unaffected.

**EF-402 (F-779).** `new timeout|timeout period|timeout.{0,60}X clocks|X clocks.{0,40}timeout`: 6 lines, 3 files.
`smart-pin-10010…:34`: the "new timeout period of X clocks" sentence, CONTRADICTED on the rise-to-rise reading, filed.
`:11`, `:16`: "after X clocks without event", same figure, filed with it. `smart_pins.yaml:84`, `:488` and `wypin.yaml:35`: the mode's
name only ("timeout on X clocks"), SCOPE NOTE, unchanged.

**EF-403, EF-405, EF-410 (F-780).** `dirl.{0,40}(Reset|reset) ?(the )?ADC|Reset ADC`: 2 lines, one page.
`smart-pin-11000…:125` (SINC2 filtering, difference loop): CONTRADICTED as a reset of the integrators. `:100` (SINC2
sampling): NOT TESTED, stays. `smart_pins.yaml:492-493`: "Not documented: the state during reset", ANSWERED
(`:494` USB and `:496`, `:498` serial receive stay unread by any EF). Scope notes (first-sample rules, G-045 OPEN):
`smart-pin-11001…:110-114`, `p2an003…:107`, `:130`.

**EF-391 (F-776).** `overrun|overwrit|unread|replace|lost` over `architecture/smart-pins` and `rdpin.yaml`: `smart-pin-10000-time-a-states.yaml:96`, `:102`
(time A-input states, a different mode); `smart-pin-11100-sync-serial-transmit.yaml:66`, `:155`, `:173` (transmit buffer
and PINSTART); `smart-pin-01100…:92`, `smart-pin-01011…:95` (no counts lost); `smart-pin-01101…:105`, `01110…:127`,
`01011…:97` (C flag); `smart-pin-11000…:22`, `11001…:17` (a WYPIN replaces the period). None is about async receive: OMISSION.

**EF-384 (F-752).** `skip.{0,80}ALT|ALT[RDSI].{0,80}(skip|cancel)`: 8 lines. `cog_state.yaml:112`, `:121`: the served rule, ANSWERED by
omission. `setq_block_ops.yaml:29`: ALTD cancelling a PTRx delta, not skipping, no ruling. `instruction_skipping.yaml:38`,
`:41`, `:179`; `skipf_branching.yaml:36`: stepping over skipped instructions, no ALT mentioned, no ruling.

**EF-385 (F-770).** `SE1` read in `setse1.yaml`, `pollse1.yaml`, `lookup_ram.yaml` (`:95`): none states a lag. OMISSION.

**EF-390 (F-751).** `language/pasm2/locknew.yaml:13-15`, `architecture/locks.yaml:148-152`: D "written with the LOCK number" /
"its number is written into D": silent on the failure value, ANSWERED. Spin2 `locknew.yaml:11`, `:17`: negative return by the
interpreter's `bitc x,#31`, UNAFFECTED.

**EF-389 (F-760).** `cross` over `rdlong.yaml`, `wrlong.yaml`, `rdword.yaml`, `wrword.yaml`, `alignl.yaml`, `alignw.yaml`:
cost-only notes (`rdlong.yaml:13`, `wrlong.yaml:13`, `rdword.yaml:13`, `wrword.yaml:13`, `alignl.yaml:27`, `alignw.yaml:25`),
SCOPE NOTES. `atomic` over `hub.yaml`, `p2an007…`, `multi_cog_synchronization.yaml`: `hub.yaml:102` (one operation, atomic), SCOPE
NOTE; `p2an007…:53`, `:110`, `:118`, `:122` and `multi_cog_synchronization.yaml:76`: an aligned long, SUPPORTED.

**EF-395, EF-409 (F-777).** `z_register|Not documented: a Z` over `smart-pin-0010*.yaml`: `smart-pin-00100…:36` (filed);
`smart-pin-00101-transition-output.yaml:35` is the transition page's twin, F-759.

**EF-399 (F-781).** `(Z|result|register).{0,60}(DIRL|DIR low|DIR=0|reset)` over the smart-pin pages, `smart_pins.yaml`, `rqpin.yaml`, `rdpin.yaml`,
`wxpin.yaml`, `dirl.yaml`: per-mode reset values (`smart-pin-00110…:26`, `:45`, `:46`, `:167`; `smart-pin-01011…:17`), not survival; `smart_pins.yaml:466-475`
the reset rows (silent on the result); `smart-pin-01011-quadrature-encoder.yaml:17` ("zero count anytime by pulsing DIR low"): a counting mode
EF-399 did not run, stays.

**EF-400, EF-401 (F-774).** `P_SYNC_IO|P_ASYNC_IO|clocked` lists 13 files; the symbol rows `spin2-builtin-symbols-complete.yaml:25`, `:114`,
`:635-657` and `pin-drive-configuration.yaml:117` were read for the cost claim; the hits in the other 11 files were read and use `clocked` in other senses (ADC modes, sync serial, overclocking, the DVI clock, cog time domains). No served page cites EF-362, EF-364, EF-400 or EF-401.

**EF-396 (F-744, E-102).** `sawtooth.yaml:77`, `triangle.yaml:78` ("Y=0 produces constant low output"): CONTRADICTED at frame count 0. `triangle.yaml:79`: untested.

## Not filed (supported or no served line)

- EF-383: `pollct1.yaml:13-19`, `addct1.yaml:12`, `event_system.yaml:74-75`, `:344` agree with SD:2138 and SD:2061; `getbrk.yaml` claims no clear.
- EF-388: `execution_modes.yaml:9`, `cog_hub_execution.yaml:69`, `branch_addressing.yaml:167` agree with SD:351. What runs instead is VO-J-107 (open).
- EF-393: `wrpin.yaml:25`, `:78` and `smart_pins.yaml:37`, `:109` say "unpredictable"; the examples configure with DIR low.
- EF-394: `smart-pin-00100…:38`, `:71`; `smart-pin-00101…:37`, `:53-54`, `:102-103`: the completion loops lose no edge.
- EF-397: `smart_pins.yaml:419` ("x0 = output disabled, regardless of DIR") agrees with SD:3796.
- EF-398: `wrpin.yaml:12-18` (WRPIN, NOP, TESTP poll at gap 4, IN low).
- EF-404: no served line.
- EF-406: `p2an003…:131` and `smart-pin-11000…:214`.
- EF-408: `smart-pin-11110…:44` "C = 0 means completed".

## Bench-owed

- VO-J-197: Spin2 `COGINIT`/`COGSPIN` with a named cog while all others run (return value; F-750 lead).
- VO-J-198: async transmit, act at the busy clear (`DRVH`, `DIRL`, `WRPIN #0`) against the stop bit on the pad (EF-408 not tested).
- VO-J-199: `P_SYNC_IO` input clock at 20, 50, 100 and 150 MHz (EF-401 not tested).
- VO-J-107 stays open on purpose (EF-388).

## Not checked

- Searches are by the terms above. A claim worded without those terms would not be found.

---

# Last bench: served-line class search of EF-411 … EF-430

2026-12-22. Same form: `deliverables/ai/P2/` searched (read only, `grep -rniE`, `--include=*.yaml`), hits read.

## Filed or updated

| EF | Class | Served lines | Ruling |
|---|---|---|---|
| EF-411, EF-429, EF-430 | CONTRADICTS | `language/pasm2/coginit.yaml:5`, `:14`, `:17`, `:28`; `language/spin2/methods/coginit.yaml:12`, `:53`, `:54`; `cogspin.yaml:11`, `:53`, `:54`, `:199`; `cogstop.yaml:58-61`; `guides/quick-queries.yaml:199` | F-750 rewritten. |
| EF-412 | ANSWERS-SILENCE | `language/pasm2/getptr.yaml:19` | F-782 filed. |
| EF-413 | ANSWERS-SILENCE | `architecture/cog_state.yaml:114-115` | F-783 filed. |
| EF-414 | ANSWERS-SILENCE | `language/spin2/methods/waitms.yaml:103-104`, `waitus.yaml:103-104` | F-789 filed (the audit's S0091 and S0093 are the same lines). "Keep every call within the bound" stands. |
| EF-415, EF-428 | OVERSTATES (narrow wording) | `architecture/silicon_errata.yaml:121`; `language/pasm2/rdfast.yaml:66`, `wrlong.yaml:26`, `wrword.yaml:19`, `wrbyte.yaml:17` | F-653 rewritten, CONFIRMED. |
| EF-416 | ANSWERS-SILENCE | `architecture/hub.yaml:74` | F-785 filed. |
| EF-417 | ANSWERS-SILENCE; CONTRADICTS (scope) | `architecture/p2-architecture-mental-model.yaml:111`; `architecture/hub.yaml:102` | F-760 updated. |
| EF-418 | ANSWERS-SILENCE and CONTRADICTS | `architecture/cordic.yaml:189`; `application-notes/p2an002…:95`; `language/spin2/methods/rotxy.yaml:42`, `polxy.yaml:41` | F-784 filed. |
| EF-419 | ANSWERS-SILENCE | `smart-pin-11110-async-serial-transmit.yaml:44` | F-775 updated; F-748 points to it. |
| EF-420 | ANSWERS-SILENCE | `smart_pins.yaml:52`; `smart-pin-11110…:215`; `smart-pin-11111…:237`; `streamer/pin-capture.yaml:118-125` | F-729 updated. |
| EF-421 | ANSWERS-SILENCE | `pin-drive-configuration.yaml:116-125`; `spin2-builtin-symbols-complete.yaml:647-658` | F-774 updated. |
| EF-422 | ANSWERS-SILENCE | `architecture/event_system.yaml:60` | F-659 updated. |
| EF-423 | ANSWERS-SILENCE | `architecture/streamer/modes-reference.yaml:133-134` | F-786 filed. |
| EF-424 | CONTRADICTS | `language/pasm2/xzero.yaml:33-37`, `xcont.yaml:36` | F-687 updated. |
| EF-425 | ANSWERS-SILENCE | `application-notes/p2an004…:92` | F-788 filed. |
| EF-426 | ANSWERS-SILENCE | `smart_pins.yaml:463`; `smart-pin-01011…:97`, `01101…:105`, `01110…:127`, `11101…:195`, `11111…:249`; `spi-implementation-guide.yaml:43-45` | F-749 updated. |
| EF-427 | ANSWERS-SILENCE | `architecture/streamer/pin-capture.yaml:191` | F-787 filed. |

## Searches, hits and verdicts

**Cog starts (F-750).** A test of a start's result: `(cog[a-z_]*|id|result|return[a-z]*) *(<|=<|<=|>=) *0\b|negative.*(cog|fail|not start)|== *-1|<> *-1|NEGX` and variants: every `< 0` or `>= 0` test of a cog start follows `NEWCOG` or `COGEXEC_NEW`; the other hits are locks, event counters and `DJNF`/`TJNF`. A named start: `(coginit|cogspin) *\( *[^N,)][^,)]*,` and the same for first arguments beginning with `n`: `coginit.yaml:105` (`COGINIT(1, …)`, no test), `getct.yaml:28` (`coginit(KEEPER_COG, …)`, no test), `cogstop.yaml:61` (returns the result), `idioms/cog-operations.yaml:30` (16, a free-cog start). PASM2: `COGINIT` with `WC` or `IF_C` after it: `coginit.yaml:66` (a free-cog start). Result and failure wording: `successfully started cog number|no cog (is )?(available|free)|returns? the cog|(COGINIT|COGSPIN).{0,100}(return|result)`. The id operand: `%E_N_x|E_N_xVVV`: `coginit.yaml:5` only.

**E7 (F-653).** `follows at once|hub (read|instruction|write) follows|RDFAST.{0,60}(lost|release)|(lost|release).{0,60}no-wait|\bE7\b`: the five lines above; the title, `affects` and `rule` lines of `silicon_errata.yaml` stand.

**Slice phase (F-785).** `which (hub )?(RAM )?slice|slice.{0,60}(phase|CT|not documented)|(phase|not documented).{0,60}slice`: `hub.yaml:74`; the block-move lines on a FIFO delaying a block write are a different question, no ruling.

**Crossing accesses (F-760).** `crosses a (hub )?long boundary|crossing (access|write|read)`: `mental-model.yaml:111` and `hub.yaml:102` above; the others state the added clock only.

**CORDIC accuracy (F-784).** `(full|32[- ]bit|high|maintain[a-z]*) (32[- ]bit )?(precision|accuracy)|precision (is )?(maintained|preserved|kept)|exact (rotation|angle|result|trig)|bit[- ]exact` over the KB, and `accura|precis|exact` over the CORDIC pages: `rotxy.yaml:42`, `polxy.yaml:41` CONTRADICTED; `p2an002…:95` (integer results exact, trig low bits approximate) SUPPORTED as far as it goes; the `adds`/`subs` "full precision" and `MULDIV64` lines are a different subject.

**Wait release (F-659).** `WAIT(SE[1-4n]|PAT|ATN|XFI|SEn).{0,100}(clock|cycle|latency|not documented)|wait[- ]release|release latency`: `event_system.yaml:60`; the "2+ clocks" lines agree.

**XZERO (F-687).** `XZERO.{0,120}(wait|clock|return|not)`: `xzero.yaml:33-36`; `streamer/overview.yaml:131` (perpetual command) agrees; the event-flag clearing lines are a different subject.

**DAC lanes (F-786).** `(1DAC|lane).{0,120}(not documented|level|replicat)`: `modes-reference.yaml:133`.

**Capture rate (F-787).** `32[- ]pin.{0,100}(capture|rate|sample|not (documented|measured|tested))`: `pin-capture.yaml:191`; `streamer/_index.yaml:97` names "what is undocumented" and is rechecked when `:191` is applied.

**Counter rate (F-788).** `(input|signal|edge).{0,60}(clkfreq ?/ ?[2-9]|half (the )?(system )?clock)` over the pin and app-note pages: no line; `p2an004…:92` is the one unknown.

**C of RDPIN (F-749).** `bit 31|bit31|C flag` near `RDPIN`/`RQPIN`: the lines above. The "Not documented: the C flag" lines of `%01100`, `%01111`, `%10001`, `%10011` to `%10111`, `%11000` and `%11001` concern modes EF-426 did not run; their examples mask bit 31 or read with inline PASM2 `RDPIN`.

**Not filed.** VO-J-107 struck (G-055); the bench-owed note above that it stays open is superseded. EF-418's `$8000_0000` zeros: an observation with no registered class, noted in F-784.
