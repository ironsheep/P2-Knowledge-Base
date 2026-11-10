# Bench catalogue — evidence-trust sprint (2026-11-10)

Working record behind `engineering/planning/P2KB-EVIDENCE-TRUST-SPRINT-PLAN.md` §7 and §9. Built from two
read-only research passes and a source-search completion pass on 2026-11-10, against
`AUTHORITATIVE-SOURCES.md` Part 1 §1.5.1 (bench only where the ingested sources are silent; the search
recorded). Paths under `deliverables/ai/P2/` unless given; `pasm2/` = `language/pasm2/`, `arch/` =
`architecture/`, `sp/` = `arch/smart-pins/`. Line numbers are as of 2026-11-10 (before the toolbox B1
conversion); tasks re-derive them by key path (plan U4).

**Search record (common):** sources searched — `engineering/ingestion/sources/` silicon-doc
(`silicon-doc-text.txt`, `p2-documentation.txt`, `part4-smart-pins.txt`), p2-datasheet, p2-hardware-manual,
pasm2-manual, spin2-v55, the instruction CSV (v35 Rev B/C), smart-pins-titus, rom-booter
(`ROM_Booter.lst`), and the Spin2 interpreter v55 listing
(`external-inputs/source-code/spin-interpreter/v55/Spin2_interpreter.spin2`); ledgers
`hardware-verification/P2-EMPIRICAL-FINDINGS.md` and `EXTERNAL-HARDWARE-FINDINGS.md`. Per-family terms and
control hits are listed in §4.

## 1. Families of served unknowns (bench catalogue A)

