# Served-prose gate: failing lines

Run 2026-11-13 on HEAD `9825e495`, no served file changed since the v1.26.0 tag. Command:
`python3 engineering/tools/validation/audit-yaml-served-prose.py --report-only --report-md <this file>`.
Report-only: the gate is not wired into `validate-dod-release.py` until Phase 2. The line list below is
Phase 2's measured list (U1). Everything below the marker comment is tool output and is rewritten when the
command is re-run; the prose above it is kept.

## Counts beside the prototype (`2026-11-10-gate-a-prototype.py`, re-run the same day on the same tree)

| pattern | prototype lines / files | gate, no allow-list | gate, with the allow-list |
|---|---:|---:|---:|
| attribution | 161 / 116 | 161 / 116 | 161 / 116 |
| hardware-verified | 1 / 1 | 1 / 1 | 1 / 1 |
| on silicon | 6 / 6 | 6 / 6 | 6 / 6 |
| in N of N | 15 / 12 | 24 / 21 | 7 / 5 |
| measured | 24 / 15 | 24 / 15 | 19 / 12 |
| tested | 69 / 55 | 69 / 55 | 69 / 55 |
| in the tests | 1 / 1 | 1 / 1 | 1 / 1 |
| not run | 48 / 48 | 48 / 48 | 48 / 48 |

The prototype run reproduces the figures the plan quotes on every row. The gate agrees on every row
except "in N of N": 24 against 15. The gate's pattern also takes "N of the M" (`\d of (the )?\d`), the
form the plan's "4 of the 8 cogs" names, which adds 9 lines: bit 8 of the 9-bit S field (five PASM2
read/write pages) and pin counts of boards (four files). Those are content counts, so they sit in the
allow-list; the gate's 24 is the prototype's 15 plus those 9. The allow-list's 22 entries are 17 content
counts ("in N of N") and 5 content uses of the word "measured" (a voltage measured at a sense node, what a
timestamp measures); 7 and 19 failing lines remain on those two rows for Phase 2's sweeps. Failing lines in
all: 283 before the allow-list, 261 after (a line matching two patterns counts once).

Scope of the read: 969 of the 1142 YAML files under `deliverables/ai/P2/`; the 173 files under
`community/` (third-party catalogue text) are skipped, as the prototype skipped them. With
`--include-community` and no allow-list the gate reads all 1142 files and the failing lines rise to 295, with
"in N of N" 27 / 24 and "tested" 78 / 61 (the other rows unchanged).

Lines the gate reads: the delivery filter's rule (the ten stripped keys with everything nested under them,
and column-0 comments, are skipped) applied as the filter applies it. The prototype's key test also
stripped a `- source:` list item; the filter does not, and the counts do not differ on today's tree.

<!-- served-prose gate output: rewritten by the tool from here down -->

Files read: 969 (community catalogue skipped). Failing lines: 261 in 161 files (a line matching two patterns counts once here, once per pattern in the table).

| pattern | lines | files |
|---|---:|---:|
| attribution | 161 | 116 |
| hardware-verified | 1 | 1 |
| on silicon | 6 | 6 |
| in N of N | 7 | 5 |
| measured | 19 | 12 |
| tested | 69 | 55 |
| in the tests | 1 | 1 |
| not run | 48 | 48 |

## Lines

