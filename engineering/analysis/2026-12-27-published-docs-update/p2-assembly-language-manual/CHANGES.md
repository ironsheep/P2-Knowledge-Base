# P2 Assembly Language Reference Manual: changes from v3.1.12 to v3.1.13

Page numbers are the updated PDF's. `.yaml` paths are under `deliverables/ai/P2/`; `pasm2/` stands for `language/pasm2/`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 3.1.13, December 2026 | New version |
| 2 | 17 | How to Use | "Format fundamentals" is now "the instruction format" | Wording |
| 3 | 25, 31, 32 | Ch 1 | Hub waits are up to seven clocks when the FIFO is idle; three timing figures say the same | `architecture/hub.yaml`, `architecture/cog.yaml` |
| 4 | 24, 25, 28, 29, 30, 31, 32, 33, 34, 35 | Ch 1 | The rest of the execution chapter: CORDIC access, stopped cogs, hub code at `$400` or above, entry to hub execution, instruction spacing | `architecture/cog.yaml`, `pasm2/concepts/execution_modes.yaml` |
| 5 | 37, 38, 59, 63, 64, 65, 77 | Ch 2 | Every instruction except `NOP` takes a condition; `_RET_` returns only if the instruction does not branch | `pasm2/concepts/conditional_execution.yaml` |
| 6 | 39, 65, 465, 549 | Ch 2, 3, App. B, H | The alias does not make a test signed; `CMPS` or `CMP` does | `pasm2/concepts/conditional_execution.yaml` |
| 7 | 51, 52 | Ch 2 §2.9 | Operator precedence table; `<<` and `&` bind tighter than `*` and `+` | `language/spin2/operators/precedence.yaml` |
| 8 | 47, 55, 56, 57, 58 | Ch 2 §2.10 | Labels, `$` under `ORGH`, and a new serial send and receive example | `pasm2/concepts/labels.yaml` |
| 9 | 36, 41, 42, 43, 44, 45, 46, 48, 49, 50, 52, 54, 55, 56, 58, 204 | Ch 2 | The rest of the format chapter: encoding column names, literal ranges for hub and LUT addresses, `ALTx` before `##` | `pasm2/concepts/instruction_encoding_key.yaml`, `pasm2/concepts/addressing_modes.yaml` |
| 10 | 59, 60, 63, 64, 67, 72, 77 | Ch 3 | Flags after shifts, restoring flags after a call, timing of a cancelled instruction | `pasm2/shl.yaml`, `pasm2/ret.yaml` |
| 11 | 78, 80 | Ch 4 §4.1 | Leaving the PLL safely; RCSLOW range; crystal wait | `architecture/clock_system.yaml` |
| 12 | 82 | Ch 4 §4.2, §4.8 | The slash in a clock count separates a cog or LUT target from a hub target | `pasm2/concepts/cog_hub_execution.yaml` |
| 13 | 83, 85, 87 | Ch 4 §4.3 | One FIFO per cog, one user at a time; the wrap event has its own instructions; Rev C note on the next hub instruction | `architecture/fifo.yaml` |
| 14 | 87, 91 | Ch 4 §4.5 | `WAITATN`, `WAITSEn` and `WAITPAT` wait for what they really wait for | `architecture/event_system.yaml` |
| 15 | 82, 83, 89, 92 | Ch 4 §4.4, §4.6 | A hub loop settles at 17 clocks a pass, not 24 | `architecture/hub.yaml` |
| 16 | 89, 93 | Ch 4 §4.4, §4.6 | CORDIC results are not queued: read each before the next arrives; the wait is 2 to 58 clocks | `architecture/cordic.yaml` |
| 17 | 83, 92, 93, 95, 96, 97, 100 | Ch 4 §4.7, §4.8 | The 64-bit count, LUT execution and switching modes | `pasm2/getct.yaml`, `pasm2/concepts/execution_modes.yaml` |
| 18 | 100, 101, 102, 103, 104 | Ch 5 §5.1 | A pipelined CORDIC routine that works, in three listings, with its clock limit | `architecture/cordic.yaml` |
| 19 | 100, 101, 102, 103, 104, 119 | Ch 5 §5.1 | The rotation example runs in batches of seven | `architecture/cordic.yaml` |
| 20 | 101, 103, 104 | Ch 5 §5.1 | When a CORDIC sequence needs protection from interrupts | `pasm2/concepts/cordic_solver.yaml` |
| 21 | 93, 99, 100, 101, 102, 103, 104, 112 | Ch 5 §5.1 | The rest of the CORDIC section: "queue" wording removed, results overwritten | `architecture/cordic.yaml` |
| 22 | 106, 107, 117 | Ch 5 §5.2 | Mode names from the mode list; configure a smart pin with DIR low | `architecture/smart_pins.yaml` |
| 23 | 108, 110, 111, 112, 371 | Ch 5 §5.3, §5.4 | Streamer frequency; what sets each event; same-level events during a handler are ignored | `architecture/event_system.yaml`, `architecture/interrupts.yaml` |
| 24 | 113, 114 | Ch 5 §5.5 | Any cog can return a lock; the example loop ends and returns its lock | `architecture/locks.yaml` |
| 25 | 116 | Ch 5 §5.6 | A bytecode handler that uses hub code or the FIFO restarts the stream | `architecture/xbyte_engine.yaml` |
| 26 | 106, 117, 119, 120, 121 | Ch 5 §5.7 | Boot table and sequence follow the ROM: P59 first, then flash, SD card, serial | `architecture/boot-rom/boot-pattern-selection.yaml` |
| 27 | 102, 103, 104, 117, 119, 120, 122, 167, 242 | Ch 5 §5.7, §5.8 | Clock start-up symbols and wait; `DEBUG` needs a crystal or external clock | `pasm2/asmclk.yaml`, `language/spin2/statements/debug.yaml` |
| 28 | 127, 132, 133, 138, 139 | Ch 6 | Which branches carry a 9-bit offset; a pointer index is a constant; updating index 1 to 16 | `pasm2/concepts/branch_addressing.yaml`, `pasm2/concepts/addressing_modes.yaml` |
| 29 | 47, 127, 132, 135, 136, 138, 139 | Ch 6 | `ALTx` in hub execution and before `##`; a working `ALTI` example | `pasm2/alti.yaml`, `pasm2/augs.yaml` |
| 30 | 146, 151, 152, 153, 154, 155, 156, 158, 159, 160, 161, 162, 163, 164, 169 | A entries | `ADDCTn`: only a new target keeps the flag clear | `pasm2/addct1.yaml` |
| 31 | 152, 157, 158, 159, 161 | A entries | `ALTI`: field, step and mask tables | `pasm2/alti.yaml` |
| 32 | 149, 151, 152, 153, 154, 155, 156, 158, 159, 160, 161, 162, 163, 164, 168, 169 | A entries | `ALTx`: no `##` on the next instruction; the stepped index; `SKIP` and conditions | `pasm2/altb.yaml`, `pasm2/altd.yaml` |
| 33 | 166, 167 | A entries | `ASMCLK`: 20 to 30 MHz RCFAST, wait time, a pitfall, and an example that needs it | `pasm2/asmclk.yaml` |
| 34 | 148, 150, 157, 158, 317, 385, 387 | A entries | `AKPIN`, `AUGD`, `AUGS`, `ADDSX`: shared smart pins, pending augments, literal range | `pasm2/akpin.yaml`, `pasm2/augs.yaml`, `pasm2/addsx.yaml` |
| 35 | 177 | B entries | `BRK`: table of its bits, and what re-arms it | `pasm2/brk.yaml` |
| 36 | 172, 173, 174, 175, 176 | B entries | `BITx`: `SETQ` immediately before | `pasm2/bitc.yaml` |
| 37 | 179, 180, 181, 182, 183, 184, 195, 196 | C entries | `CALL` family: which returns restore flags, target timing, hub code in a Spin2 object, skip patterns | `pasm2/call.yaml`, `pasm2/calla.yaml`, `pasm2/callpa.yaml` |
| 38 | 148, 149, 182, 183, 184, 185, 186, 187, 188, 189, 190, 192, 196, 197 | C entries | `CMPx`: `WCZ` on the first compare of a chain; literal range | `pasm2/cmpx.yaml`, `pasm2/cmps.yaml` |
| 39 | 179, 180, 181, 182, 183, 184, 191, 192, 193, 194, 195, 196 | C entries | `COGATN`, `COGBRK`, `COGID`, `COGINIT`, `COGSTOP`: flags, register use, what a restart keeps | `pasm2/cogid.yaml`, `pasm2/coginit.yaml` |
| 40 | 179, 180, 181, 194, 195, 196, 197, 198 | C entries | `CRCBIT`, `CRCNIB`: reversed polynomial, bit order, and a complete block | `pasm2/crcbit.yaml`, `pasm2/crcnib.yaml` |
| 41 | 201, 202, 203, 204, 205, 206, 210, 211, 212, 213, 214, 215, 223, 224, 225, 226, 227, 228, 287, 288, 289, 290, 291 | D, F, O entries | A smart pin's DIR and output enable; `(floating)` removed | `pasm2/dirc.yaml`, `pasm2/drvh.yaml`, `pasm2/flth.yaml` |
| 42 | 201, 202, 203, 204, 205, 206, 210, 211, 212, 213, 214, 215, 223, 224, 225, 227, 228 | D, F, O entries | `SETQ` counts only immediately before the instruction | `pasm2/drvh.yaml`, `pasm2/outh.yaml` |
| 43 | 201, 202, 203, 204, 205, 206, 210, 211, 212, 213, 214, 215, 224, 225, 226, 227, 228, 287, 288, 289, 290, 291 | D, F, O entries | The pin range wraps within A or B; DIR and OUT are ORed across cogs | `pasm2/drvl.yaml`, `pasm2/outh.yaml` |
| 44 | 210, 211, 212, 213, 214, 216, 224, 225, 226, 227, 228 | D, F entries | The two-instruction rule is for `DIRA` or `DIRB` used as a register | `pasm2/drvh.yaml` |
| 45 | 287 | O entries | The rest of the `OUTx` corrections | `pasm2/outh.yaml` |
| 46 | 199, 206, 207, 208, 209, 243, 244, 246, 247, 248, 249, 250, 251, 252, 254, 255, 256, 257, 258, 259, 361, 366, 367, 368, 369 | D, I, J, T entries | Taken-branch clocks go by the target | `pasm2/djnz.yaml`, `pasm2/tjf.yaml` |
| 47 | 206, 207, 208, 209, 243, 244, 246, 247, 248, 249, 250, 253, 254, 255, 256, 257, 258, 259, 365, 366, 367, 368, 369 | D, I, J, T entries | `#Label` range, and the form for a farther target | `pasm2/djnz.yaml` |
| 48 | 200, 206, 207, 208, 243, 361 | D entries | `DJF` and `DJNF` branch on the wrap; result column | `pasm2/djf.yaml` |
| 49 | 219, 224, 225, 226, 227, 228 | F entries | `FBLOCK`: 0 means no wrapping, long-aligned start, not in hub execution | `pasm2/fblock.yaml` |
| 50 | 221, 222 | F entries | `FGES`, `FLES`: a negative limit needs `##` | `pasm2/fges.yaml` |
| 51 | 229, 230, 231 | G entries | `GETBRK`: tables for all three forms | `pasm2/getbrk.yaml` |
| 52 | 231, 234, 235 | G entries | `GETQX`, `GETQY`: results are not queued; reading with none in progress | `pasm2/getqx.yaml` |
| 53 | 230, 231, 232, 234, 237, 238 | G entries | `GETSCP`, `GETXACC`, `GETPTR`, `GETRND`, `GETCT` | the entry's own `.yaml` file |
| 54 | 240, 241, 242 | H entries | `HUBSET`: requirements for each clock source; Spin2 programs use `CLKSET` | `pasm2/hubset.yaml` |
| 55 | 245 | I entries | `INCMOD`: a ring buffer that checks for full | `pasm2/incmod.yaml` |
| 56 | 207, 208, 244, 246, 247, 248, 249, 250, 254, 255, 256, 257, 258, 259 | J entries | Event jumps: what sets and clears each flag | `pasm2/jct1.yaml`, `pasm2/jpat.yaml`, `pasm2/jxmt.yaml`, `pasm2/jxfi.yaml` |
| 57 | 249, 251, 252 | J entries | `JMP`, `JMPREL`: byte offsets, cog-to-hub jumps, counting from the next instruction | `pasm2/jmp.yaml`, `pasm2/jmprel.yaml` |
| 58 | 260, 261, 262, 263 | L entries | `LOC` across cog and hub; `LOCKNEW` failure; `LOCKREL` as a query; lock 15 under `DEBUG` | `pasm2/loc.yaml`, `pasm2/locknew.yaml`, `pasm2/lockrel.yaml`, `architecture/locks.yaml` |
| 59 | 279, 282, 283 | M, N entries | `MUXQ` example drives its pins; where `NIXINTn` does not stop a branch; `NOP` takes no condition | `pasm2/muxq.yaml`, `pasm2/nixint1.yaml`, `pasm2/nop.yaml` |
| 60 | 292, 293, 294, 296, 297, 298, 300, 370, 371, 372, 373, 375, 376, 377, 382 | P, W entries | `POLLx`, `WAITx`: when each flag is set, and waits that never end | `pasm2/pollct1.yaml`, `pasm2/pollxmt.yaml`, `pasm2/waitxfi.yaml` |
| 61 | 299, 300, 302 | P entries | Stack instructions: Rev C note on a no-wait `RDFAST` | `pasm2/popa.yaml` |
| 62 | 303, 304, 305, 306, 307, 309 | Q entries | Shielding, overwritten results, operand limits, angle direction, last-bit accuracy | `pasm2/qdiv.yaml`, `pasm2/qrotate.yaml`, `pasm2/qvector.yaml` |
| 63 | 313, 314, 320 | R entries | `RDFAST`: block count 0 and alignment; which hub instructions must wait | `pasm2/rdfast.yaml` |
| 64 | 150, 317, 334, 385, 387 | R entries | `RDPIN`, `RQPIN`: wait for IN; one cog at a time | `pasm2/rdpin.yaml`, `pasm2/rqpin.yaml` |
| 65 | 313, 314, 317, 318, 320, 321, 322 | R entries | `REP`: what ends a block, `##` counts as two, and working examples | `pasm2/rep.yaml`, `pasm2/concepts/rep_instruction.yaml` |
| 66 | 315, 321, 322, 323, 324, 325, 330, 334 | R entries | `RET`, `RETIn`, `RESIn`: flags and target timing; interrupt-enabled timing rows removed | `pasm2/ret.yaml`, `pasm2/reti0.yaml` |
| 67 | 342, 345, 346, 347, 348, 349, 350, 354, 355 | S entries | `SETSEn`: event code tables | `pasm2/setse1.yaml` |
| 68 | 343, 353, 354, 355 | S entries | `SKIP`, `SKIPF`: what uses up pattern bits, and `REP` limits | `pasm2/skip.yaml`, `pasm2/skipf.yaml` |
| 69 | 341, 342, 350 | S entries | `SETXFRQ` formula and range; `SETLUTS` limits; `SETINTn`, `SETPAT`, `SETQ`, `SETSCP` | `pasm2/setxfrq.yaml`, `pasm2/setluts.yaml` |
| 70 | 368, 369 | T entries | `TRGINTn` under `STALLI`; `TJV` overflow source | `pasm2/trgint1.yaml`, `pasm2/tjv.yaml` |
| 71 | 150, 317, 379, 383, 384, 385, 386, 387 | W entries | `WRPIN`, `WXPIN`, `WYPIN`: order with DIR, one `NOP` before polling, `WRPIN #0`, shared use | `pasm2/wrpin.yaml`, `pasm2/wxpin.yaml`, `pasm2/wypin.yaml` |
| 72 | 378, 379, 380, 381, 382, 383, 384, 385, 386, 387 | W entries | Hub writes: crossing a long, registers not saved, `WRFAST` wrapping | `pasm2/wrlong.yaml`, `pasm2/wrfast.yaml` |
| 73 | 388, 389, 391, 392 | X entries | `XORO32` is two steps of xoroshiro32++; `XINIT` needs DIR high; `XSTOP` | `pasm2/xoro32.yaml`, `pasm2/xinit.yaml` |
| 74 | 396, 397, 399, 400, 401, 405, 406, 421, 422, 423, 428, 431 | Directives | `ORG`: limits, and it loads nothing by itself; `ORGF`, `ORGH`, `FIT` | `pasm2/org.yaml`, `language/spin2/assembly-directives/orgh.yaml` |
| 75 | 403, 404, 405, 406, 408, 409, 411, 412, 413, 417, 419, 421, 427, 431 | Directives | Data lines: size words, `@label` offsets, alignment, `FVAR`, `BYTEFIT` | `pasm2/byte.yaml`, `pasm2/long.yaml`, `pasm2/fvar.yaml` |
| 76 | 397, 409, 416, 418, 420, 421, 423, 426, 427, 430, 431 | Directives | `DITTO`, `RES` and structures, task pointers, FIFO use in `ORGH` blocks | `language/spin2/assembly-directives/ditto.yaml`, `language/spin2/constructs/inline_pasm.yaml` |
| 77 | 439, 440, 441, 442, 443, 444, 446, 447, 448 | Special registers | DIR releases one cog's drive; pin delay of three clocks; what IN carries | `language/spin2/registers/dira.yaml`, `architecture/io_pin_timing.yaml` |
| 78 | 443, 444 | Special registers | The Q register: what changes it, how to read it back, every use | `pasm2/concepts/special_registers.yaml` |
| 79 | 432, 437, 439, 440, 443, 444, 445, 447, 448 | Special registers | Timeouts with `CMPM`, interrupt setup, the 64-bit counter, the PC past the end of hub RAM | `pasm2/cmpm.yaml`, `architecture/interrupts.yaml` |
| 80 | 141, 143, 474, 486 | Categories | CORDIC shielding; two repeated phrases removed | `pasm2/concepts/cordic_solver.yaml` |
| 81 | 449, 451, 452, 453, 454, 455, 456, 457, 458, 459, 461, 462 | App. A | Both timing figures on every branch and hub row; flag cells corrected | each instruction's `.yaml` file |
| 82 | 464 | App. B | `NOP` and `BRK` exceptions | `pasm2/concepts/conditional_execution.yaml` |
| 83 | 141, 143, 472, 473, 474, 475, 476, 483, 484, 485, 486, 487, 488, 489 | App. C | Descriptions corrected; the flag-effect table counted | each instruction's `.yaml` file |
| 84 | 492, 493, 494, 495, 496, 513 | App. E | `PI` is floating-point only; `TRUE`, `FALSE`, `NEGX`, `POSX` examples | `pasm2/pi.yaml`, `pasm2/negx.yaml` |
| 85 | 497, 498, 499, 500, 501, 502 | App. E | Cog start constants: pairs, returned ID, hub execution limits | `pasm2/coginit.yaml`, `pasm2/hubexec.yaml` |
| 86 | 494, 495, 496, 497, 498, 501, 506, 509, 511, 512, 513 | App. E | `DEBUG` symbols and the constant counts | `language/spin2/constants/special-configuration-symbols.yaml` |
| 87 | 515, 516, 518, 524 | App. F | PWM example, filters, `P_OUTBIT` limits; Rev C note on ADC switching | `architecture/smart_pins.yaml`, `architecture/silicon_errata.yaml` |
| 88 | 526, 534, 535, 536, 537 | App. G | Exceptions to the common fields, `X_ALT_ON`, misaligned bases, audio and ADC examples | `architecture/streamer/modes-reference.yaml`, `architecture/streamer/pin-selection.yaml` |
| 89 | 142, 488, 539, 540, 542, 544, 546, 549, 551, 552, 553, 554, 555, 556, 559, 560 | App. H | 21 Spin2 names added, with the version that reserves each; counts | `language/fundamentals/identifier-rules.yaml` |
| 90 | 561, 564, 566 | App. I, J | Two glossary entries; the block-transfer bug also covers a `##` operand | `pasm2/concepts/instruction_encoding_key.yaml`, `architecture/silicon_errata.yaml` |
| 91 | 176, 200, 251, 252, 260, 299, 300, 323, 324, 325, 475, 476 | Ch 6, B, D, J, L, P, R entries, App. C | `<<`, `--PTRA`, `--PTRB` and the backslash print as typed; they came out as quotation marks, dashes or nothing | Printing fault |
| 92 | 24, 26, 27, 29, 30, 83, 416, 418, 432 | Ch 1, 4, Directives, Special registers | Figure captions carry one number each, D.1 to D.4 and R.1 in Part II | Printing fault |
| 93 | 79, 122, 130, 131, 139, 197, 240, 241, 354, 384, 407, 422, 431 | Ch 4, 5, 6, Directives, C, H, S, W entries | Lists that had run together into one paragraph print as lists | Printing fault |
| 94 | 514, 515, 516, 517, 518, 519, 520, 521, 522, 523, 524 | App. F | Value and description columns widened so constants stay in their column | Page layout |
| 96 | 514, 524 | App. F | Example pins 44 and 56 become 24 and 20. On the 32 MB Edge, pins 40 to 57 belong to the RAM | Your review, 2026-12-28; `hardware/edge-32mb-module.yaml` |
| 97 | 30, 417 | Ch 1 §1.4.1, `ALIGNL` | Which alignment each size needs when cogs share it: none for a byte, `ALIGNW` for a word, `ALIGNL` for a long | Your review, 2026-12-29; `pasm2/wrword.yaml`, `pasm2/wrlong.yaml` |
| 98 | 123, 504 | Ch 5, App. E `DEBUG_MASK` | `debug[N]()` prints in full; its brackets were being read as a link and dropped | Your review, 2026-12-29; printing fault |
| 99 | 341 | `SETINT1/2/3` | The IJMP sentence now begins "Before SETINTx", so the name stays on one line instead of reading "SET-INTx" | Your review, 2026-12-29; printing fault |
| 95 | throughout | Whole manual | Headings and labels stay with the listing or table they introduce, so page breaks move | Page layout |

Found and not changed:

- The three hub timing figures now say "up to 7 clocks"; the side-by-side does not mark pictures, so look at them on the pages listed.
- `COGSTOP` still says it uses the lower 4 bits of its operand, as its sources do.
- Three gaps in the `.yaml` files are filed for the next KB release: F-848 (unary `+`), F-849 (`AUGD` under `SKIP`) and F-850 (`DEBUG_MAIN`). The manual makes no claim on the last two.

The manual ships no program files. The changed listings were compiled with pnut-ts 1.55.13 and their clock counts checked
by hand. Nothing was run on hardware. The findings marked in the audit as worth a bench run are the `PI`, PWM, audio and
ADC examples of Appendices E, F and G.
