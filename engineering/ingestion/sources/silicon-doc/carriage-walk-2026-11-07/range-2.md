# Silicon Doc walk, range 2: SD:505-1197

Source: `engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt` (SD). KB root: `deliverables/ai/P2/` (paths below are relative to it). The range carries reviewer marginalia (SD:509, :515, :519, :528, :532-533, :548-552, :599, :603, :607); these are not source facts and are not rowed.

## Sections

| SD line | Heading | Disposition |
|---|---|---|
| 505 | REGISTER INDIRECTION (ALTS/ALTD/ALTR/ALTB, nibble/byte/word ALTxx, ALTI, SETS/SETD/SETR) | Well carried per-instruction. ALTI mask/control tables IN-PLAN §4. `register_indirection.yaml` ALTI entry covers only the execute form (PARTIAL). |
| 677 | BRANCH ADDRESSING | Encodings all match. Units and S-branch range IN-PLAN §3. The cog/hub `#`, `#\`, `#@` worked table is carried as rules only (PARTIAL). `branch_addressing.yaml` misstates EXECF order (MISMATCH). |
| 753 | INSTRUCTION REPEATING | Carried. Hub hidden jump carried on hub pages, but `rep_instruction.yaml` timing says "zero overhead" unscoped (MISMATCH). "No branches" wording IN-PLAN §1. |
| 778 | INSTRUCTION SKIPPING (incl. Special SKIPF Branching Rules, SD:887) | Very well carried (`instruction_skipping.yaml`, `skipf_branching.yaml`). |
| 895 | BYTECODE EXECUTION (XBYTE) | Mostly carried. Flags and trigger IN-PLAN §1, no-pop and compressed formula IN-PLAN §5. The `%x` legend is wrong for smaller tables, "routines stored in LUT" is wrong, and the single-step method is missing. |
| 1179 | SETQ CONSIDERATIONS | Q persistence and the shield are IN-PLAN §4 / carried. `special_registers.yaml` says Q is read by GETQX/GETQY (MISMATCH). The MUXQ readback idiom is NOT-CARRIED. The CRCNIB interrupt-protection reason is PARTIAL. |

## Ledger