- `application-notes/p2an002-cordic-for-real-work.yaml:119` [hardware-verified] Hardware-verified in this file: the pipelined fill/drain behaviour and the truncated
- `application-notes/p2an003-dac-analog-signal-generation.yaml:107` [attribution] text: "Recipe 4: the SINC2 filtering sample is the difference between successive accumulator reads, and the filter becomes accurate starting on the third sample (Parallax's documents also give the sec
- `application-notes/p2an003-dac-analog-signal-generation.yaml:130` [attribution] sinc2_differential: "The SINC2 filtering sample is the difference between the new and previous second-accumulator values; the filter becomes accurate starting on the third sample; Parallax's documents
- `application-notes/p2an004-frequency-rotation-rc-timing-measurement.yaml:89` [measured] r2_tsl235r: "irradiance is the measured frequency scaled against one calibration point (CAL_HZ at CAL_UW) taken from the sensor maker's own datasheet, folded as muldiv64(freq, CAL_UW*100, CAL_HZ) for 
- `application-notes/p2an004-frequency-rotation-rc-timing-measurement.yaml:92` [measured] measurement_ceiling: "the recipes run at 200 MHz; the PLL system-clock range is 3.33 MHz minimum, 180 MHz typical, 320 MHz maximum. Not documented: a limit on the measured frequency relative to clkfre
- `application-notes/p2an004-frequency-rotation-rc-timing-measurement.yaml:115` [measured] Not documented: measured readings from the three recipes, and calibrated lux, temperature
- `application-notes/p2an007-data-structures-new-facilities.yaml:150` [in N of N] gives 200_000 of 200_000 torn. R5 staged one-store publish gives 0 torn; the same fields written
- `application-notes/p2an007-data-structures-new-facilities.yaml:151` [in N of N] in-place into the shared packed long give 116_452 of 200_000 torn -- fitting in ONE long does NOT
- `application-notes/p2an007-data-structures-new-facilities.yaml:153` [in N of N] handshake present gives 0 bad; with the handshake removed 20_000 of 20_000 are bad for a worker
- `architecture/boot-rom/taqoz-forth.yaml:578` [attribution] status: "What each ROM word does is not documented in the Parallax documents; the listing shows a stack-effect comment on some words, for example CLKIN ( iomask dat -- iomask dat2 )"
- `architecture/clock_system.yaml:137` [attribution] cross_source_conflict: "Parallax's documents also give the VCO range as 100 MHz to 350 MHz rather than 100 MHz to 200 MHz. The 100-200 MHz range and the separate 350 MHz overclocking statement are the
- `architecture/clock_system.yaml:151` [attribution] Parallax's documents give two recipes for switching away from the PLL. One:
- `architecture/clock_system.yaml:224` [attribution] note: "DC-200 MHz is the direct-drive-into-XI range. For the PLL output (fed by direct drive or crystal), Parallax's documents give 3.33 MHz min, 180 MHz typical and 320 MHz max in one place, and in a
- `architecture/clock_system.yaml:229` [attribution] switch_away_from_pll_warning: "Switching away from the PLL (SS=%11, CC<>%00) with PPPP=%1111 incorrectly can glitch the clock and hang the chip until reset; first switch to an RC oscillator (SS=%00 or
- `architecture/clock_system.yaml:316` [attribution] pll_lock_detection: "Not documented: a PLL-lock status. Parallax's documents give 10ms for crystal+PLL to stabilize before switching to the PLL."
- `architecture/clock_system.yaml:317` [attribution] switch_away_warning: "Switch away from the PLL via an RC source (%SS = %00 or %01) first; Parallax's documents differ on whether that step keeps %CC (hubset_configuration.cross_source_conflict). Not d
- `architecture/clock_system.yaml:348` [attribution] correct: "Start by switching to an internal RC oscillator (%SS = %00 or %01). Parallax's documents give this first step two ways, keeping %PPPP = %1111 and %CC, or HUBSET #$F0 (RCFAST) / HUBSET #$F1 (
- `architecture/cog.yaml:18` [attribution] post_branch_first_instruction: "Branch instructions cause the pipeline to be flushed, so the first instruction following the branch takes at least four clock cycles; Parallax's documents also give at 
- `architecture/cog.yaml:83` [tested] scope: "ANDC/ANDZ/ORC/ORZ/XORC/XORZ exist only on TESTB, TESTBN, TESTP and TESTPN, which combine the tested bit with C or Z (AND, OR, XOR) instead of writing it; other instructions take only WC, WZ or
- `architecture/cog.yaml:112` [attribution] pc_range: "$400-$FFFFF (Parallax's documents also give $7FFFF as the top of the range)"
- `architecture/cog.yaml:167` [attribution] control_hazards: "Branch instructions cause the pipeline to be flushed, so the first instruction following the branch takes at least four clock cycles; Parallax's documents also give at least five"
- `architecture/cog.yaml:182` [attribution] s_parameter: "S is the hub address to load from, or the cog/hub address to begin executing at, depending on D[5]. S goes to the target cog's PTRB (Parallax's documents differ on whether all 32 bits or
- `architecture/cog.yaml:203` [attribution] d_parameter: "D[15:0] (bit n = cog n, bits 0..15). Parallax's documents also give the lower 8 bits."
- `architecture/cog.yaml:219` [attribution] cog_branches: "4 clocks for the branch instruction (JMP/CALL/RET); first instruction after the branch takes at least 4 clocks (pipeline flush); Parallax's documents also give at least 5"
- `architecture/cog_attention.yaml:26` [attribution] OR'd together into a composite set of 16 strobes. Parallax's documents also give the
- `architecture/cog_attention.yaml:138` [attribution] the cog selected by D[3:0] is running. Parallax's documents also give the field
- `architecture/cog_state.yaml:165` [measured] ended_by: "The pattern is exhausted when no bits remain (GETBRK WZ gives Z = 1 when no pattern is queued, D = 0). Skipping is suspended inside a subroutine called with CALL, CALLPA or CALLPB that is n
- `architecture/cog_state.yaml:167` [measured] running_cog: "A COGINIT with D[5] = 0 of a running cog, including a cog restarting itself, leaves no skip pattern: with a SKIP pattern holding pending 1 bits at the restart of a running cog, nothing i
- `architecture/cog_state.yaml:295` [attribution] running_cog: "The value of S, all 32 bits. Parallax's documents also give S[19:0]."
- `architecture/cog_state.yaml:296` [attribution] free_cog: "The value of S, all 32 bits. Parallax's documents also give S[19:0]."
- `architecture/cog_state.yaml:351` [attribution] consumed_by: "The pins. On a pin with no smart pin mode, a cog's OUT bit reaches the pin only through that cog's own DIR bit. Parallax's documents also give: DIR and OUT bits from all cogs are OR'd be
- `architecture/debug_interrupt.yaml:193` [attribution] Parallax's documents also give the field as %CCCC, D[3:0] and D[2:0].
- `architecture/decomposition/decomposition-glossary.yaml:86` [attribution] DIR bit, and Parallax's documents also give that DIR and OUT bits from all cogs
- `architecture/decomposition/resource-ownership.yaml:42` [attribution] whose high side is fast, the pin reads high. Parallax's documents also give: DIR and
- `architecture/event_system.yaml:158` [attribution] cleared_by: "POLLQMT, JQMT, JNQMT (there is no WAITQMT, because the event could not happen while waiting; Parallax's documents also name WAITQMT among the clearing instructions)"
- `architecture/event_system.yaml:526` [tested] the event flags) and is tested or cleared by its POLLxxx/WAITxxx/Jxxx/JNxxx
- `architecture/hub.yaml:86` [attribution] Parallax's documents also give the rule as "the lower 3 bits of its address
- `architecture/hub.yaml:155` [attribution] one_use_at_a_time: "The FIFO interface is used for only one of these at a time: hub execution (PC at $00400..$FFFFF; Parallax's documents also give $7FFFF as the top of the range), streamer use (backg
- `architecture/hub.yaml:169` [attribution] per_cog: "COGATN D[15:0] selects the cogs whose attention is strobed (each high bit of D[15:0] strobes the matching cog). Parallax's documents also give the lower 8 bits of D."
- `architecture/hub.yaml:187` [attribution] pc_range: "$400-$FFFFF (Parallax's documents also give $7FFFF as the top of the range)"
- `architecture/hub.yaml:189` [attribution] performance: "A branch to a hub address takes a minimum of 13 clocks (one more if the target is not long-aligned). Each instruction's clock count in hub execution is listed beside its cog-execution co
- `architecture/io_pin_timing.yaml:158` [attribution] Parallax's documents also give: DIR and OUT bits from all cogs are OR'd before
- `architecture/locks.yaml:51` [attribution] A lock has two pieces of state, and the documents give different instructions and
- `architecture/locks.yaml:64` [attribution] note: "The documents name LOCKRET as the way to return a lock to the pool, and COGSTOP and COGINIT as releasing a held lock. Not documented: whether stopping or restarting a cog also returns a lock to
- `architecture/locks.yaml:124` [attribution] encoding_conflict: "Parallax's documents also give LOCKREL's encoding as EEEE 1101011 00L DDDDDDDDD 000000111, with no C bit, beside the syntax LOCKREL D/# {WC}."
- `architecture/locks.yaml:177` [attribution] encoding_conflict: "Parallax's documents also give LOCKREL's encoding as EEEE 1101011 00L DDDDDDDDD 000000111, with no C bit, beside the syntax LOCKREL D/# {WC}."
- `architecture/p2-architecture-mental-model.yaml:52` [attribution] first_instruction_after_branch: "Branch instructions cause the pipeline to be flushed, so the first instruction following the branch takes at least four clock cycles. Parallax's documents also give at
- `architecture/p2-architecture-mental-model.yaml:113` [tested] atomicity: "In Spin2, a record kept as a struct with member bitfields packed into one long is read without torn snapshots when it is staged in a private local, published with one whole-struct store an
- `architecture/p2-architecture-mental-model.yaml:122` [attribution] Attention signaling -- COGATN signals any combination of cogs (D[15:0], bit n = cog n; Parallax's documents also give the lower 8 bits).
- `architecture/p2-architecture-mental-model.yaml:163` [attribution] addresses $00400..$FFFFF (Parallax's documents also give $7FFFF as the top of the
- `architecture/patterns-analysis/asm_integration_analysis.yaml:80` [in N of N] prevalence: "210 of 730 files"
- `architecture/silicon_errata.yaml:62` [tested] effect: "The upper long is behind by one per missed wrap until that group runs through its next wrap. GETCT without WC, Spin2 GETCT(), and the CT waits, polls, jumps and interrupts are correct. Tested
- `architecture/silicon_errata.yaml:105` [attribution, tested] affects: "A pin in the DAC-noise smart-pin mode (%SSSSS = %00001 with DAC_MODE, M[12:10] = %101) configured with TT = %00, whose ADC the program switches on with OUT. The other DAC smart-pin modes (%0
- `architecture/silicon_errata.yaml:106` [tested] effect: "Raising OUT does not start the ADC; the pin reads exactly as with OUT low. Of the TT settings, only %00 and %01 were tested; %1x was not."
- `architecture/silicon_errata.yaml:122` [tested, in the tests] rule: "Use the waiting RDFAST (D[31] = 0), or start the next hub instruction at least 16 clocks after the no-wait RDFAST starts (e.g. WAITX #12 directly after it). In the tests, a no-wait WRFAST relea
- `architecture/smart-pins/smart-pin-00001-long-repository-or-dac-noise.yaml:34` [attribution, tested] adc_enable: "OUT runs the pin's ADC only with TT bit 0 set (TT = %01, P_OE / P_TT_01), and the DAC then drives the pin while the ADC runs; with TT = %00 raising OUT runs nothing. Parallax's documents 
- `architecture/smart-pins/smart-pin-00010-dac-16bit-pseudo-random-dither.yaml:47` [on silicon] enable: "If OUT is high, the ADC is enabled. In DAC-noise mode (%00001) on silicon, raising OUT with TT = %00 runs nothing, and with TT bit 0 set (P_OE / P_TT_01) the DAC drives the pin while the ADC 
- `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml:27` [attribution] versus_pseudo_random: "PWM dithering will give better dynamic range than pseudo-random dithering, since a maximum of only two adjacent 8-bit DAC levels are set for every 256 clocks. This means, though
- `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml:50` [on silicon] enable: "If OUT is high, the ADC is enabled. In DAC-noise mode (%00001) on silicon, raising OUT with TT = %00 runs nothing, and with TT bit 0 set (P_OE / P_TT_01) the DAC drives the pin while the ADC 
- `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml:188` [attribution] level_bound: "A maximum of only two adjacent 8-bit DAC levels are set for every 256 clocks; Parallax's documents also give this as a maximum of only two transitions for every 256 clocks."
- `architecture/smart-pins/smart-pin-00110-nco-frequency.yaml:45` [attribution] reset_state: "During reset (DIR=0), IN is low, the output is low, and Z[15:0] is set to zero; Z[31:16] takes X[31:16] on a WXPIN, even during reset. Parallax's documents also give Z (all of it) as set
- `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:218` [attribution] - "SINC3 filtering is like SINC2, but employs an additional level of accumulation to increase sensitivity to dynamics in the input signal; it doubles the ENOB (effective number of bits) over simple bi
- `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:220` [attribution] - "After starting SINC2 filtering the filter becomes accurate starting on the third sample, and SINC3 filtering starting on the fifth sample; Parallax's documents also give the second period for SINC2
- `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml:224` [tested] fact: "With the gain modes P_ADC_3X, P_ADC_10X, P_ADC_30X and P_ADC_100X, the input window is centred near 1.64 V, about mid-supply, for the one part tested."
- `architecture/smart-pins/smart-pin-11001-adc-external-clock.yaml:172` [tested] - "A Y value written with WYPIN while DIR is low is in force after DIRH, for the one Y value and the internal routing tested"
- `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:17` [attribution] upper_odd_pin: "The upper (odd) pin is the DP pin. No WXPIN/WYPIN instructions are used by this pin, but if executed, they acknowledge the pin, as if an AKPIN was executed. This pin's IN goes high whe
- `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:40` [tested] Not documented: the effect of D[14] alone. Tested in host mode, one pair, nothing
- `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:43` [attribution] start_sequence: "To start USB, clear the DIR bits of the intended two pins and configure them both using WRPIN #%1_11011_0,bothpins (one WRPIN covering both pins). Use WXPIN on the lower pin to set th
- `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:61` [attribution] - "0   = output IDLE (default state: two 15k pull-downs for 'host' or a 1.5k pull-up and a float for 'device'; Parallax's documents also give 'float pins, except possible resistor(s) to 3.3V or GND')"
- `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:84` [attribution] status_word_variant: "Parallax's documents also give: [6] error set on bit-unstuff error, EOP SE0 > 3 bits, or SE1; [3] SE1 in (illegal), cleared on !SE1, set on 1+ bits of SE1; [2] SE0 in (RESET), cl
- `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:85` [attribution, tested] new_byte_detection: "The RDPIN/RQPIN result can be bit-tested for events of interest. It can also be shifted right by 8 bits (SHR D,#8 WC) to LSB-justify the last byte received and get the byte toggle
- `architecture/smart_pins.yaml:377` [on silicon] description: "Default. With a non-DAC smart pin mode (%00100..%11111) active: output disabled regardless of DIR, SMART/OUT selected. With a DAC smart pin mode (%00001..%00011) active: output disabled 
- `architecture/smart_pins.yaml:413` [attribution] adc_control: "0x=OUT enables ADC, 1x=OTHER enables ADC (M[7:0] overridden). Parallax's documents also give OUT and OTHER as enabling the DAC in these modes."
- `architecture/smart_pins.yaml:475` [attribution] "%00110 (NCO frequency)": "IN low. Output low. Z[15:0] set to zero. WXPIN writes X[31:16] to Z[31:16] even during reset. Parallax's documents also give Z (all of it) as set to zero during reset."
- `architecture/smart_pins.yaml:502` [attribution] bus: "Each cog has a 34-bit bus to each smart pin for write data and acknowledgment signaling. Parallax's documents give each smart pin as OR'ing all incoming 34-bit buses from the cogs in the same wa
- `architecture/smart_pins.yaml:586` [attribution] 3_multi_cog: "On a pin with no smart pin mode, a cog's OUT bit reaches the pin only through that cog's own DIR bit: with one cog at DIR high, OUT low and another at DIR low, OUT high, the pin reads lo
- `architecture/streamer/dac-routing.yaml:176` [tested] tt_00: "At TT = %00 in DAC mode, M[7:0] sets the DAC level and the pin holds that level; in the tested streamer-fed DAC at TT = %00, the pin output stayed flat."
- `architecture/streamer/dds-goertzel.yaml:43` [attribution] Parallax's documents also give the Goertzel input pins two ways: as "smart pins
- `architecture/streamer/modes-reference.yaml:668` [attribution] table marks D[22:20] ---. Parallax's documents
- `architecture/streamer/overview.yaml:115` [attribution, on silicon] purpose: "Get the Goertzel X accumulator into D and the Y accumulator into the next instruction's S. On silicon it clears the accumulators only while a Goertzel burst runs; read idle, it returns the r
- `architecture/streamer/overview.yaml:149` [tested] tested, adding (`+`) a pin number shifted left 17 into bits the mode template
- `architecture/streamer/pin-capture.yaml:129` [attribution] write_operation: "In the 1/2/4-pin modes a WFBYTE is done each time 8 bits of pin data accrue. Parallax's documents also give RFBYTE as the operation that saves each set of four two-bit samples to hub
- `architecture/streamer/pin-capture.yaml:172` [tested] scope: "Tested configuration: base P32 (group %100), pins P32..P47, one stimulus pin with one transition every 64 clocks, monitor pins routed with A = relative -1 and A = relative -2, 1024-sample capt
- `architecture/streamer/pin-selection.yaml:141` [tested] DIR is high. In the tested X_PINS_ON command, DIR low left the pin undriven,
- `architecture/system-registers/complete-system-registers-index.yaml:253` [attribution] ptrb_init: "Gets the S operand of COGINIT (Parallax's documents differ on whether all 32 bits or S[19:0] are written)"
- `guides/pasm2-getting-started.yaml:133` [attribution] - "ORG $100 -- cog address = $100, with no limit operand. The default limit applied is $200: 256 longs assemble from $100 and the 257th is refused. Parallax's documents also give $1F8 for this form."
- `guides/pasm2-getting-started.yaml:588` [attribution] after_branch: "Branch instructions cause the pipeline to be flushed, so the first instruction following the branch takes at least four clock cycles. Parallax's documents also give at least five clock 
- `hardware/addon-click-adapter.yaml:132` [tested] assembly: "PCBs assembled, tested, and completed in Rocklin, California, USA"
- `language/pasm2/addct1.yaml:12` [attribution] description: ADDCT1 sets the hidden CT1 event trigger register to the value of Dest + Src. The result is also written to Dest. The CT-passed-CT1 event flag is set whenever the MSB of (CT - CT1) is 0, 
- `language/pasm2/addct2.yaml:12` [attribution] description: ADDCT2 sets the hidden CT2 event trigger register to the value of Dest + Src. The result is also written to Dest. The CT-passed-CT2 event flag is set whenever the MSB of (CT - CT2) is 0, 
- `language/pasm2/addct3.yaml:5` [attribution] description: "ADDCT3 sets the hidden CT3 event trigger register to the value of Dest + Src. The result is also written to Dest. ADDCT3 clears the CT3 event flag. The flag is set whenever the System Co
- `language/pasm2/addct3.yaml:35` [attribution] long_description: "The Src value is added into Dest and the result is also stored in the hidden CT3 event trigger register. ADDCT3 clears the CT3 event flag. The flag is set whenever the System Counte
- `language/pasm2/adds.yaml:6` [attribution] ADDS sums the two signed values of Dest and Src together and stores the result into the Dest register. If Src is a 9-bit literal, its value is interpreted as positive (0-511; it is not sign-extended) 
- `language/pasm2/addsx.yaml:5` [attribution] description: ADDSX sums the signed values of Dest and Src plus C together and stores the result into the Dest register. The ADDSX instruction is used to perform signed multi-long (extended) addition, 
- `language/pasm2/alti.yaml:27` [tested] ALTI itself is not tested for this'
- `language/pasm2/alti.yaml:30` [tested] description: "Parallax's known-bug entry says intervening ALTx instructions between SETQ/SETQ2 and an RDLONG/WRLONG/WMLONG-PTRx instruction cancel the special-case block-size PTRx deltas; the expected
- `language/pasm2/alti.yaml:106` [attribution] - "ALTI D (the second row) leaves D unchanged. The Write column for this form is — in some of Parallax's documents and D in others; in both, D stays the same."
- `language/pasm2/augs.yaml:39` [tested] augmented immediate is still applied (tested with those intervening paths).
- `language/pasm2/augs.yaml:43` [tested] augments the next instruction with an immediate (tested after SKIP and SKIPF, in cog RAM,
- `language/pasm2/calla.yaml:22` [attribution] notes: "5-12 clocks for cog/LUT execution; 14-32 clocks for hub-exec. Each count is 1 clock more if it crosses a hub long. Parallax's documents also give +1 clock if the target address isn't long-alig
- `language/pasm2/callb.yaml:24` [attribution] notes: "5-12 clocks for cog/LUT execution; 14-32 clocks for hub-exec. Each count is 1 clock more if it crosses a hub long. Parallax's documents also give +1 clock if the target address isn't long-alig
- `language/pasm2/callpa.yaml:55` [not run] only; not run on the board).
- `language/pasm2/callpb.yaml:55` [not run] only; not run on the board).
- `language/pasm2/cogatn.yaml:8` [attribution] (1) bits indicate the cog(s) to signal. Parallax's documents give the pattern field
- `language/pasm2/coginit.yaml:5` [attribution] description: COGINIT starts a new (unused) cog, a new pair of cogs (that may share LUT memory), or a specific cog by ID. The format of Dest is %E_N_xVVV where E controls loading (0=load from Hub, 1=no
- `language/pasm2/coginit.yaml:12` [attribution] target address (for code) and the new cog's PTRB value (Parallax's documents differ
- `language/pasm2/cogstop.yaml:7` [attribution] Parallax's documents give this field as Dest[3:0], the 4 LSBs of the D/# operand,
- `language/pasm2/concepts/basic-io.yaml:365` [attribution] consequence: "On a pin with no smart pin mode, a cog's OUT bit reaches the pin only through that cog's own DIR bit: with one cog at DIR high, OUT low and another at DIR low, OUT high, the pin reads lo
- `language/pasm2/concepts/branch_addressing.yaml:98` [not run] write_around: "A near #label (within -256 to +255 instructions) avoids the ##label form. A register holding the target address as S assembles with no AUGS word; that form has been assembled only and h
- `language/pasm2/concepts/branch_addressing.yaml:101` [attribution] note: "The ## form assembles an 18-bit field for DJNZ and TJZ. Parallax's documents also give the ##Label form a 20-bit signed offset (-524288 to +524287)."
- `language/pasm2/concepts/cog_hub_execution.yaml:45` [attribution] hub addresses $00400..$FFFFF (Parallax's documents also give $7FFFF as the top
- `language/pasm2/concepts/cog_hub_execution.yaml:62` [attribution] after_branch: "Branch instructions cause the pipeline to be flushed, so the first instruction following the branch takes at least four clock cycles. Parallax's documents also give at least five clock 
- `language/pasm2/concepts/cog_hub_execution.yaml:69` [attribution] location: "HUB RAM, with the PC in $00400..$FFFFF (Parallax's documents also give $7FFFF as the top of the range); a PC of $00000..$003FF selects cog or lookup RAM, so hub RAM at those addresses is no
- `language/pasm2/concepts/cog_hub_execution.yaml:143` [attribution] hub_range: "$00400-$FFFFF (20-bit PC). Parallax's documents also give $7FFFF as the top of the range."
- `language/pasm2/concepts/cog_hub_execution.yaml:144` [attribution] detection: "A PC in $00400..$FFFFF selects hub execution (Parallax's documents also give $7FFFF as the top of the range)"
- `language/pasm2/concepts/execution_modes.yaml:48` [attribution] address_range: "$00400-$FFFFF (1024-1048575) — cannot host hubexec at $00000-$003FF. Parallax's documents also give $7FFFF as the top of the range."
- `language/pasm2/concepts/instruction_skipping.yaml:85` [measured] - "CALLA with RETA, CALLB with RETB, and CALLD PA with JMP PA do not suspend a skip pattern under SKIP in cog execution: the subroutine's instructions consume the pattern bits as they execute, with SK
- `language/pasm2/concepts/labels.yaml:33` [attribution] - "Maximum length: 30 characters (a DAT label of 30 characters compiles and one of 31 is rejected). Parallax's documents also give 32 characters."
- `language/pasm2/concepts/labels.yaml:154` [attribution] symbol_length: "30 characters maximum for a DAT label (30 compiles; 31 is rejected); Parallax's documents also give 32 characters. Not documented: the maximum length of a local name"
- `language/pasm2/concepts/multi_cog_synchronization.yaml:76` [in N of N, measured] atomic_ops: "In any given hub access window a cog can perform a single atomic operation on a single entity, such as writing a value to one hub RAM location. In Spin2, a record kept as a struct with me
- `language/pasm2/concepts/setq_block_ops.yaml:32` [tested] status: "Present in the Rev C silicon tested."
- `language/pasm2/concepts/skipf_branching.yaml:37` [attribution, measured] - "SKIPF used in hub exec reverts to SKIP behavior: skipped instructions are canceled in the pipeline instead of stepped over. SKIPF in hub execution followed its pattern as SKIP does, in one pattern 
- `language/pasm2/concepts/skipf_branching.yaml:74` [measured] - "CALLA with RETA, CALLB with RETB, and CALLD PA with JMP PA do not suspend a SKIP pattern in cog execution: the subroutine's instructions consume the pattern as inline code does. Measured with the a
- `language/pasm2/concepts/skipf_branching.yaml:92` [attribution] - "Branch instructions flush the pipeline, so the first instruction following a branch takes at least four clock cycles. Parallax's documents also give at least five clock cycles."
- `language/pasm2/concepts/special_registers.yaml:18` [attribution] - range: "$00000-$FFFFF: cog register RAM $00000-$001FF, lookup RAM $00200-$003FF, hub RAM $00400-$FFFFF (Parallax's documents also give $7FFFF as the top of the range)"
- `language/pasm2/concepts/special_registers.yaml:84` [tested] - access: Set by instructions with WC/WZ/WCZ, tested by conditionals
- `language/pasm2/concepts/streamer_smartpin_control.yaml:313` [tested] In the external implementation tested (one board, one host), with the
- `language/pasm2/dirnz.yaml:48` [attribution] - Parallax's documents also write the FX field of this instruction as CZI.
- `language/pasm2/dirz.yaml:43` [attribution] - Parallax's documents also write the FX field of this instruction as CZI.
- `language/pasm2/djf.yaml:23` [tested] - Dest is a register whose value is decremented and tested for full.
- `language/pasm2/djf.yaml:53` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/djnf.yaml:24` [tested] - Dest is a register whose value is decremented and tested for not full.
- `language/pasm2/djnf.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/djnz.yaml:23` [tested] - Dest is a register whose value is decremented and tested for not zero.
- `language/pasm2/djnz.yaml:51` [not run] AUGS word; that form has been assembled only and not run on the board.
- `language/pasm2/djnz.yaml:52` [attribution] Parallax's documents
- `language/pasm2/djz.yaml:22` [tested] - Dest is a register whose value is decremented and tested for zero.
- `language/pasm2/djz.yaml:53` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/getxacc.yaml:13` [attribution] the sine (Y) accumulation into the next instruction's S value. Parallax's documents
- `language/pasm2/hubexec.yaml:26` [attribution] - Hub execution is not limited to the 512 longs of cog RAM; the PC range for hub execution is $00400..$FFFFF (Parallax's documents also give $7FFFF as the top of the range)
- `language/pasm2/hubset.yaml:130` [attribution] description: "Enable 20 MHz crystal oscillator (the low nibble is %CC_SS). The wait runs on RCFAST (20 MHz min, 24 MHz typical, 30 MHz max), so its length in clocks is set for the fastest RCFAST: 200_
- `language/pasm2/hubset.yaml:138` [attribution] description: "Configure PLL for 200 MHz from 20 MHz crystal (fields %E_DDDDDD_MMMMMMMMMM_PPPP_CC_SS). HUBSET #$F0 writes %PPPP = %1111, %CC = %00 and %SS = %00, so it does not keep the %CC setting. Pa
- `language/pasm2/idioms/loop-control.yaml:75` [tested] that can be 0 is tested before the REP; a body count of 0 repeats nothing.
- `language/pasm2/ijnz.yaml:23` [tested] - Dest is a register whose value is incremented and tested for not zero.
- `language/pasm2/ijnz.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/ijz.yaml:22` [tested] - Dest is a register whose value is incremented and tested for zero.
- `language/pasm2/ijz.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jatn.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jct1.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jct2.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jct3.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jfbw.yaml:54` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jint.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnatn.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnct1.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnct2.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnct3.yaml:42` [attribution] - Parallax's documents also write the Dest field of this instruction as 000010001, which is the JNCT1 value.
- `language/pasm2/jnct3.yaml:53` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnfbw.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnint.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnpat.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnqmt.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnse1.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnse2.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnse3.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnse4.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnxfi.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnxmt.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnxrl.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jnxro.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jpat.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jqmt.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jse1.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jse2.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jse3.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jse4.yaml:52` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jxfi.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jxmt.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jxrl.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/jxro.yaml:51` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/negnz.yaml:44` [attribution] - Parallax's documents also write the Dest and Src conditions of this instruction in terms of !C instead of !Z.
- `language/pasm2/pollqmt.yaml:13` [attribution] could not happen while waiting). Parallax's documents also name WAITQMT among the
- `language/pasm2/rdfast.yaml:66` [in N of N] effect: "It can complete before its own hub access (43 of 64 hub alignments at the next instruction; none from 16 clocks): RDBYTE/RDWORD/RDLONG return the previous hub read's data (byte/word at their 
- `language/pasm2/reti1.yaml:9` [attribution] notes: D is INB ($1FF), which is read-only outside a debug ISR, so nothing is written to D (Parallax's documents also give D in the write column). During a debug ISR INB is the writable register IRET0
- `language/pasm2/reti2.yaml:9` [attribution] notes: D is INB ($1FF), which is read-only outside a debug ISR, so nothing is written to D (Parallax's documents also give D in the write column). During a debug ISR INB is the writable register IRET0
- `language/pasm2/reti3.yaml:9` [attribution] notes: D is INB ($1FF), which is read-only outside a debug ISR, so nothing is written to D (Parallax's documents also give D in the write column). During a debug ISR INB is the writable register IRET0
- `language/pasm2/sar.yaml:15` [attribution] Parallax's documents also describe SAR as safe for both signed and unsigned integers.
- `language/pasm2/skipf.yaml:18` [measured] - "In hub execution SKIPF reverts to SKIP behaviour, cancelling instructions in the pipeline instead of stepping over them. In the one pattern measured it followed the pattern like SKIP: with the patt
- `language/pasm2/skipf.yaml:19` [attribution] - "Parallax's documents also give ILLEGAL for SKIPF in hub execution."
- `language/pasm2/stalli.yaml:11` [measured] held: the INT1 branch did not occur in the 16 instructions measured after the trigger,
- `language/pasm2/stalli.yaml:12` [attribution] and occurred once ALLOWI executed. Parallax's documents also
- `language/pasm2/stalli.yaml:14` [measured] TRGINT3 under STALLI have not been measured. The debug interrupt, a hidden interrupt with priority over
- `language/pasm2/subs.yaml:13` [attribution] signed-overflow flag. Parallax's documents also describe C as set (1) if the
- `language/pasm2/subsx.yaml:11` [attribution] non-negative). Parallax's documents also describe C as set (1) if the result is
- `language/pasm2/test.yaml:20` [tested] - Dest is the register whose value will be tested.
- `language/pasm2/testb.yaml:36` [tested] - Dest is the register whose value will have a single bit tested.
- `language/pasm2/testbn.yaml:41` [tested] - Dest is the register whose value will have a single bit tested.
- `language/pasm2/testn.yaml:19` [tested] - Dest is the register whose value will be tested.
- `language/pasm2/tjf.yaml:20` [tested] Dest is tested and if it's full, PC is set to a new relative (#Src) or absolute
- `language/pasm2/tjf.yaml:23` [tested] - Dest is a register whose value is tested for full.
- `language/pasm2/tjf.yaml:53` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/tjnf.yaml:20` [tested] Dest is tested and if it's not full (<> $FFFF_FFFF), PC is set to a new
- `language/pasm2/tjnf.yaml:23` [tested] - Dest is a register whose value is tested for not full.
- `language/pasm2/tjnf.yaml:53` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/tjns.yaml:19` [tested] Dest is tested and if it's not signed (Dest[31] = 0), PC is set to a new relative
- `language/pasm2/tjns.yaml:25` [tested] - Dest is a register whose value is tested for not signed (Dest[31] = 0).
- `language/pasm2/tjns.yaml:50` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/tjnz.yaml:19` [tested] Dest is tested and if it's not zero, PC is set to a new relative (#Src) or absolute
- `language/pasm2/tjnz.yaml:25` [tested] - Dest is a register whose value is tested for not zero.
- `language/pasm2/tjnz.yaml:50` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/tjs.yaml:20` [tested] Dest is tested and if it's signed (Dest[31] = 1), PC is set to a new relative
- `language/pasm2/tjs.yaml:23` [tested] - Dest is a register whose value is tested for sign (Dest[31] = 1).
- `language/pasm2/tjs.yaml:53` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/tjv.yaml:20` [tested] Dest is tested against C and if it has overflowed (Dest[31] != C), PC is set to a
- `language/pasm2/tjv.yaml:23` [tested] - Dest is a register whose value is tested for overflow (Dest[31] != C).
- `language/pasm2/tjv.yaml:53` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/tjz.yaml:20` [tested] Dest is tested and if it's zero, PC is set to a new relative (#Src) or absolute
- `language/pasm2/tjz.yaml:23` [tested] - Dest is a register whose value is tested for zero.
- `language/pasm2/tjz.yaml:53` [attribution, not run] only; not run on the board). Parallax's documents also give the ##Label form a 20-bit signed
- `language/pasm2/trgint1.yaml:14` [measured] did not occur in the 16 instructions measured after the trigger, and occurred once
- `language/pasm2/trgint1.yaml:15` [attribution] ALLOWI executed. Parallax's documents also give: Trigger INT1, regardless of STALLI
- `language/pasm2/trgint2.yaml:13` [attribution] Trigger INT2. Parallax's documents give Trigger INT2, regardless of STALLI mode, and
- `language/pasm2/trgint2.yaml:15` [measured] STALLI has not been measured. TRGINT1 has: in cog execution with STALLI active, the
- `language/pasm2/trgint2.yaml:16` [measured] INT1 branch did not occur in the 16 instructions measured after the trigger, and
- `language/pasm2/trgint3.yaml:13` [attribution] Trigger INT3. Parallax's documents give Trigger INT3, regardless of STALLI mode, and
- `language/pasm2/trgint3.yaml:15` [measured] STALLI has not been measured. TRGINT1 has: in cog execution with STALLI active, the
- `language/pasm2/trgint3.yaml:16` [measured] INT1 branch did not occur in the 16 instructions measured after the trigger, and
- `language/pasm2/xoro32.yaml:23` [tested] - "For each of three nonzero starting states tested ($0000_0001, $DEADBEEF, $0001_0000) the same sequence of results and states is produced on every repetition"
- `language/pasm2/xzero.yaml:43` [attribution] XCONT used everywhere else. Parallax's documents also give %5555_5555 as the ~1/3
- `language/spin2/concepts/basic-io.yaml:343` [attribution] consequence: "On a pin with no smart pin mode, a cog's OUT bit reaches the pin only through that cog's own DIR bit: with one cog at DIR high, OUT low and another at DIR low, OUT high, the pin reads lo
- `language/spin2/concepts/timing_operations.yaml:334` [measured] Subtract the clocks of the measurement itself from a measured duration. A loop that
- `language/spin2/constructs/abort.yaml:239` [tested] Run several validations, fail on any. Each trap must be TESTED - a trap in
- `language/spin2/constructs/blocks.yaml:108` [tested] OBJ is how you build complex systems from tested components.
- `language/spin2/constructs/if_elseif_else.yaml:264` [tested] evaluation_order: "Conditions are tested top to bottom; the first IF/ELSEIF whose condition is non-zero (IFNOT/ELSEIFNOT: zero) runs. AND/OR evaluate both operands, left first."
- `language/spin2/constructs/repeat.yaml:37` [tested] description: "Continue while condition is true; the condition is tested BEFORE each pass, so the body may never run"
- `language/spin2/constructs/repeat.yaml:44` [tested] description: "Continue until condition becomes true; the condition is tested BEFORE each pass, so the body may never run"
- `language/spin2/idioms/cog-operations.yaml:39` [attribution] context: Used as an expression term it returns the cog ID, or $8000_000F with no cog free and all 8 cogs running (test the result with < 0). Parallax's documents also give -1 for no cog free.
- `language/spin2/integration/spin2-pasm2-integration.yaml:414` [attribution] cog_execution: "With the execution pipeline full, an instruction takes as little as 2 clocks. A branch flushes the pipeline, so the first instruction after it takes at least 4 clocks. Parallax's docum
- `language/spin2/methods/cogatn.yaml:22` [attribution] Parallax's documents also give the lower 8 bits of the value as the cog bits.
- `language/spin2/methods/coginit.yaml:54` [attribution] - $8000_000F: no cog free, with COGEXEC_NEW used as an expression and all 8 cogs running. Bit 31 is set, so the long is negative: a test of the result with < 0 tells failure from a cog number, and a t
- `language/spin2/methods/coginit.yaml:127` [attribution] - "S goes to the target cog's PTRB (Parallax's documents differ on whether all 32 bits or S[19:0] are written). The SETQ value, if COGINIT is preceded by SETQ, is written into its PTRA, otherwise PTRA
- `language/spin2/methods/cogspin.yaml:54` [attribution] - $8000_000F: no cog free, with NEWCOG used as an expression and all 8 cogs running. Bit 31 is set, so the long is negative: a test of the result with < 0 tells failure from a cog number, and a test w
- `language/spin2/methods/cogstop.yaml:43` [tested] description: "Stop a driver cog and mark as stopped. The cog is kept as ID + 1: VAR variables start at zero and 0 is a valid cog ID, so a raw ID tested with >= 0 would stop cog 0 when stop_driver() ru
- `language/spin2/methods/cogstop.yaml:71` [measured] - "A smart pin the cog configured (measured on NCO frequency with P_OE; other modes untested) keeps its mode, X and Y. With no other cog holding the pin's DIR high its output stops toggling; raising D
- `language/spin2/methods/locknew.yaml:32` [tested] - description: "Complete lock lifecycle. The lock is kept as its number + 1: VAR variables start at zero and 0 is a valid lock number, so a cleanup() before any init() returns nothing, where a raw num
- `language/spin2/methods/lockret.yaml:25` [tested] description: "Clean shutdown with lock release. VAR variables start at zero and 0 is a valid lock number, so the lock is kept as its number + 1: a stop() before any LOCKNEW then returns nothing, where
- `language/spin2/methods/pinfloat.yaml:31` [tested] variable is tested before use: `if pin >= 0`. Note the guard itself must be a
- `language/spin2/methods/pinhigh.yaml:30` [tested] variable is tested before use: `if pin >= 0`. Note the guard itself must be a
- `language/spin2/methods/pinlow.yaml:30` [tested] variable is tested before use: `if pin >= 0`. Note the guard itself must be a
- `language/spin2/methods/pinread.yaml:32` [tested] variable is tested before use: `if pin >= 0`. Note the guard itself must be a
- `language/spin2/methods/pinstart.yaml:41` [tested] variable is tested before use: `if pin >= 0`. Note the guard itself must be a
- `language/spin2/methods/pintoggle.yaml:31` [tested] variable is tested before use: `if pin >= 0`. Note the guard itself must be a
- `language/spin2/methods/pinwrite.yaml:32` [tested] variable is tested before use: `if pin >= 0`. Note the guard itself must be a
- `language/spin2/methods/wrpin.yaml:63` [on silicon] -- ON SILICON, OUT runs the ADC only while TT bit 0
- `language/spin2/operators/op_rand.yaml:14` [on silicon] returns: "The pseudo-random value. Results recorded on silicon for the starting states $0000_0001, $DEAD_BEEF and $0001_0000 included values with bits set in bits 31..24 (for example $D719_4AE8). Not 
- `language/spin2/patterns/implementation/spin2_cog_management.yaml:305` [tested] description: "Not returning locks exhausts the 16 available locks. The correct form keeps the lock as its number + 1: VAR variables start at zero and 0 is a valid lock number, so a stop() that tested 
- `language/spin2/patterns/structural/no_objects.yaml:78` [in N of N] prevalence: "372 of 730 files"
- `language/spin2/preprocessor/define.yaml:8` [tested] Defines a preprocessor symbol that can be tested with #IFDEF or #IFNDEF
- `language/spin2/preprocessor/preprocessor-overview.yaml:342` [tested] portable: "Use presence only, tested with #IFDEF/#IFNDEF; do not rely on a symbol substituting"
- `language/spin2/preprocessor/warn.yaml:65` [tested] #WARN "EXPERIMENTAL_FEATURE is not fully tested - use at your own risk"
- `language/spin2/special-symbols/double_at.yaml:64` [attribution] retrieves absolute addresses. From Parallax documentation.