| Family | Question(s) | Served lines it settles | Overlap |
|---|---|---|---|
| **F01** | Backward `##Label` (AUGS + instruction) on each S-branch other than DJNZ: does it land on its label in cog and hub execution? | 47: `pasm2/` jnqmt:44 tjnz:43 jse2:45 jint:44 jse3:45 jnxro:44 tjf:46 callpb:48 jnse4:45 tjs:46 ijnz:44 jpat:44 jxro:44 djnf:45 jnint:44 djf:46 jnse3:45 jnct1:45 jqmt:44 jnpat:44 jct1:45 jse4:45 jnse2:45 jnse1:45 tjv:46 jnatn:45 jxmt:44 tjz:46 jfbw:47 tjns:43 jct3:45 jct2:45 tjnf:46 jxfi:44 jxrl:44 jnct2:45 jnfbw:45 jnxrl:44 jse1:45 callpa:48 jnct3:46 jnxmt:44 jnxfi:44 djz:46 ijz:45 jatn:44; `pasm2/concepts/branch_addressing.yaml:100` | EF-107 (DJNZ only); no VO row |
| **F02** | A SETQ separated from a span instruction by 0/1/2/4 others (and by a cancelled one): does the span take Q? | 44: `pasm2/` dir{h,l,c,nc,z,nz,rnd,not}, out{…}, flt{…}, drv{…}, bit{h,l,c,nc,z,nz,rnd,not}, wrpin, wxpin, wypin, akpin (one line each, ~:4–:33) | EF-064, EF-067, EF-108; no VO row |
| **F03** | State after COGINIT with D[5]=1 (no load), and of a running / stopped / free cog: C, Z, Q, stack, pending ALT/AUG, skip, REP, PA/PB, DIRB/OUTB, DIR/OUT, CT2/CT3, ALLOWI, INT defaults, accumulators; cause of the extra stack entries | 37: `arch/cog_state.yaml` 59 60 79 80 96 97 114 115 131 132 150 151 167 168 183 184 210 224 253 254 267 310 311 325 326 354 355 371 372 385 397 399 400; `arch/system-registers/dira-dirb-registers.yaml:109`; `complete-system-registers-index.yaml:255,256`; `language/spin2/methods/cogstop.yaml:12` | EF-113 (Limits: no-load unmeasured) |
| **F04** | Which of the 12 other event flags are cleared at cog start; does COGINIT of a running cog count | 15: `arch/event_system.yaml` 78 89 94 99 104 109 114 119 124 129 134 139 144; `arch/cog_state.yaml:197,198` | none |
| **F05** | Interrupt-branch clocks (cog/hub), event-to-ISR latency, deferral hold-off, debug-interrupt entry, COGATN-to-flag latency, flag clear by the branch, self-COGATN attention interrupt; **and** whether the branch saves anything beyond C, Z, PC (moved here from the desk — the "entailed" reading is derived) | 28 + 7: `pasm2/concepts/event_interrupt_config.yaml:268,269,102,188,279`; `arch/interrupts.yaml:75,475,476,485,486,497,501,450,118,357,68,457,458`; `arch/cog.yaml:139,140`; `arch/event_system.yaml:54,55,60,527,532`; `arch/debug_interrupt.yaml:75,379,381`; `arch/hub.yaml:278`; `arch/cog_attention.yaml:64,310,315,49`; `arch/p2-architecture-mental-model.yaml:60`; `pasm2/cogatn.yaml:26` | EF-099 (flag only), EF-112 |
| **F06** | Sustained hub-exec clocks per instruction; REP hidden-jump cost in hub; REP loop totals; hub→cog/LUT branch | 24: `language/spin2/methods/coginit.yaml:70`; `language/spin2/integration/spin2-pasm2-integration.yaml:415`; `language/spin2/constructs/inline_pasm.yaml:108,133,148`; `pasm2/hubexec.yaml:27,31`; `pasm2/concepts/execution_modes.yaml:52,68,101,110`; `pasm2/concepts/cog_hub_execution.yaml:30,72,279,290`; `arch/cog.yaml:115,222`; `arch/fifo.yaml:39`; `arch/p2-architecture-mental-model.yaml:46`; `guides/pasm2-getting-started.yaml:589`; `pasm2/idioms/loop-control.yaml:59,77`; `pasm2/concepts/rep_instruction.yaml:78,164` | Per-instruction hub-exec figures are sourced (CSV "Hub Exec Mode" column) — desk; the general rule and hidden jump are bench |
| **F07** | RDPIN WC: C = Z[31] or a mode flag, per mode | 15: `sp/` 11101:195, 10111:153, 11111:249, 01011:97, 10110:123, 11000:212, 01110:127, 11001:171, 10011:90, 10100:125, 01101:105, 01111:93, 00001:139-140; `guides/spi-implementation-guide.yaml:43`; `arch/smart_pins.yaml:463` | none |
| **F08** | First-result values (RDPIN/RQPIN in ADC and async RX; IN before first WYPIN in async TX); Z below X in %10101; scope-mode Z above the sample and ADC input mode; first %00101 boundary after the Y write | 11: `sp/` 11000:66, 11001:34, 11111:45, 11110:42, 10101:41, 00101:46, 11010:134,135; `pasm2/rdpin.yaml:34`; `language/spin2/methods/rdpin.yaml:34`, `rqpin.yaml:36` | Source pass: SILENT or PARTLY for each (§4) |
| **F09** | Reset-state IN/output/Z for %11000–%11011, %11101, %11111, async TX; WXPIN phase kept in %00111 | 12: `arch/smart_pins.yaml:476,492-498`; `sp/` 11100:159, 11110:46, 00111:26; `language/spin2/methods/wxpin.yaml:147` | EF-090, EF-097 |
| **F10** | DAC modes %00010/%00011 with TT %00; TT %1x | 7: `sp/` 00010:47,185; 00011:50,200; `arch/smart_pins.yaml:377,415`; `arch/silicon_errata.yaml:105` | EF-071 (%00001 only) |
| **F11** | Sync serial with B = own pin; WXPIN mid-transfer | 5: `sp/smart-pin-11101…:26`, `sp/smart-pin-11100…:26`; `guides/spi-implementation-guide.yaml:23,42`; `arch/smart_pins.yaml:659` | Source pass: SILENT |
| **F12** | Filter lag filt1–3 / other taps; 32-pin capture rate (not on our pins); LUT read vs NCO advance; streamer + active smart-pin output; wrap-around group order (P0–P7 segment) | 5: `arch/smart_pins.yaml:235,589`; `arch/streamer/pin-capture.yaml:191`; `arch/streamer/dds-goertzel.yaml:92`; `arch/streamer/pin-selection.yaml:97` | EF-095 |
| **F13** | RDLUT/WRLUT register-S address bits; PTRB, pre-increment, `--`, augmented S; SETLUTS write vs enable; other block sizes | 15: `pasm2/wrlut.yaml:34,38,41`; `pasm2/rdlut.yaml:34,39,45`; `arch/lookup_ram.yaml:46,85,91,130,133,155,158`; `pasm2/setluts.yaml:29` | EF-118 (PTRA only), EF-096 |
| **F14** | SETQ maximum count; first LUT address out of range; FIFO-slice delay on block write; SETQ2 rates; 3–10-long timing; slice phase | 12: `pasm2/concepts/setq_block_ops.yaml:39,49,84,184,202,207,208,210`; `arch/hub.yaml:74,129,131`; `arch/lookup_ram.yaml:243` | EF-034, EF-067, EF-053 |
| **F15** | CORDIC queue depth; other loop hub ops; QDIV >32-bit cases; read orders; empty read; QVECTOR angle unit | 9 (accuracy line is out of scope): `arch/cordic.yaml:13,21,37,56,105,111`; `pasm2/getqx.yaml:31-32`; `pasm2/qvector.yaml:60`; `arch/p2-architecture-mental-model.yaml:97` | EF-053, 089, 115–117 |
| **F16** | Nested REP in hub/LUT and edge cases; skip pattern across REP; plain JMP; call forms under SKIPF/EXECF; SKIPF in hub under other patterns | 8: `pasm2/rep.yaml:17`; `pasm2/concepts/rep_instruction.yaml:64`; `pasm2/concepts/instruction_skipping.yaml:85,112,118`; `pasm2/concepts/skipf_branching.yaml:74`; `pasm2/skipf.yaml:20`; `arch/cog_state.yaml:165` | EF-121, 122, 109, 091 |
| **F17** | Bit-exact results: XORO32 and `??` width; SEUSSF/SEUSSR permutation; RGBSQZ D[31]; ALTI Dest[18]; a second AUGS/AUGD; RETIn in a debug ISR | 13: `pasm2/xoro32.yaml:25`; `language/spin2/concepts/random_generation.yaml:39`; `language/spin2/operators/op_rand.yaml:14,130`; `pasm2/seussf.yaml:15`, `seussr.yaml:15`; `pasm2/rgbsqz.yaml:15`; `pasm2/alti.yaml:43`; `pasm2/augd.yaml:36`, `augs.yaml:46`; `pasm2/reti1.yaml:9`, `reti2.yaml:9`, `reti3.yaml:9` | EF-101 (zero state) |
| **F18** | WAITXMT WC/WZ/WCZ with no SETQ | 4: `pasm2/waitxmt.yaml:3,24,30,31` | CSV:321 places WAITXMT in the family; result with no SETQ silent |
| **F19** | No-wait RDFAST window at 4–16 clocks for a SETQ block read | 1: `pasm2/setq.yaml:22` | EF-084/086–088 |
| **F20** | Pin level with two cogs DIR-high and different OUT, at other drive settings (digital level only) | 4: `language/spin2/concepts/basic-io.yaml:343`; `pasm2/concepts/basic-io.yaml:365`; `arch/smart_pins.yaml:586`; `arch/decomposition/resource-ownership.yaml:43` | EF-114 (gating only) |
| **F21** | COGINIT-to-first-instruction clocks (the return value and the COGSPIN stack are desk, §3) | 1: `language/spin2/methods/coginit.yaml:131` (and `pasm2/coginit.yaml:24`) | EF-120 |
| **F22** | Does stopping or restarting a cog return its lock to the pool | 1: `arch/locks.yaml:64` | VO-J-056 (specified, not built) |
| **F23** | Is a word or long crossing a hub long one atomic operation | 1: `arch/p2-architecture-mental-model.yaml:111` | none |

