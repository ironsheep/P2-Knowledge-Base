# From-Chip follow-on bench (2026-12): landing of EF-383 … EF-410 in the registers

Working record for «#573», 2026-12-19. Each accepted entry of `P2-EMPIRICAL-FINDINGS.md:6084-6462` is landed in
the VO, F, G and E registers. "Served" means `deliverables/ai/P2/`, read only. F-entries are in
`engineering/operations/P2KB-CORRECTION-FINDINGS.md`; the searches behind them are in `CLASS-SEARCH.md` here.
`VO` rows were flipped when each EF was accepted; this task checked every one and corrected the Approach cells to
the pins and designs as run. New F-entries: F-775 … F-781. New E-entries: E-102 … E-104. New VO rows: VO-J-197 …
VO-J-199.

| EF | VO row (status as found) | Served lines touched | Register entries made or updated |
|---|---|---|---|
| EF-383 | VO-J-178 DONE | `pollct1.yaml:13-19`, `addct1.yaml:12`, `event_system.yaml:74-75`, `:344` (read; they say it clears "unless it's being set again"); `getbrk.yaml` states no clear | Supported, no entry. `GETBRK` keeps the flag; no served line says otherwise. |
| EF-384 | VO-J-185 DONE | `cog_state.yaml:112` (SKIP only) | F-752 updated: ALTR, ALTD, ALTS, ALTI under SKIPF and SKIP, two patterns. |
| EF-385 | VO-J-187 DONE | `setse1.yaml:20-27`, `pollse1.yaml:17`, `lookup_ram.yaml:95`, `event_system.yaml:527` | F-770 updated: write-side lag (last or only long +2, three longs after +1). |
| EF-386 | VO-J-183 DONE | `coginit.yaml:5`, `:14`, `:17` (C as failure); Spin2 `coginit.yaml:12`, `:53` and `cogspin.yaml:11`, `:53` listed | F-750 updated: named cog 2 and 3 started 10 of 10, C = 1 once. Spin2 lead is bench-owed: VO-J-197 (new). |
| EF-387 | VO-J-180 DONE | `conditional_execution.yaml:49-50`, `:194-200`, `:268`; `ret.yaml:30-34`; `instruction_encoding_key.yaml:93`; `cog_state.yaml:93`; `call.yaml:75-85` and `conditional_execution.yaml:220` (`_RET_ CALL`, EF-058) supported | F-778 filed; E-104 filed (CSV:434, PASM2 Manual `:230`, `:2032`); G-053 ANSWERED. |
| EF-388 | VO-J-107 left OPEN (arbiter ruling) | `execution_modes.yaml:9`, `cog_hub_execution.yaml:69`, `branch_addressing.yaml:167` (read; agree with SD:351) | Supported, no entry. What runs instead is VO-J-107's open part. |
| EF-389 | VO-J-063 DONE | `p2-architecture-mental-model.yaml:111`; scope notes `rdlong.yaml:13`, `wrlong.yaml:13`, `rdword.yaml:13`, `wrword.yaml:13`, `alignl.yaml:27`, `alignw.yaml:25`, `hub.yaml:102`; `p2an007` atomic lines supported | F-760 updated: crossing access seen split while the FIFO is drawn. |
| EF-390 | VO-J-184 DONE | `locknew.yaml:13-15` (pasm2), `locks.yaml:148-152`; Spin2 `locknew.yaml:11`, `:17` unaffected | F-751 updated: D = `$F` with all 16 allocated, no debugger. |
| EF-391 | VO-J-151 DONE | `smart-pin-11111-async-serial-receive.yaml:15`, `:33`, `:44`, `:48` | F-776 filed: second word replaces the first. |
| EF-392 | VO-J-189 DONE | `smart-pin-11110-async-serial-transmit.yaml:44`; `smart-pin-11111-async-serial-receive.yaml:244`; examples at transmit `:77`, `:108`, `:141`, `:168`, `:182`, receive `:193`, `:203` supported | F-775 filed. |
| EF-393 | VO-J-182 DONE | `wrpin.yaml:25`, `:78`; `smart_pins.yaml:37`, `:109` ("unpredictable") | Supported, no entry: the examples configure with DIR low. |
| EF-394 | VO-J-186 DONE | `smart-pin-00100-pulse-cycle-output.yaml:38`, `:71`; `smart-pin-00101-transition-output.yaml:37`, `:53-54`, `:102-103` (completion loops) | Supported, no entry: the loops lose no edge. The shortened last level is made only by an act, which no served line claims. |
| EF-395 | VO-J-194 DONE | `smart-pin-00100-pulse-cycle-output.yaml:36` | F-777 filed (with EF-409). |
| EF-396 | VO-J-188 DONE | `smart-pin-01001-pwm-sawtooth.yaml:77`; `smart-pin-01000-pwm-triangle.yaml:78` (`:79` untested) | F-744 updated (triangle added); E-102 filed (SD:4048, SD:4065; HM:1141, HM:1150). |
| EF-397 | VO-J-196 DONE | `smart_pins.yaml:419` ("x0 = output disabled, regardless of DIR") | Supported, no entry (agrees with SD:3796). |
| EF-398 | VO-J-191 DONE | `wrpin.yaml:12-18` (WRPIN, NOP, TESTP polls at gap 4, IN low) | Supported, no entry. |
| EF-399 | VO-J-177 DONE | `smart_pins.yaml:466-470`; `smart-pin-00001-long-repository-or-dac-noise.yaml:26`, `:37`; `smart-pin-00110-nco-frequency.yaml:45`; `rqpin.yaml`, `rdpin.yaml` silent | F-781 filed; F-743 updated (NCO frequency kept after `WRPIN #0`, stop, new cog). |
| EF-400 | VO-J-181 DONE; G-054 | `pin-drive-configuration.yaml:116-125`; `spin2-builtin-symbols-complete.yaml:647-658` | F-774 updated: output register costs 1 clock at 200 MHz and 10 MHz. G-054 ANSWERED. |
| EF-401 | VO-J-181 DONE (clocks between: VO-J-199, new) | same | F-774 updated: input register +1 at 10 MHz, not seen at 200 MHz. VO-J-199 filed. |
| EF-402 | VO-J-193 DONE | `smart-pin-10010-time-x-a-events.yaml:34`, `:11`, `:16`; `smart_pins.yaml:84`, `:488`, `wypin.yaml:35` (mode name only) | F-779 filed; E-103 filed (SD:4193; HM:1227). |
| EF-403 | VO-J-179 DONE | `smart-pin-11000-adc-internal-clock.yaml:125` (SINC2 filtering example, "Reset ADC"); `:100` not tested | F-780 filed. `smart-pin-11001:110-114`, `p2an003:107`, `:130` listed as scope notes. G-045 stays OPEN. |
| EF-404 | VO-J-179 DONE | none served | Supported, no entry (cited in F-780). |
| EF-405 | VO-J-192 DONE | `smart_pins.yaml:492-493` ("Not documented: the state during reset") | F-780 filed. |
| EF-406 | VO-J-190 DONE | `smart-pin-11000…:21-22`, `:62` (period wraps); `:214`, `p2an003:131` supported | F-742 updated: SINC2 filtering and SINC3 use the period in full. |
| EF-407 | VO-J-195 DONE | `smart-pin-11000…:212`; `smart_pins.yaml:463` | F-749 updated: raw mode C = 0 in 2,016 of 2,016 reads. |
| EF-408 | VO-J-095 DONE | `smart-pin-11110-async-serial-transmit.yaml:44` ("C = 0 means completed") | Supported, no entry for that clause; noted in F-748 and F-775. G-047 stays OPEN (8 to 16 clocks a bit only). |
| EF-409 | VO-J-194 DONE | `smart-pin-00100-pulse-cycle-output.yaml:36` | F-777 filed (partly supersedes EF-395's "during and after"). |
| EF-410 | VO-J-192 DONE | `smart_pins.yaml:492-493` | F-780 filed. |

## Counts

- New F: F-775, F-776, F-777, F-778, F-779, F-780, F-781 (7). Next id F-782.
- Updated F: F-742, F-743, F-744, F-748, F-749, F-750, F-751, F-752, F-760, F-770, F-774 (11).
- New E: E-102, E-103, E-104 (Count line (iv) 12 to 15, total 104). Next id E-105.
- G closed: G-053, G-054. G rows left OPEN: every other gap row, among them G-045 (EF-403, EF-404 and EF-406 do not
  read the first accurate sample) and G-047 (EF-391, EF-392 and EF-408 ran only 8 to 16 clocks a bit).
- New VO rows: VO-J-197, VO-J-198, VO-J-199. Next id VO-J-200. VO-J-107 left open (EF-388).
