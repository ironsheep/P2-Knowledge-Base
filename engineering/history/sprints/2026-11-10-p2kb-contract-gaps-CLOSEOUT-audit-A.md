# Closeout audit A: P2KB-CONTRACT-GAPS-SPRINT-PLAN sections 1-9 (+ File table / Design decisions rows for 1-9)

KB root = /workspaces/P2-Knowledge-Base/deliverables/ai/P2/ (KB). pasm2/ = KB/language/pasm2/. Verified against current files, not git messages.
Status: SHIPPED / SHIPPED* (reasoned deviation recorded, or later bench answer applied) / PARTIAL / MISSING / AMBIGUOUS.

| § | commitment | status | evidence file:line / count | note |
|---|---|---|---|---|
| 1 | COGINIT D layout (cog.yaml 201-204) | SHIPPED | KB/architecture/cog.yaml:178-181 (D[5], D[4], D[3:0]; S is the address), source :183 | old D[31]/D[30]/D[20]/D[19:0] layout gone |
| 1 | Async TX IN timing | SHIPPED | architecture/smart-pins/smart-pin-11110-async-serial-transmit.yaml:19-20,25,40,44,223 | busy-in-C = complete; sourced :26,:43 |
| 1 | Async RX stop bit | SHIPPED | architecture/smart-pins/smart-pin-11111-async-serial-receive.yaml:15,32,242 ("no stop-bit step"); grep "validat" = 0 | |
| 1 | Hub alignment (hub.yaml 107,114,241-242) | SHIPPED | architecture/hub.yaml:18,114,121,255 ("No special alignment rules") | hub.yaml:153 "wrapping start address must be long-aligned" is RDFAST block wrap, a separate claim |
| 1 | Alignment siblings (hub.yaml 18,95,201; coginit.yaml:45; alignl.yaml:24) | SHIPPED | pasm2/alignl.yaml:27; language/spin2/methods/coginit.yaml:71 (only +1 clock fact); hub.yaml:18,212 | no "must be aligned" left |
| 1 | Empty hub reads $00, top 16 KB at $FC000 (hub.yaml:233) | SHIPPED | hub.yaml:242,246,247 | hub.yaml memory_map block :239-251 has no source field of its own (see sourcing notes) |
| 1 | execution_modes.yaml:140 "Usually ROM" | SHIPPED | pasm2/concepts/execution_modes.yaml:49,121; source :50; grep "Usually ROM" = 0 | |
| 1 | Debug area $7F000 (hub.yaml:236) | SHIPPED | hub.yaml:250 ($FFC00..$FFFFF); grep 7F000 hub.yaml = 0 | |
| 1 | Mailbox in protected region (multi_cog_synchronization 81,226) | SHIPPED | pasm2/concepts/multi_cog_synchronization.yaml:77,81,226 (`mailbox_base = $72000`, "below the last 16KB") | example constant, not a domain claim |
| 1 | Egg-beater order (hub.yaml:70-71) | SHIPPED | hub.yaml:67-75 (each cog reaches next slice every clock); phase "Not documented" :74 | |
| 1 | BRK operand order (brk.yaml:12) | SHIPPED | pasm2/brk.yaml description: `%aaaaaaaaaaaaaaaaeeee_LKJIHGFEDCBA`, L..A listed in order | Assembly instructions-b.md:311 is section 13 (out of scope) |
| 1 | RD/WR timing (cog_hub_execution 83,182,225-349) | SHIPPED | pasm2/concepts/cog_hub_execution.yaml:77,160,198-206,311 (9...16/3...10 cog; 9...26/3...20 hub); grep "9-24 / 3-12" = 0 | also hub.yaml:189 |
| 1 | RCR shift 0 (rcr.yaml:28) | SHIPPED | pasm2/rcr.yaml:18,28 ("else D[0]") | |
| 1 | XBYTE flags source (xbyte_engine.yaml:42) | SHIPPED | architecture/xbyte_engine.yaml:44 (bits 1,0 of table index), :215 | |
| 1 | XBYTE trigger $1F8..$1FF (:248) | SHIPPED | xbyte_engine.yaml:81 ("only to $1FF"); grep 1F8 = 0 | |
| 1 | REP "No branches" (68,97) | SHIPPED | pasm2/concepts/rep_instruction.yaml:65,82,85 (any branch within block cancels REP) | |
| 1 | REP and _RET_ sourced (:160) | SHIPPED | rep_instruction.yaml:144,213 (interpreter op_quna/mul_mod; "No bench run") | |
| 1 | CORDIC stall (cordic.yaml:142) | SHIPPED | architecture/cordic.yaml:133-134,136-139; grep "pipeline full" = 0 | |
| 1 | HUBSET framing (hubset.yaml 20,25-26) | SHIPPED | pasm2/hubset.yaml description ("selects the circuit to configure, by its top bits") | |
| 1 | GETRND true random / cryptographic | SHIPPED | language/spin2/methods/getrnd.yaml:4,14,100-104; grep cryptograph (all KB) = 0 | class sibling pasm2/concepts/special_registers.yaml:72 "true-random seeded at start-up" still loose (see notes) |
| 1 | COGINIT resets (sysregs index 145,157,265-266; dira-dirb:112) | SHIPPED* | architecture/system-registers/complete-system-registers-index.yaml:135-136,149,255-257; dira-dirb-registers.yaml:109,140 | plan: not documented until arm I; EF-113 applied, "Not documented" kept for DIRB / D[5]=1 |
| 1 | TRGINT1..3 / STALLI (12,29) | SHIPPED* | pasm2/trgint1.yaml:13-15,22-24; trgint2.yaml:13-15,23-25; trgint3.yaml:13-15,23-25 | plan: stay until arm H; EF-112 applied to trgint1 (held until ALLOWI); 2/3 say not measured and keep "Parallax's documents give". Assembly master = section 13 |
| 2 | CP-031 branch units | SHIPPED | engineering/ingestion/external-sources/compiler-verification/COMPILE-PROOFS.md:1278; proofs/cp-031-branch-pasm-only.spin2, cp-031-branch-object.spin2 (+.lst,.bin) | |
| 2 | CP-032 PTR expressions | SHIPPED | COMPILE-PROOFS.md:1368-1411 (161,141,17F,15F,103,12C,19F,160,170, $8003E8, $B003E8 all present); proofs/cp-032-ptr-expressions.spin2 | ptra++[16]=160 edge present |
| 2 | CP-033 TESTB/BITx + both refusals as separate files | SHIPPED | COMPILE-PROOFS.md:1413; proofs/cp-033-testb-bitx.spin2, cp-033-reject-bitl-wc.spin2, cp-033-reject-testb-wcz.spin2; errors recorded at :1430,:1438 (exit status 1) | |
| 2 | Programs versioned beside records | SHIPPED | the 7 proofs/cp-031..033 .spin2 files exist and are tracked | |
| 3 | branch_addressing `offset_units` by form | SHIPPED | pasm2/concepts/branch_addressing.yaml:68-113 | |
| 3 | CALLD cell + line 16 | SHIPPED* | branch_addressing.yaml:15,102-113 (EF-106 at :114,:240) | plan said "not yet proven until bench"; arm A answered; PB/PTRA/PTRB marked Not documented |
| 3 | Footer: Spin2 object-offset rule + hub_address_resolution link | SHIPPED | branch_addressing.yaml:231; target key language/spin2/integration/spin2-pasm2-integration.yaml:398 | |
| 3 | `##` S-branch statements (none until arm B; then line or trap) | SHIPPED* | branch_addressing.yaml:92-99 (augmented_s_branch, backward_djnz trap, write_around); 47/47 S-branch files carry a "Backward ##" anti-pattern, EF-107 and CP-056 | arm B answered: cog misses, hub lands |
| 3 | 43 S-branch files gain unit line + link | SHIPPED | count: 47 files contain `concepts/branch_addressing.yaml`; 47 contain "times four"; 47 contain "whole instructions" (4 prior carriers + 43) | grep -l / xargs |
| 3 | tjs/tjnf/tjns "20-bit signed" reconciled with arm B | SHIPPED* | pasm2/tjs.yaml:16-18,53 (18-bit as assembled; Parallax's 20-bit statement kept as "also give"); same in tjnf, tjns | |
| 3 | loc.yaml:13 unit | SHIPPED | pasm2/loc.yaml:14,19 | |
| 3 | addressing_modes `ptr_expression_encoding` | SHIPPED | pasm2/concepts/addressing_modes.yaml:104-155 (layout, widths, 00000=16, forms, augmented :148-153, source :155) | |
| 3 | setq_block_ops `ptrx_with_block_transfers` | SHIPPED | pasm2/concepts/setq_block_ops.yaml:128-139 (source EF-067) | |
| 3 | ...linked from the errata entries | PARTIAL | key at setq_block_ops.yaml:128 exists; `grep -rln ptrx_with_block_transfers KB` = setq_block_ops.yaml only; errata block setq_block_ops.yaml:19-30 and architecture/silicon_errata.yaml:39 do not reference it | task #448 said "linked from the E1 entry"; CLOSED line does not record dropping it |
| 3 | rep_instruction.yaml REP-in-hub link | SHIPPED | pasm2/concepts/rep_instruction.yaml:217 (related: cog_hub_execution.yaml) | |
| 4 | Q's life in special_registers.yaml | SHIPPED | pasm2/concepts/special_registers.yaml:42-70 (written_by, supplied_to, persistence, across_bytecodes, interruption, read_back); sources :148 | |
| 4 | Q links from setq,setq2,rdlut,getxacc,xoro32,crcnib,qdiv,qfrac,qrotate,coginit,muxq | SHIPPED | 11 of 11 files contain special_registers.yaml (grep -c = 2 each) | |
| 4 | alti.yaml `src_operand` mask sizes + control codes | SHIPPED | pasm2/alti.yaml:35-84; sources :85-90 | |
| 4 | testb.yaml names shared opcode | SHIPPED | pasm2/testb.yaml:45,48 (CP-033) | |
| 4 | 8 bit* files link testb / CP-033 | SHIPPED | bitl, bith, bitc, bitnc, bitz, bitnz, bitrnd, bitnot each match testb.yaml or CP-033 (8 of 8) | |
| 4 | Skip & JMP statements | SHIPPED* | pasm2/concepts/instruction_skipping.yaml:108 (pattern shifted per instruction encountered), :116-117 (SKIPF through relative branches), :118 ("Not documented: what else a plain JMP does") | no JMP-specific shift sentence; task #449 text told the agent to go no further than SD:789/:891 and mark the rest not documented |
| 4 | Edge: Q silent on XBYTE until arm G | SHIPPED* | special_registers.yaml:66 across_bytecodes backed by EF-111 in its sources | arm G done |
| 5 | Compressed-index formula + worked example | SHIPPED | architecture/xbyte_engine.yaml:153-170, :215 | $5C->$15C, $F3->$1A5 |
| 5 | Return to $1FF does not pop; INT:2950 = next return | SHIPPED | xbyte_engine.yaml:80-84 | |
| 5 | XBYTE guide difference listed in section 13 | SHIPPED | engineering/planning/P2KB-CONTRACT-GAPS-MANUAL-REACH.md:22-23 | section 13 out of scope; row exists |
| 6 | hubset `operand_modes` table | SHIPPED | pasm2/hubset.yaml operand_modes (%0000,%0001,%0010,%0100,%1; unassigned = Not documented) | %0100 filter row added beyond plan (task #452) |
| 6 | %0010 row points to hub.yaml L/W/D | SHIPPED | hubset.yaml %0010 detail -> architecture/hub.yaml (write_protection); hub.yaml:39-53 | |
| 6 | `prng_seeding` | SHIPPED | hubset.yaml `prng_seeding:` ({1'b1,D[30:0]}, boot seeding, distribution) | |
| 6 | event_system `event_clearing` | SHIPPED | architecture/event_system.yaml:66-160 (events 0-15), source :67-71 | |
| 6 | QMT row from SD:2209 not manual :3367 | SHIPPED | event_system.yaml:155-159 | |
| 6 | QMT manual slip recorded in SOURCE-ERRATA | SHIPPED | engineering/ingestion/SOURCE-ERRATA.md:109,712 (E-024) | |
| 6 | Links from 63 event instruction files | SHIPPED | count 63 of 63 contain architecture/event_system.yaml (poll* + wait* minus waitx + 32 event jumps) | |
| 6 | getbrk state codes + 16 trap bits | SHIPPED | pasm2/getbrk.yaml:14-43, source :66 | P2D typo not mentioned; Silicon Doc is the citation |
| 6 | Cog-start clearing: only ATN, INT, QMT, XRL | SHIPPED | event_system.yaml:77-78 and per-row cleared_on_cog_start | |
| 7 | smart_pins `z_register.reset_preload` | SHIPPED | architecture/smart_pins.yaml:465-495 (ADC :492-493, USB :494 Not documented), source :467 | |
| 7 | Async TX `buffering` | SHIPPED | smart-pin-11110-...yaml:22-26 | |
| 7 | Wrap sentence on 11 files | SHIPPED | count 11 of 11 match "wraps within" (dirh,dirl,dirc,outh,outl,outc,outnc,outnot,outrnd,outz,outnz) | |
| 7 | Reading a driven pin (3 clocks old) | SHIPPED | architecture/io_pin_timing.yaml:90-91,114-115 | |
| 7 | CORDIC overwrite rule | SHIPPED | architecture/cordic.yaml:136-139, EF-053 :39 | |
| 7 | New pixel_mixer.yaml (formula, Table 13, seven clocks) | SHIPPED | pasm2/concepts/pixel_mixer.yaml:23,105 | Table 13 audited per task #454 CLOSED |
| 7 | Six pixel files point to it | SHIPPED | setpix, setpiv, mixpix, addpix, mulpix, blnpix (6 of 6) contain pixel_mixer.yaml | |
| 7 | rgbsqz bit rule; D[31] only after check | SHIPPED* | pasm2/rgbsqz.yaml:13-16 (D[31] Not documented) | |
| 7 | rgbexp bit rule | SHIPPED | pasm2/rgbexp.yaml:13-14 | |
| 7 | crcbit bit rule | SHIPPED | pasm2/crcbit.yaml:13-15 | |
| 7 | crcnib bit order (arm O) | SHIPPED* | pasm2/crcnib.yaml:19,22 (EF-119) | |
| 7 | rdlut/wrlut/lookup_ram PTRx scale (arm N) | SHIPPED* | pasm2/rdlut.yaml:36-39; wrlut.yaml:36-39,46; architecture/lookup_ram.yaml:119-132 (EF-118) | |
| 8 | aliases on interrupts.yaml and io_pin_timing.yaml | SHIPPED | `grep -c '^aliases:'` = 1 each; io_pin_timing.yaml:12-34; interrupts.yaml:15-19 | |
| 8 | 22 interrupt-control files link interrupts.yaml | SHIPPED | 22 of 22 | |
| 8 | 40 pin files link io_pin_timing.yaml | SHIPPED | 40 of 40 | |
| 8 | BRK, COGBRK, GETBRK -> debug_interrupt.yaml | SHIPPED | 3 of 3 | |
| 8 | Same treatment for sprint-added files | SHIPPED | aliases: in pixel_mixer.yaml, architecture/cog_state.yaml, architecture/streamer/colorspace-and-dvi.yaml, pasm2/concepts/instruction_encoding_key.yaml | |
| 8 | Verify: aliases resolve, ranking, live probe | SHIPPED | CLOSED #463 and #467 (export lines 485, 520) | live ranking taken from CLOSED line, not re-run |
| 9 | Campaign folder + RUN-SHEET.md | SHIPPED | engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-kb-contract-gaps/{RUN-SHEET.md,RESULTS.md,tests/,prototypes/} | |
| 9 | Program 1 and Program 2 as .spin2 | SHIPPED | tests/test-contract-gaps-p1-instruction-flow.spin2, ...p2-cog-lifecycle.spin2 (+p3, p4 added) | |
| 9 | Rig rules: RIG FAIL control | SHIPPED | grep -c "RIG FAIL": p1 28, p2 17, p4 1, p3 0 | |
| 9 | Rig rules: worker cog under supervisor timeout | AMBIGUOUS | literal "timeout" absent from the 4 .spin2 (grep -c = 0); task #443 CLOSED mentions "hung -> NO READING" | I did not read the supervisor code path |
| 9 | Each .spin2 tracked; prototypes tracked | SHIPPED | git ls-files lists 3 prototypes + 4 tests/*.spin2 + RESULTS + RUN-SHEET | logs git-ignored by design |
| 9 | Arm A accepted EF | SHIPPED | engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md:1926 (EF-106) | |
| 9 | Arm B | SHIPPED | P2-EMPIRICAL-FINDINGS.md:1938 (EF-107) | |
| 9 | Arm C | SHIPPED | :1949 (EF-108) | |
| 9 | Arm D | SHIPPED | :2079 (EF-123) | |
| 9 | Arm E | SHIPPED | :1959 (EF-109) | |
| 9 | Arm F | SHIPPED | :1976 (EF-110) | |
| 9 | Arm G | SHIPPED | :1987 (EF-111) | |
| 9 | Arm H | SHIPPED | :1994 (EF-112) | |
| 9 | Arm I | SHIPPED | :2001 (EF-113) | stack-after-COGINIT cause stated unestablished |
| 9 | Arm J | SHIPPED | :2012 (EF-114) | |
| 9 | Arm K | SHIPPED | :2019 (EF-115) | |
| 9 | Arm L | SHIPPED | :2026 (EF-116) | |
| 9 | Arm M | SHIPPED | :2037 (EF-117) | |
| 9 | Arm N | SHIPPED | :2044 (EF-118) | |
| 9 | Arm O | SHIPPED | :2051 (EF-119) | EF-120..122 are extras from p3/p4 |
| 9 | "Closes" cells fed | SHIPPED | EF-109 instruction_skipping.yaml:91; EF-108/110/123 architecture/cog_state.yaml:88,121,140,159; EF-115/116/117 architecture/cordic.yaml:57,104; EF-114 io_pin_timing.yaml, smart_pins.yaml, cog_state.yaml; EF-107 in 47 S-branch files; EF-106 branch_addressing.yaml:114,240, calld.yaml | |
| 9 | VERIFICATION-OPPORTUNITIES updated | SHIPPED | hardware-verification/VERIFICATION-OPPORTUNITIES.md:82-91 (VO-J-037..046) | |
| 9 | Punch list items 14, 15 | SHIPPED | CLOSED #465 states sent on, item 16 new | punch-list file not re-read |
| 9 | Prototype traps carried into run sheet | SHIPPED | CLOSED #443 (arms E/I take hub addresses from Spin2) | not re-read in code |
| File table | architecture/cog_state.yaml (section 11) | SHIPPED | file exists, aliases: 1 | existence only |
| File table | certification gate script + wiring | SHIPPED | CLOSED #442 (validate-dod-release 32 checks incl. YAML Certification Record) | section 12 out of scope |
| File table | cert rows for touched files | SHIPPED | each of ~44 named KB files has >= 1 row in engineering/operations/YAML-CERTIFICATION-RECORD.md (loop found 0 missing) | group rows (47/63/62) not enumerated; gate passes per CLOSED lines |
| File table | CP-031..033 | SHIPPED | see section 2 rows | |
| File table | SOURCE-ERRATA (QMT slip) | SHIPPED | SOURCE-ERRATA.md:109,712 | |
| Design | pixel_mixer.yaml canonical home | SHIPPED | pasm2/concepts/pixel_mixer.yaml; 6 pointers | |
| Design | CALLD cell + branch_addressing.yaml:16 | SHIPPED* | branch_addressing.yaml:15,102-113 | plan condition (bench answers) fulfilled |
| Design | Directive marker / bits fields: no change | SHIPPED | nothing to do | |

## Non-SHIPPED and watch items
1. PARTIAL (section 3): `ptrx_with_block_transfers` is not linked from the errata entries. Key at KB/language/pasm2/concepts/setq_block_ops.yaml:128; the errata block there (:19-30, `intervening_altx_augs_augd_cancels_ptrx_block_delta`) and KB/architecture/silicon_errata.yaml:39 never name it. Task #448 asked for the link; no deviation recorded.
2. AMBIGUOUS (section 9): supervisor timeout. The word "timeout" is absent from all four campaign .spin2 files; behaviour is only attested by task #443's CLOSED line.
3. SHIPPED* kept for review: section 4 plain-JMP wording (instruction_skipping.yaml:108,118): bounded by task #449 instruction, no JMP-specific sentence.
4. Sourcing gaps in served text:
   - KB/architecture/hub.yaml:239-251 memory_map has no source field in-block (execution_modes.yaml:50 carries the SD table citation).
   - KB/language/pasm2/concepts/special_registers.yaml:72 "true-random seeded at start-up": uncited, loosely worded, same class as the fixed GETRND defect.
5. Relied on CLOSED lines, not file reads: punch-list items 14/15/16, run-sheet trap handling, live p2kb_find ranking, certification-gate pass.