## 2. Bench questions from the index, the errata and unsettled conflicts (bench catalogue B)

| Id | Question | Program |
|---|---|---|
| EF-015 | %10010: self-restart vs RDPIN acknowledge | P-F |
| EF-057 | debugger interrupt perturbs a Goertzel read, or E4 residue | P-D |
| EF-069 / E4 | GETXACC idle across every non-Goertzel streamer class | P-D |
| E4/E5 SINC2 | idle clear, burst partition, held term and zero-burst flush in SINC2 | P-D |
| EF-071 / E6 | DAC modes %00010/%00011; TT %1x on even and odd pins; a second pin pair | P-E |
| EF-090 | separate enable order, inter-WYPIN gap, clock rate | P-F |
| E1 | AUGS/AUGD/other ALTx between SETQ and transfer; `##` form; `--ptra`/`++ptra`/PTRB/WMLONG/SETQ2 | P-B |
| E7 | write window k 0..8; block-read 4–16 incl. odd; second phase; followers WRFAST, LOCK*, COGINIT, COGSTOP, SETQ2 | P-C |
| COGATN | D[15:8] on the 8-cog part; self-strobe attention interrupt | P-A |
| PTRB | COGINIT S → PTRB width (and SETQ → PTRA) | P-A |
| Branch | first instruction after a taken branch: 4 vs 5 clocks | P-A |
| CALLA/CALLB | +1 clock: PTRA straddle vs target alignment | P-A |
| USB | status bits [6],[3]–[0] by J/K/SE0/SE1; D[14] alone; one vs two WRPIN | P-G |
| ~~Control board~~ | ~~the weak-low recipe: released 0, pressed 1~~ — **dropped 2026-11-10 (plan Q6 = A): the recipe is removed from the KB instead of benched** | ~~P-H~~ |
| optional | ADDS/ADDSX/SUBSX true sign; WAITxxx no-SETQ preset; TRGINT2/3 under STALLI; block rate slope | P-A / P-C |