| SD lines | Fact (one line) | Contract/Mechanism | YAML home (file:line) or NOT-CARRIED | Disposition | Note (quotes, searches) |
|---|---|---|---|---|---|
| 510, 513 | ALTS/ALTD/ALTR sum D[8:0]+S/#[8:0] and substitute into next S / D / result address | Contract | language/pasm2/alts.yaml:5, altd.yaml:5, altr.yaml:5; concepts/register_indirection.yaml:16,29,42 | MATCH | "(Src + Dest) & $1FF" |
| 513 | Result register address is normally the D field | Contract | altr.yaml:5 | MATCH | "The Result address is the Dest address by default" |
| 516 | Substitution happens in the pipeline; program code unchanged | Contract | alts.yaml:20, altd.yaml:20, altr.yaml:20 | MATCH | "occurs in the instruction pipeline only; code is not altered" |
| 518-520 | S[17:9] sign-extended and added to D (index update); 9-bit #S leaves D unchanged | Contract | alts.yaml:40; register_indirection.yaml:91-96 | MATCH | "Dest is post-adjusted by the auto-indexer value; the sign-extended Src[17:9]" |
| 522-530 | ALTS/ALTD/ALTR base+index examples (MOV OUTA,0 / MOV 0,INA / XOR INA,INB) | Contract | register_indirection.yaml:18-53 | MATCH | Equivalent examples with `0-0` |
| 534-543 | S/# may be omitted; assembler sets `#0`, register holds full address | Contract | alts.yaml:15,34 (enc `101 ... 000000000`); altd.yaml:15,34; altr.yaml:15,34 | MATCH | "In syntax 2, Dest serves as the full value" |
| 546, 554-560 | ALTB sums D[13:5]+S[8:0] into next D; bit number from D[4:0]; with/without S | Contract | altb.yaml:5; register_indirection.yaml:76-82 | MATCH | "(Src + Dest[13:5]) & $1FF ... Dest[4:0] is the bit ID" |
| 563 | ALTxx nibble/byte/word modify S or D plus N of next instruction; usable with/without S | Contract | altsn.yaml:5, altgn.yaml:17, altsb.yaml:5, altgb.yaml:5, altsw.yaml:5, altgw.yaml:5 | MATCH | "Dest and Num values ... changed to Dest[2:0]" |
| 563, 568-596 | Shortened-syntax aliases: `SETNIB S/#`=`SETNIB 0,S/#,#0`, `GETNIB D`=`GETNIB D,0,#0`, etc. | Contract | setnib.yaml:24,34; getnib.yaml:26,36; setbyte.yaml:24; getbyte.yaml:27; rolnib/rolbyte/setword/getword/rolword syntax_variants | MATCH | Encodings show zero fields, e.g. `EEEE 1000000 00I 000000000 SSSSSSSSS` |
| 567-596 | Index splits: nibble [11:3]/[2:0], byte [10:2]/[1:0], word [9:1]/[0]; ALTSx→D field, ALTGx→S field | Contract | altsn.yaml:5; altgn.yaml:17; altsb.yaml:5; altgb.yaml:5; altsw.yaml:5; altgw.yaml:5 | MATCH | |
| 601-608 | ALTI: inc/dec three 9-bit fields, substitute them into S/D/R, or substitute D[31:18] for full instruction substitution | Contract | alti.yaml:5; register_indirection.yaml:55-70 | PARTIAL / IN-PLAN §4 | alti.yaml describes all three roles; register_indirection.yaml:57-59 reduces ALTI to "Substitute next instruction entirely / Execute instruction from exec_reg" (one mode only) |
| 610-626 | ALTI S/# layout `%rrr_ddd_sss_RRR_DDD_SSS`; mask sizes 000=9 bits ... 111=2 LSBs (looped buffers) | Contract | alti.yaml:5 | IN-PLAN §4 | alti.yaml gives the layout and range "from unlimited 9-bit (000) to 2-bit (111)" but no row table; §4 adds `src_operand` |
| 628-650 | ALTI %RRR/%DDD/%SSS control codes (incl. 001 = result write cancelled, 101 = execute D) | Contract | NOT-CARRIED as table (alti.yaml:5 summary only) | IN-PLAN §4 | grep `looped buffer`, `writing is cancel`, `%RRR` returned only alti.yaml:5 |
| 655-659 | ALTI examples `#%111_111` and `inst,#%101_100_100` = `ALTI inst` | Contract | alti.yaml:58-63; register_indirection.yaml:110-114 | MATCH | "execute inst; same as ALTI inst, #%101_100_100" |
| 662-666 | SETS/SETD/SETR copy S[8:0] into D[8:0] / D[17:9] / D[27:19] | Contract | sets.yaml description; setd.yaml result; setr.yaml result | MATCH | "The Result field [27:19] of template Dest is set to Src[8:0]" (setr parameter text says "copied to the D field": copy slip, see note) |
| 669-674 | Self-modified register needs two intervening instructions before execution | Contract | sets.yaml, setd.yaml, setr.yaml description | MATCH | "it is necessary to elapse at least two instructions before executing the modified register" |
| 679-684 | JMP/CALL/CALLA/CALLB D use D[19:0] as absolute; encodings `1101011 CZ0 ... 0001011xx` | Contract | jmp.yaml:5; call.yaml:64; calla.yaml:5; callb.yaml:23; branch_addressing.yaml:34-37 | MATCH | "Full 20-bit addressing"; encodings identical |
| 686-688 | JMPREL: cog PC+=D[19:0], hub PC+=D[17:0]<<2; #D is positive 9-bit | Contract | jmprel.yaml:4,13-14,21 | MATCH | "For cogex, PC += D[19:0]. For hubex, PC += D[17:0] << 2"; pattern `D/#0..511` |
| 690 | S-branches: register S = absolute S[19:0]; #S = sign-extended 9-bit, whole instructions (<<2 in hub), -256..+255 relative to next instruction | Contract | tjs.yaml:9-16 (carried); djnz.yaml:8-17 and ~42 siblings lack it | IN-PLAN §3 | §3 "43 S-branch pages gain one line" |
| 692-709 | S-branch encodings incl. Jevent `00000VVVV` / JNevent `00001VVVV` | Contract | callpa.yaml:21, callpb.yaml:19, calld.yaml:74, djf.yaml:4, tjv.yaml:36, jint.yaml:4, jnint.yaml:17, jse1.yaml:4, jnqmt.yaml:20 | MATCH | spot-checked bit patterns match |
| 711-718 | 20-bit immediate JMP/CALL/CALLA/CALLB/CALLD/LOC, R=1 relative, R=0 absolute | Contract | jmp.yaml:10,24; call.yaml:58; calla.yaml:10; callb.yaml:28; calld.yaml:68; loc.yaml:4,13 | MATCH (units IN-PLAN §3) | "If R = 1 then PC += A, else PC = A. "\" forces R = 0." Units: §3 / CP-031 |
| 720 | Relative is default for cog→cog and hub→hub; absolute forced by assembler when crossing domains | Contract | branch_addressing.yaml:21,32,98 | MATCH | "Crossing between cog and hub is always absolute; the assembler forces it" |
| 722 | `\` after `#` forces absolute | Contract | branch_addressing.yaml:32; jmp.yaml:24 | MATCH | |
| 724 | `@label` returns the hub address of a label defined under ORG | Contract | branch_addressing.yaml:32 | MATCH | "@label is the hub address of a label defined under ORG" |
| 728-751 | Worked table: 16 `#`/`#\`/`#@`/`#\@` cases cog↔hub with encodings (e.g. hub `JMP #@cog` = hub-to-hub relative `$FD9FEFF4`) | Contract | branch_addressing.yaml:11-32 (rules only) | PARTIAL | grep `FD9FFFFC`, `FD801000`, `FD9FEFF4`, `#\\@` found only spin2-pasm2-integration.yaml:359-363 usage. The rules are present, but the non-obvious case "`#@cog` from hub code is relative hub-to-hub" is not stated |
| 755-757 | REP {#}D,{#}S: D[8:0] instructions, S[31:0] times | Contract | rep.yaml:12-13; rep_instruction.yaml:15-16 | MATCH | |
| 759 | D[8:0]=0 repeats nothing; S=0 repeats forever | Contract | rep.yaml:12-13; rep_instruction.yaml:103 | MATCH | "If S = 0, repeat instructions infinitely. If D[8:0] = 0, nothing repeats." |
| 761-771 | `REP #1,##1000` example; `REP @.end,reps` assembler-counted block | Contract | rep_instruction.yaml:24,34-44,124-128 | MATCH | |
| 773 | REP in hub works via a hidden jump to the top each iteration | Contract (timing) | concepts/cog_hub_execution.yaml:32-34; hubexec.yaml:31; execution_modes.yaml:83; rep_instruction.yaml:83-84,106 | MISMATCH | Hub pages match. rep_instruction.yaml:83-84 states "Subsequent iterations: Zero overhead / Total cycles: (block_cycles × count) + 2" unscoped, false in hub. §3 adds only a link |
| 775 | Any branch in the block cancels REP | Contract | rep.yaml:22; rep_instruction.yaml:68,95,97 | IN-PLAN §1 | rep.yaml "Branches within block cancel REP immediately" matches; :68,:97 wording is §1's REP row |
| 775 | Interrupts ignored during REP looping | Contract | rep.yaml:19; rep_instruction.yaml:70,102 | MATCH | |
| 780 | Skip any of the next 32; SKIP cancels (2-clock NOP); SKIPF leaps (no penalty) in cog/LUT; main code only | Contract | instruction_skipping.yaml:12-17 | MATCH | |
| 784-786 | SKIP / SKIPF (PC steps 1..8, cog/LUT only) / EXECF (D[9:0] jump, D[31:10] SKIPF) | Contract | skip.yaml:12; skipf.yaml:12; execf.yaml:9; instruction_skipping.yaml:36-54 | MATCH | |
| 789 | Pattern LSB-first, 1=skip; captured then shifted right per instruction encountered | Contract | instruction_skipping.yaml:66-84; skipf_branching.yaml:13-14 | MATCH (JMP case IN-PLAN §4) | |
| 791 | Unskipped CALL/CALLPA/CALLPB runs nested subroutines normally; skip resumes after RET | Contract | instruction_skipping.yaml:85; skipf_branching.yaml:85 | MATCH (CALLA/B/D IN-PLAN §9 arm E) | |
| 791 | ISR executes normally during a skip sequence; skip resumes after | Contract | instruction_skipping.yaml:117; skipf_branching.yaml:82 | MATCH | |
| 793 | SKIP works in hub and cog/LUT; SKIPF/EXECF only cog/LUT (FIFO gives only next instruction) | Contract | skipf_branching.yaml:16; instruction_skipping.yaml:178 | MATCH | |
| 795-803 | SKIP #%010110 example | Contract | instruction_skipping.yaml:27-31 (own example) | MATCH | Equivalent LSB-first example |
| 806-853 | 'addr' sequence: 36 permutations; pattern %001_110_110; SKIP shows NOPs, SKIPF steps | Contract | skipf_branching.yaml:65-77; instruction_skipping.yaml:172 | MATCH | |
| 856 | SKIPF in hub exec reverts to SKIP behavior | Contract | instruction_skipping.yaml:40,178; skipf_branching.yaml:37 | MATCH | |
| 858-861 | `_RET_ SKIP/SKIPF` branches before skipping (PUSH #addr idiom) | Contract | skipf_branching.yaml:27-31 | MATCH | |
| 864 | EXECF = JMP + SKIPF at once: jump to D[9:0], then skip by D[31:10] | Contract | execf.yaml:9; instruction_skipping.yaml:54,165; skipf_branching.yaml:25; branch_addressing.yaml:84-86 | MISMATCH | Four pages match. branch_addressing.yaml:84 "Execute fast - skip instructions then branch" and :86 "Load skip pattern, execute, then branch" reverse the order |
| 866-871 | EXECF bytecode-interpreter loop; REP #1,#8 / PUSH pre-stuffs stack | Contract | skipf_branching.yaml:55-63 | MATCH | |
| 874 | Software loop 2+3+4 = 9 clocks; with `_RET_` 2-clock routine 13 clocks; XBYTE 8 | Contract (timing) | xbyte_engine.yaml:275-281 | PARTIAL | 9 and 8 carried; the 13-clock figure (the `_RET_` costs 4) is not stated; grep `13 clocks` in concepts/xbyte |
| 876-881 | SKIPF/EXECF must cancel when the first instruction is skipped (LSB=1) or the 8th in a row | Contract (timing) | instruction_skipping.yaml:40; skipf_branching.yaml:39 | MATCH | |
| 883-885 | SKIP is compatible with REP; SKIPF only if every pattern gives the same count | Contract | instruction_skipping.yaml:106-108; skipf_branching.yaml:90-92 | MATCH | |
| 889 | In SKIPF, CALL/CALLPA/CALLPB # addresses must be absolute when the next instruction may be skipped; CALL `#\`; registers OK | Contract | instruction_skipping.yaml:112; skipf_branching.yaml:86 | MATCH | EF-092 cited |
| 891 | SKIPF works through immediate-relative branches; after an absolute branch (#\, reg, RET) the first instruction must not be skipped | Contract | instruction_skipping.yaml:113; skipf_branching.yaml:87-88 | MATCH | |
| 897 | XBYTE runs on RET/_RET_ to $1FF | Contract | xbyte_engine.yaml:64,248 | IN-PLAN §1 | :248 "RET to $1F8..$1FF" is §1's XBYTE trigger row |
| 897 | Such a return does not pop the stack | Contract | xbyte_engine.yaml (absent; :138 mentions demo comment) | IN-PLAN §5 | |
| 897 | Overhead 6 clocks; min loop 8 with `_RET_` 2-clock routine | Contract (timing) | xbyte_engine.yaml:12,276,281 | MATCH | |
| 902-961 | Table 8 clock-by-clock: RFBYTE, SKIPF #0 cancels prior pattern, PA←bytecode ($1F6), RDLUT, EXECF, PB←GETPTR ($1F7), MODCZ, flush, reload | Mechanism (PA/PB/cancel = contract) | xbyte_engine.yaml:17-57,215-224 | MATCH (flag row IN-PLAN §1) | Clock 1 "the last clock of the RET" is omitted (mechanism). :42 "set C,Z from bytecode" is §1 |
| 963 | LUT table = EXECF longs: 10 LSBs a cog/LUT jump address, 22 MSBs the SKIPF pattern; routines run in cog/LUT | Contract | xbyte_engine.yaml:201-213,228; skipf_branching.yaml:96 | MISMATCH (minor) | :201-213 and :228 match ("Must be in COG or LUT RAM"). :8 "Executes bytecode routines from LUT" and :14 "routine_storage: LUT RAM (512 longs)" say the routines live in LUT; the LUT holds the table |
| 965 | Start XBYTE with `_RET_ SETQ {#}D`, top of stack $1FF | Contract | xbyte_engine.yaml:59-74 | MATCH | |
| 967 | Further `_RET_ SETQ` changes the mode for later bytecodes | Contract | xbyte_engine.yaml:88-94; setq.yaml:24 | MATCH | |
| 969 | `_RET_ SETQ2 {#}D` changes the mode for the next bytecode only | Contract | xbyte_engine.yaml:95-100 | MATCH | "applies to exactly the next bytecode, after which XBYTE automatically reverts" (arm G §9 for Q) |
| 973-1042 | Table 9: 256/compressed/128/64/32/16 mode patterns, LUT base, index | Contract | xbyte_engine.yaml:141-188 | MATCH (compressed formula IN-PLAN §5) | Pattern strings and index formulas match row by row |
| 973-1042 | Meaning of `%x` in the patterns | Contract | xbyte_engine.yaml:115-119 | MISMATCH (minor) | Legend: "%x = mode-operand bit 1 ... in the smaller tables bit 1 is the index-form selector". In `%AAxx0010F` the x bits are bits 6:5, in `%AAAx1010F` bit 5, in `%AAAAx100F` bit 4 (don't-care base bits). Bit 1 is the selector there, not an x. Only in `%A000000xF` is x bit 1 |
| 998-1001 | Compressed mode: b[7:4] < %BBBB uses b[7:0]; else b[7:4]-%BBBB | Contract | xbyte_engine.yaml:149-156 | IN-PLAN §5 | :154-155 is vaguer: "Use compressed index" |
| 1044 | Compressed mode is useful when the PA bytecode is an operand | Contract | xbyte_engine.yaml:129, 307 | PARTIAL | Stated for the high-bits forms, not for compressed |
| 1046-1057 | %F bit 0: C,Z ← bits 1,0 of the bytecode index | Contract | xbyte_engine.yaml:190-198 | MATCH | "c_flag: Bytecode index bit 1 / z_flag: Bytecode index bit 0" |
| 1060-1063 | `PUSH #$1FF` / `_RET_ SETQ #$100` start sequence | Contract | xbyte_engine.yaml:64,247-249 | MATCH | |
| 1067-1134 | XBYTE demo: SETQ2 #$FF LUT load, RDFAST, relative branch bytecode via RFVARS + ADD PB + RDFAST | Contract (example) | xbyte_engine.yaml:237-272 (other examples) | PARTIAL | The relative-branch-bytecode pattern (rfvars pa / add pb,pa / _ret_ rdfast #0,pb) is not carried; grep `rfvars` in xbyte_engine.yaml found nothing |
| 1137-1177 | Single-stepping XBYTE needs a software emulation: stack stuffed with byteloop, 21-NOP landing strip for a trailing skip pattern, RFBYTE PA / GETPTR PB / RDLUT / EXECF | Contract | xbyte_engine.yaml:315 | NOT-CARRIED | :315 says only "trace_mode: Can single-step bytecodes". grep `landing strip`, `21-NOP`, `single-step.*XBYTE` found nothing |
| 1150 | The bottom hardware-stack value is copied on each RET (underflow repeats the bottom) | Contract | concepts/stack_operations.yaml:60,265 | MATCH | "Popping more than was pushed returns the bottom entry again" |
| 1181-1187 | Q persists until XORO32 / RDLUT / GETXACC / CRCNIB / COGINIT, QDIV, QFRAC, QROTATE without SETQ | Contract | NOT-CARRIED as a list | IN-PLAN §4 | |
| 1181 | SETQ/SETQ2 write Q and are meant to precede a companion instruction | Contract | concepts/special_registers.yaml:41-47 | MISMATCH | :44 "access: Via GETQX/GETQY after CORDIC", :46 "uses: CORDIC result retrieval". GETQX/GETQY read the CORDIC results, not Q; the source's only readback of Q is MUXQ (SD:1191-1194) |
| 1189 | CRCNIB reads and writes Q: protect the SETQ..CRCNIB sequence with STALLI/ALLOWI or a REP block (REP also shields debug interrupts) | Contract | crcnib.yaml:12; rep.yaml:19 | PARTIAL | crcnib.yaml: "Use 'REP #n,#1'+SETQ+CRCNIB..." with no reason and no STALLI/ALLOWI option; grep `STALLI` in crcnib/crcbit found nothing |
| 1191-1194 | Read Q: `MOV qval,#0` / `MUXQ qval,##$FFFFFFFF` | Contract | NOT-CARRIED | NOT-CARRIED | grep `MUXQ.*FFFFFFFF`, `qval`, `read Q`, `current Q`, `retrieve.*Q`, `readback` found nothing relevant; muxq.yaml:1-22 gives only the MUX semantics. Likely home: special_registers.yaml q_register or muxq.yaml |
| 1196 | SETQ/SETQ2 shield the next instruction from interrupts | Contract | concepts/setq_block_ops.yaml:207,277; event_interrupt_config.yaml:312 | MATCH (Q entry IN-PLAN §4) | "SETQ/SETQ2 shields the next instruction from interruption" |

Side note (not a range fact): `setr.yaml` parameter says Src[8:0] "is copied to the D field of Dest" while its own result line says [27:19]. This is a copy slip on a page in this range (SD:666 says D[27:19]).

## Findings

1. **MISMATCH: Q readback is misstated.** `language/pasm2/concepts/special_registers.yaml:44` says *"access: Via GETQX/GETQY after CORDIC, SETQ/SETQ2 for block ops"* and :46 *"uses: CORDIC result retrieval"*. SD:1181 says *"The SETQ and SETQ2 instructions write to the Q register"*, and SD:1191-1194 says *"It is possible to retrieve the current Q value by the following sequence: MOV qval,#0 / MUXQ qval,##$FFFFFFFF"*. GETQX/GETQY return CORDIC X/Y, not Q. An agent would write `GETQX` to read Q. §4 extends this page but does not name this line.
2. **NOT-CARRIED: MUXQ Q-readback idiom** (SD:1191-1194). Searches: `MUXQ.*FFFFFFFF`, `qval`, `read Q`, `current Q`, `retrieve.*Q`, `readback`. No hit. Homes: `special_registers.yaml` q_register, `muxq.yaml`.
3. **MISMATCH: EXECF order reversed.** `language/pasm2/concepts/branch_addressing.yaml:84` says *"Execute fast - skip instructions then branch"* and :86 says *"Load skip pattern, execute, then branch"*. SD:786 says *"jump to D[9:0] in cog/LUT and initiate SKIPF using D[31:10]"*, and SD:864 says *"performs a JMP and a SKIPF at the same time"*. With the YAML's order, the pattern would apply to the instructions after EXECF rather than at the target. `execf.yaml`, `instruction_skipping.yaml:54` and `skipf_branching.yaml:25` are right.
4. **MISMATCH: REP "zero overhead" stated unscoped.** `language/pasm2/concepts/rep_instruction.yaml:83-84` says *"Subsequent iterations: Zero overhead / Total cycles: (block_cycles × count) + 2"*. SD:773 says *"REP works in hub memory, as well, but executes a hidden jump to get back to the top"*. `cog_hub_execution.yaml:32-34` says it costs 13+ clocks per iteration. §3 adds only a link, which leaves the contradicting timing line in place.
5. **NOT-CARRIED: how to single-step XBYTE** (SD:1137-1177): the software emulation with the stack stuffed with `byteloop`, a 21-NOP landing strip for trailing skip patterns, and RFBYTE PA / GETPTR PB / RDLUT / EXECF. `architecture/xbyte_engine.yaml:315` says only *"trace_mode: Can single-step bytecodes"*, which implies native support. Searches: `landing strip`, `21-NOP`, `single-step.*XBYTE`, `XBYTE.*single`.
6. **MISMATCH (minor): XBYTE `%x` legend.** `architecture/xbyte_engine.yaml:117-119` says *"%x = mode-operand bit 1 ... in the smaller tables bit 1 is the index-form selector"*. In SD Table 9 (SD:1004-1042), `%AAxx0010F`, `%AAAx1010F` and `%AAAAx100F` place the x bits at bits 6:5, 5 and 4 (don't-care base bits), and bit 1 is a fixed 0/1 selector. Only `%A000000xF` (SD:988) has x at bit 1. The index_form_bit conclusion is right; the legend's definition of `%x` is wrong.
7. **MISMATCH (minor): XBYTE routines "in LUT".** `architecture/xbyte_engine.yaml:8` says *"Executes bytecode routines from LUT"* and :14 *"routine_storage: LUT RAM (512 longs)"*. SD:963 says the LUT holds the translation table, *"where the 10 LSBs are an address to jump to in cog/LUT RAM"*. The page's own :228 says *"Must be in COG or LUT RAM"*.
8. **PARTIAL contract rows worth carrying:** CRCNIB protection by STALLI/ALLOWI or REP, and why (SD:1189; `crcnib.yaml:12`). The cog/hub `#@` worked table (SD:728-751), in particular that hub-code `JMP #@cog` is hub-to-hub relative. The 13-clock EXECF loop figure (SD:874). The relative-branch bytecode pattern in the XBYTE demo (SD:1097-1099, :1109).

## Closure (task «#451», 2026-11-08)

YAML paths under `deliverables/ai/P2/`. Line numbers are those of the files after this task's edits. Ledger rows are named by their line in this file.

| Row (line) | Disposition | Closed by |
|---|---|---|
| 44 (SD:728-751) | CLOSED | `language/pasm2/concepts/branch_addressing.yaml:51-68` `cog_hub_immediate_cases`: all 16 cases with the encoded words, hub-code `JMP #@cog` stated as hub-to-hub relative ($FD9FEFF4) (SD:745). Confirmed at SD:728-751 |
| 48 (SD:773) | CLOSED against «#445», plus sweep | `language/pasm2/concepts/rep_instruction.yaml:75-77` no longer carries "Zero overhead" or "(block_cycles x count) + 2"; timing scoped to cog/LUT, hub "each repeat includes a hidden jump", total cycles "not documented here". The brief asks to state the hub cost as the 13+ clock hub-branch cost: **refuted as a statement**, no source gives the cost of the hidden jump (SD:773 and p2-documentation.txt:1733 say only "hidden jump"; the only 13+ figure is for a branch to a hub address, `cog_hub_execution.yaml:31`), so it stays "not documented here". Out-of-set REP sites fixed: `language/pasm2/idioms/loop-control.yaml:13,51-78`, `code-examples/flash-loader-case-study.yaml:57`, `language/pasm2/concepts/execution_modes.yaml:69,178`. `architecture/streamer/overview.yaml:26` "zero-overhead I/O operations" is the streamer, not REP: left (see the QUESTION in the task report) |
| 61 (SD:786, :864) | CLOSED (already fixed in the file) | `language/pasm2/concepts/branch_addressing.yaml:149-155` (EXECF: "Jump to a cog/LUT address and, at the same time, set a SKIPF pattern", PC = D[9:0], pattern D[31:10]); the lines 84 and 86 quoted in the row no longer exist. Sweep: `language/pasm2/concepts/instruction_skipping.yaml:10,14-15,51,54` said "jumps, then skips" / "jumps first, then initiates": now "at the same time" (SD:864 "at the same time"); `skipf_branching.yaml:7,25` already correct; `execf.yaml:9` (the description) said "Jump to D[9:0] … and set SKIPF pattern" without "at the same time", readable as jump-then-skip: now "and, at the same time, set the SKIPF pattern" (SD:864), and `branch_addressing.yaml:150` likewise; `execf.yaml:28` (`documentation_source`) now also cites the Silicon Doc INSTRUCTION SKIPPING sentence "performs a JMP and a SKIPF at the same time" (SD:864) |
| 72 (SD:963) | CLOSED | `architecture/xbyte_engine.yaml:6-10` (description), `:15-16` (`table_storage`, `routine_storage`), `:349` (`related_components.lut`): the LUT holds the translation table, routines run from cog or LUT RAM |
| 77 (SD Table 9, :973-1042) | CLOSED | `architecture/xbyte_engine.yaml:115-123` legend: x at bit 1 in `%A000000xF` and `%ABBBB00xF`, bits 6:5 in `%AAxx0010F`/`%AAxx0011F`, bit 5 in `%AAAx1010F`/`%AAAx1011F`, bit 4 in `%AAAAx100F`/`%AAAAx101F`, none in the 16 rows, where bit 1 is the selector. Correction to Findings item 6: the compressed row `%ABBBB00xF` (SD:994) also has x at bit 1, not only `%A000000xF`. `:125-142` index_form_bit and `:137-141`/`:150`: the "DEFINED. Documentary" status key removed; `exception_256` (one 256 row, the compressed row separate) and `bit1_note` restated |
| 83 (SD:1137-1177) | CLOSED | `architecture/xbyte_engine.yaml:323-339` `debugging`: `trace_mode` restated as no native single step documented, `breakpoints` not documented, `state_inspection` restated from Table 8, `single_step_emulation` carries the method step by step (scope: full 8-bit mode, F = 0, runs from cog or LUT) |
| 86, 88 (SD:1181, :1191-1194) | CLOSED against «#449» | `language/pasm2/concepts/special_registers.yaml:44-65` (q_register: GETQX/GETQY correction in `description`, MUXQ readback in `read_back` line 65 and `critical_behaviors`). Confirmed at SD:1181 and :1191-1194 |
| 87 (SD:1189) | CLOSED against «#449» | `language/pasm2/crcnib.yaml:18` (STALLI/ALLOWI or a REP block, and the reason) and `special_registers.yaml:64`. Confirmed at SD:1189 |
| 85 (SD:1181-1187) | CLOSED against «#449» | `special_registers.yaml:57-63` persistence list and `:114` |
| 30 (SD:601-608) | CLOSED | `language/pasm2/concepts/register_indirection.yaml:45-54` ALTI entry: three roles of syntax 1 plus syntax 2 (execute the register), codes left to `language/pasm2/alti.yaml` (task «#449» `src_operand`) |
| 31, 32 (SD:610-650) | CLOSED against «#449» | `language/pasm2/alti.yaml` `src_operand` (layout, mask sizes, %RRR/%DDD/%SSS codes) |
| 34 (SD:662-666) | CLOSED | `language/pasm2/setr.yaml:20-21` parameter now says "Result field of Dest" (the copy slip is fixed; the file was already corrected before this task) |
| 38 (SD:690) | CLOSED against «#448» (plan section 3) | S-branch units: `branch_addressing.yaml:89-99` (CALLD `:100-108`) |
| 63 (SD:874) | CLOSED | `architecture/xbyte_engine.yaml:307` `software_dispatch_minimum_loop`: 13 clocks, 8 with XBYTE |
| 68, 69, 78 (SD:897, :998-1001) | CLOSED against «#450» | trigger and no-pop: `architecture/xbyte_engine.yaml:76-84`; compressed formula: `:152-169`. Confirmed at SD:897 and :998-1001 |
| 79 (SD:1044) | CLOSED | `architecture/xbyte_engine.yaml:162` `compression`: sets of 16 bytecodes with identical LUT values share one LUT value; useful when the bytecode, always written to PA, is used as an operand within the routine (SD:1044) |
| 82 (SD:1067-1134) | CLOSED | `architecture/xbyte_engine.yaml:280-287` `relative_branch_bytecode` (RFVARS PA / ADD PB,PA / _RET_ RDFAST #0,PB; offset byte `(bytecodes-$) & $7F`) |
| 89 (SD:1196) | MATCH, unchanged | |

### Sample MATCH rows re-read

MATCH rows re-read by hand at both ends in this task (SD line, then the YAML line now in the file):

| Row | SD | YAML | Result |
|---|---|---|---|
| 41-43 | SD:720-724 | `branch_addressing.yaml:22,33` | MATCH |
| 45 | SD:757-759 | `rep_instruction.yaml:8,17-18,86` | MATCH |
| 46 | SD:757-759 | `rep_instruction.yaml:8,17-18,86` | MATCH |
| 70 | SD:897 | `xbyte_engine.yaml:13,302-310` | MATCH |
| 73-75 | SD:965-969 | `xbyte_engine.yaml:61-112` | MATCH |
| 76 | Table 9 pattern strings and index formulas | `:115-201`, row by row | MATCH, all agree |
| 80 | SD:1046-1063 | `flag_control` and `programming_examples.simple_interpreter` | MATCH |
| 81 | SD:1046-1063 | `flag_control` and `programming_examples.simple_interpreter` | MATCH |