## 3. Desk answers (no bench) — moved by the source search

- EF-018 (CSV rows 36, 37, 41: "C = correct sign"), EF-020 (CSV rows 311–325: "C/Z = timeout"), EF-034
  (`silicon-doc-text.txt` block-rate text), TRGINT2/3 under STALLI (`silicon-doc-text.txt` STALLI
  paragraph).
- SD boot (`arch/boot-rom/sd-card-boot.yaml:66-70`): ROM booter listing v33_01j `_readDIR`/`_searchDIR`
  and the boot-name constants; datasheet SD-boot paragraph.
- COGSPIN stack written on failure; HUBEXEC/pair return `$8000_000F` (Spin2 interpreter v55 `cogspin_`,
  `build_stack`, the COGINIT bytecode).
- Tool-kind EF-042/043/048/050: PNut source study (`REF/theory-of-operations/` BITMAP, PLOT).
- PLL exit recipe and VCO range: served in the form correct under either reading.
- ORG `$100`: COGINIT loads `$000..$1F7` (`silicon-doc-text.txt:376`).
- S-11 (sequence re-check): program logic, not benched; the untested advice is not served.
- Compile, not bench: the far `CALLD PA,#label` form in cog code (`pasm2/calld.yaml:90`,
  `pasm2/concepts/branch_addressing.yaml:107`).

## 4. Search record per family (terms; control hit)

F01 `backward|## ?label|signed (9|20)|negative (offset|relative)` — PM 2192/2209 (signed-range statements),
EFL EF-107 only. F02 `SETQ`, `no SETQ` — SD 1181–1187. F03/F04 `D[5]|cleared on cog start|COGINIT.*(clear|reset|zero)` — SD 2129/2195/2202/2209 ("Cleared on cog start" for INT/XRL/ATN/QMT). F05 `interrupt (branch|latency)|latency` — SD 2359–2360. F06 `hub ?exec` + clock words; CSV header lines 16–22 — CSV ADD row. F07 `(RDPIN|RQPIN).{0,60}(C|carry|bit 31|MSB)|modal` — `part4-smart-pins.txt:1-3`, SD 4707, CSV 173–174. F08 `before the first|first result|During reset|Z is set` — SD 4254. F09 `During reset|DIR is low` — SD 3918–4254. F11 `same pin|in progress|on-the-fly` — SD 4220/4242. F12 `filt[0-3]|tap|wraps around|OR'd` — SD 2780, 1443–1452. F13 `RDLUT|WRLUT` — SD 486. F14 `(maximum|max).{0,30}(block|longs)|512 longs` — SD 153–154. F15 `CORDIC.*(overlap|queue|accura)`, `QVECTOR` — SD 3420. F16 `REP.{0,40}(hub|LUT|nest|SKIP)` — SD 773/775/883. F17 `xoroshiro|xoro32` across sources — SD 2606/2850. F18 `WAITXMT`, `no SETQ` — CSV 321, PM 4345–4361. F20 `OR'd|wired|contention` — SD 3725. F21 `no cog free|launch` — SD 383–392, PM 1898. F23 `atomic|crosses? .{0,12}long` — HM 532.

## 5. Not on our rig (catalogued, not benched)

RESn values (`arch/system-registers/dira-dirb-registers.yaml:107`, `complete-system-registers-index.yaml:136,149`);
RC fallback and clock-recipe differences (`arch/clock_system.yaml:159,229,317`); 5 V on a pin
(`arch/smart_pins.yaml:667`, `arch/io_pin_timing.yaml:258`); analog/parametric (`io_pin_timing.yaml`,
`pin-drive-configuration.yaml`, `pin-power-domains.yaml:68`, `clock_system.yaml:204`, p2an003/p2an004 lines,
`hardware/addon-digital-video-out.yaml:91`); USB D[14]-alone and J/SOP order beyond what jumpers reach
(`sp/smart-pin-11011…:40,45,94`); streamer pad for other SCK rates (`pasm2/concepts/streamer_smartpin_control.yaml:288,310`);
wrap-around pins P40–P63; board straps (`hardware/addon-hd-audio.yaml:60,61,159`, `hardware/addon-rtc.yaml:100-101,109,154`).
