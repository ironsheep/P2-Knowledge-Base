# P-I and P-O, Visit-1B: second read (2026-11-12)

Logs (git-ignored, `grep -a`), cited `PI:N`, `PO:N`, `V1-PO:N` by line:
`tests/logs/debug_261112-153248.log` (P-I, 943 lines), `debug_261112-153332.log` (P-O, 961), `debug_261112-134447.log` (Visit-1 P-O, 886). `tests/` = `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/`.

Order kept: sections 1-3 were derived from the raw lines before `pi-po-1b-analysis.md` was opened; section 4 is the ruling on the draft.

## 1. P-I, derived from the raw lines

Row format `[class value kind ret x snap0 snap pa pb]` (PI:15 legend); `snap0`/`snap` = GETBRK WC before/after the set-up. Gate in source `sbad` (`test-evidence-trust-pi-sbranch-aug.spin2:645-659`): PAT set needs bit 8 = 1, PAT clear bit 8 = 0, XMT set bits 10 and 11 = 1, XMT clear bit 10 = 0 (`BK_PAT 8, BK_XMT 10, BK_XFI 11`, lines 253-255). A row with `repeats agree 1` prints repeat 0 only (`prow`, source 929-941), so the other two repeats equal it in every printed field, `snap0` and `snap` included; `agree 0` rows print all three.

| Case | Set-up and GETBRK snap0 -> snap (printed lines) | Gate | Far form (T) | Verdict line |
|---|---|---|---|---|
| cog JPAT | P set `$70 -> $170` (PI:306); N clear `$70 -> $70` (307); T set `$70 -> $170` (308) | held; `checked 9, not as intended 0` PI:309 | class 2, `$0004_00C0`, kind 3, ret `$0004_00C4` (308); near P class 1 ret `$C1` (306); near N class 4 (307) | PI:310 PC PLUS FIELD |
| cog JNPAT | P clear `$70 -> $70` (315); N set `$70 -> $170` (316); T clear `$70 -> $70` (317) | held; PI:318 | same T values (317) | PI:319 |
| cog JXMT | P set `$70`,`$1870`,`$1870 -> $1C70` (340-342); N clear `$1870 -> $70`, `$70 -> $70` x2 (343-345); T set `$70`,`$1870`,`$1870 -> $1C70` (346-348) | held; PI:349 | class 2, `$0004_00C0`, ret `$0004_00C4` x3 (346-348) | PI:350 |
| cog JNXMT | P clear `$1870`,`$70`,`$70 -> $70` (355-357); N set `$70`,`$1870`,`$1870 -> $1C70` (358-360); T clear (361-363) | held; PI:364 | class 2, `$0004_00C0`, ret `$0004_00C4` x3 (361-363) | PI:365 |
| hub JPAT | P set `$1870 -> $1970` (770); N clear `$1870 -> $1870` (771); T set `$1870 -> $1970` (772) | held; PI:773 | class 1, value 0, kind 3, ret `$C9C4`; label `$C9C0` (769, 772); near P ret `$C95C` (770) | PI:774 LANDS ON LABEL |
| hub JNPAT | P clear (779), N set `$1870 -> $1970` (780), T clear (781) | held; PI:782 | ret `$CF0C`, label `$CF08` (778, 781) | PI:783 |
| hub JXMT | P set one printed rep `$1870 -> $1C70` (804); N clear (805-807); T set `$70`,`$1870`,`$1870 -> $1C70` (808-810) | held; PI:811 | ret `$DEE4` x3, label `$DEE0` (803, 808-810) | PI:812 |
| hub JNXMT | P clear (817-819); N set (820-822); T clear (823-825) | held; PI:826 | ret `$E42C` x3, label `$E428` (816, 823-825) | PI:827 |

Words, all four cog and hub: AUGS `$FF00_01FF`, field `$0003_FED1` = expected, near S `$01F7` = expected (PI:302-305, 311-314, 336-339, 351-354 and the hub twins). Cog far-pair, near-form words: JPAT `$FBCC_10D1`/`$11F7`, JNPAT `$30D1`/`$31F7`, JXMT `$14D1`/`$15F7`, JNXMT `$34D1`/`$35F7`. Hub far words equal the cog template's (`... 1` on PI:769, 778, 803, 816).

Facts from the arithmetic: `$1EF + $3FED1 = $400C0` (the landing); `$1EF - $0C0 = 303`; `2^18 - 303 = $3FED1`. Hub block labels `$C9C0`, `$CF08`, `$DEE0`, `$E428`: stride `$548` = 1,352 bytes (`HB_SZ`, source 217); near P ret = T ret - `$68` in all four.

Set-up gate facts that bound what may be said:
- `snap0` has bit 8 (PAT) and bit 10 (XMT) clear before every set-up that is printed, so the flag was raised by the set-up and was not left over.
- Bit 11 (XFI) is already set in `snap0` of the `$1870` reps, so in those reps the XMT-set gate's bit-11 half passed on a leftover, not on the set-up. Only bit 10 has the clear-before / set-after proof in every rep.
- The log shows which set-up produced which flag word. It does not show what raised the flag (PAT transition, XCONT takeover); that is not for an entry.

Totals: `SUMMARY cog ... 0 46 0 0 0 0; DJNZ control reproduced EF-107 1` (PI:935); `SUMMARY hub ... 46 0 0 0 0 0; ... 1` (PI:938). `grep -ac "not as intended 0"` = 8 (4 cog 309, 318, 349, 364; 4 hub 773, 782, 811, 826). No RIG FAIL, HUNG or OTHER outside the legend and SUMMARY header lines (grep).

Verdict P-I new items: cog JPAT, JNPAT, JXMT, JNXMT = PC PLUS FIELD `$0004_00C0` with the set-up gates held; hub the same four = LANDS ON LABEL (label + 4); both match the 42 others.

## 2. P-O, derived from the raw lines

### Arm W (PO:636-714)

Premises: POLLXMT state 0 C = 1 with GETBRK XMT bit 1 (PO:638-639); state 1 C = 0, bit 0 (641-642); state 3 C = 0, bit 0 (644-645); `W POLLXMT premises ... -1 -1 -1` (PO:664). SETQ controls: event first from preset %11 writes the named flag(s) 0, the unnamed kept, 4 clocks, bit 1, all three forms (PO:646-657 region); timeout first from preset %00 writes 1 in `$17B` = 379 clocks (PO:652-663 region); `... -1 -1` (PO:665); in-run control `-1` (PO:666).

Six cells, each two presets (%11, %00), each run `repeated $FFFF_FFFF`:

| Cell | %11 (C, Z after; clocks; XMT bit) | %00 | Reading line, verdict |
|---|---|---|---|
| state 0 WC | 0, 1; 2; 1 (PO:667-669) | 0, 0; 2; 1 (670-672) | PO:673 premise `$FFFF_FFFF`; PO:674 CLEARED |
| state 0 WZ | 1, 0; 2; 1 (675-677) | 0, 0; 2; 1 (678-680) | 681; 682 |
| state 0 WCZ | 0, 0; 2; 1 (683-685) | 0, 0; 2; 1 (686-688) | 689; 690 |
| state 1 WC | 0, 1; `$EA`; 0 (691-693) | 0, 0; `$EA`; 0 (694-696) | 697; 698 |
| state 1 WZ | 1, 0; `$EA`; 0 (699-701) | 0, 0; `$EA`; 0 (702-704) | 705; 706 |
| state 1 WCZ | 0, 0; `$EA`; 0 (707-709) | 0, 0; `$EA`; 0 (710-712) | 713; 714 |

Unnamed flag keeps its preset in all 12 runs (WC leaves Z = preset Z, WZ leaves C). What the cells show for state 1: XMT bit 0 and poll C = 0 just before the wait (premise), the wait returned after 234 clocks. That the wait returned shows the flag came up while waiting. It does not show what brought it up. The Visit-1 log had RIG FAIL on all six (V1-PO:664-698); the SETQ-less result is new.

### Arm A (PO:790-956)

Fixed pairing NO TORN VALUE SEEN for long offset 1, 2, 3 and word offset 3 (PO:892-895). Sweep: 7 cog pairings x 4 lags; every one of the 56 (phase, case) lines `runs overlapped of 4  4`, `reads 160_000`; crossing cases 1-4 `torn 0` in all 7 phases (checked d = 1, 2, 7 verbatim PO:897-904, 905-912, 945-952; counts `grep -ac "A sweep torn run"` = 0); controls case 6 and 7 tore in every phase (e.g. 52_315 and 51_436 at d 1), cases 0 and 5 never. Verdict lines PO:953-956 all `NO READING ... absence is not called NOT OBSERVED`. `grep -ac "NO READING"` = 40; the other 36 are legend or field text. Reading: NO READING by design, no entry; the wording that must not be served from it: "never torn in the tested phases" (hub phase assumed from cog numbers, line 953's own words).

### Arm C hub operations, EF-182, Visit 1 against 1B, row by row

Both logs print the block at the same line numbers (386-491; verdicts 492-516), so each row below is the same line in both. Columns: `mean period` (DRAIN/FILL) or `op clocks` (WAIT) and `largest stamp interval`, the last line of each case.

| Position, op | V1 | 1B | Lines (V1 = 1B) |
|---|---|---|---|
| WAIT NOP | 4 | 4 | 388 |
| WAIT RDLONG | 14 | 12 | 391 |
| WAIT WRLONG | 8 | 6 | 394 |
| WAIT RDBYTE | 14 | 12 | 397 |
| WAIT WRBYTE | 8 | 6 | 400 |
| WAIT COGID | 6 | 6 | 403 |
| WAIT SETQ+RDLONG x4 | 17 | 15 | 406 |
| WAIT WAITX #8 | 12 | 12 | 409 |
| WAIT WAITX #40 | 44 | 44 | 412 |
| DRAIN NOP | 8 / 8 | 8 / 8 | 415 |
| DRAIN RDLONG | 16 / 18 | 16 / 16 | 418 |
| DRAIN WRLONG | 15 / 16 | 14 / 16 | 421 |
| DRAIN RDBYTE | 16 / 18 | 16 / 16 | 424 |
| DRAIN WRBYTE | 15 / 16 | 14 / 16 | 427 |
| DRAIN COGID | 14 / 16 | 14 / 16 | 430 |
| DRAIN WAITX rungs (ops 7-16) | 10..30 | 10..30 | 433-460 |
| FILL (NOP, RDLONG, WRLONG, RDBYTE, WRBYTE, COGID, rungs) | 16/16, 24/24, 16/16, 24/24, 16/16, 16/16, 24/24, 24/24, 32/32, 32/32 | identical | 463-490 |

Also identical in both: the 9 `clean` flags (WAIT NOP-to-WAITX all `-1` bar `WAITX #40`; DRAIN NOP `-1`, rest 0; FILL NOP, WRLONG, WRBYTE `-1`, rest 0), every read-back value list (`$FFFF_FFFD ...`), `hub op controls clean ... -1 -1 -1` (491), `WAITX #40: LOST` (492), `WAIT ... UNDISTURBED` x6 (493-498). Different: two DRAIN/FILL verdict lines. V1-PO:502 WRLONG and V1-PO:506 WRBYTE `NOT SEPARABLE FROM TIME, no WAITX rung has this period` (mean periods 15); PO:502, 506 `AS THE WAITX OF EQUAL PERIOD ... the rung case is 17` (mean periods 14). The other seven (RDLONG 18, RDBYTE 18, COGID 17, FILL RDLONG 32, WRLONG 30, RDBYTE 32, WRBYTE 30) read the same text.

Which values changed: 5 of the 7 hub-op WAIT rows by exactly -2 clocks (RDLONG, WRLONG, RDBYTE, WRBYTE, SETQ+RDLONG x4); DRAIN WRLONG and WRBYTE mean period 15 -> 14; DRAIN RDLONG and RDBYTE largest interval 18 -> 16. Which did not: every operation that takes no hub-RAM address or is a `WAITX` (NOP, COGID, WAITX #8, WAITX #40, every DRAIN/FILL rung), DRAIN COGID, all FILL rows, every clean flag, every list of values read, the WAIT 6-of-6 UNDISTURBED result and the two controls.

Does anything in the logs show the placement changed:
- Binary: 58,800 bytes (V1-PO:14) against 60,875 (PO:14).
- INIT line: `$0FA8 $0000_F1BC jump` (V1-PO:19) against `$0FA8 $0000_FCAC jump` (PO:19), a difference of `$AF0` = 2,800 bytes. What that second number is, the log does not say.
- Image longs (lines 21-26 in both): X 203, L 168, C 474, S 125, A 190 equal in both; W 123 (V1) against 130 (1B). The C-arm cog image is the same size.
- Hub address of each op name (the first value after `op name, -; values`, source line 1525 `nth(@chopn, op)`): V1-PO:387 `$478C`, 390 `$4792`, 393 `$479B`, 396 `$47A4`, 399 `$47AD`, 402 `$47B6`, 405 `$47BE`, 408 `$47F0`, 411 `$4843`; PO:387-411 `$4804`, `$480A`, `$4813`, `$481C`, `$4825`, `$482E`, `$4836`, `$4868`, `$48BB`: every one +`$78` = 120 bytes, spacing between neighbours unchanged. These are the addresses of the op-name strings, not of the loop code and not of the operand the hub operations access.
- Not printed in either log: the loop code address, and the operand buffer the operations access (`setp(3, @hscr)`, source 1502).
- Outside the logs (git, `git diff 5a73787f 922c5b28` on the P-O source, 24 hunks): none inside `c_hubs`/`c_hubverd` (source 1489-1580) or the C-arm worker (DAT from 2968); changes are in the header, CON/VAR, `w_run`/`arm_w`, `arm_a`/`a_*`, the W worker, and one `arace` DAT line. The buffer `hscr` and `chopn` sit later in the DAT than the W worker (source 4172, 4222), so both lie behind the code that grew. That the operand moved by the same `$78` is therefore a source-order inference, not a logged value.

So: the logs support "the two builds differ in size, in a printed INIT value and in the printed hub address of the op-name strings (+120 bytes), with the C-arm cog image and the loop's source unchanged; the hub operations' cost differs as tabled". They do not show the operand's address, its hub slice, or any cause.

## 3. Wording for the arbiter's new entry

The logs support: "the hub-operation costs in the CORDIC loop differ between two builds of the same program whose images sit at different hub addresses", provided that:
- both sets of values are given (the table above, V1 `4, 14, 8, 14, 8, 6, 17` and 1B `4, 12, 6, 12, 6, 6, 15` for the wait position; DRAIN WRLONG/WRBYTE 15 and 14; the verdict flip 7 of 9 to 9 of 9 as WAITX);
- "different hub placement" is stated as what is printed: `.bin` size, the INIT value, and the op-name addresses +`$78`; the loop code and the C-arm cog image did not change;
- it is a regression-role mismatch and says so (§1.6.3: a mismatch starts an investigation, is not evidence the silicon changed); EF-182 frozen, its index row pointing to the new entry, is consistent with what the logs show (EF-182's numbers are exactly what V1 printed).

What must not be claimed: the mechanism (hub slice or egg-beater alignment of the operand, or any alignment at all); that the operand moved (not printed); that the placement is the cause (the builds also differ in arm W and arm A code, in PNut-Term-TS `v1.1.1` against `v1.1.2` (line 2 of each log), and in run time); that all hub operations changed (NOP, COGID, WAITX, all FILL rows did not); that the correlation "only address-taking operations changed" is a rule (it is what these nine rows show; DRAIN/FILL RDLONG and FILL rows with addresses did not change in mean period); that the new values are the right ones (neither build is a reference); that the silicon changed; that the wait position now loses results (it does not: 6 of 6 UNDISTURBED in both).

## 4. Ruling on `pi-po-1b-analysis.md`

Records:

| Draft record | Ruling |
|---|---|
| EF-NNN (cog JPAT, JNPAT, JXMT, JNXMT) | AGREE. Result verbatim (PI:308, 317, 346-348, 361-363, 935 checked); cited lines real. Note, no change to the claim: in the `$1870` reps the XFI half of the XMT-set gate passes on a leftover (section 1); the entry's own "bit 8 and bit 10 clear before the set-up" is the right and true statement. `*KB:*` paths all exist. Not checked by me: `silicon-doc-text.txt:5566, 5571-5575`, CSV rows 189/191, `pasm2-manual-text.txt` lines. |
| EF-NNN+1 (hub) | AGREE on result and lines (PI:769-827, 938; strides and rets reproduce). CLAIM TOO WIDE in Coverage wording only: "each in its own 320-long block (16 sled longs ...) ... the pair 1,340 bytes after the block start and the label 136 bytes after it" mixes two blocks. Source (header 47-50, `HB_*` 212-217): an 18-long near block then a 320-long far block, 338 longs = 1,352 bytes per instruction; the far label is +136 and the far pair +1,340 from the start of the 338-long block. Say 338-long (18 near + 320 far). |
| EF-NNN+2 (WAITXMT, 6 cells) | AGREE on the six CLEARED readings, premises and controls (PO:636-714, 664-666 checked; Result text verbatim). CLAIM TOO WIDE: the title and Coverage say the flag is set "by a queued streamer command taking over", and section 4.1 gives "XCONT takeover at about 256 rollovers". The log shows XMT bit 0 / poll C = 0 before the wait and a 234-clock wait that ended; it does not show what ended it. Use "while the second command was queued behind the first". Also state the presets in the claim (%11 and %00 only; %01 and %10 not run) where it says the other flag "was as it was". |
| Not drafted: POLLXMT as an entry | AGREE (premise only). |
| Not drafted: arm A sweep | AGREE (NO READING by design, PO:953-956; counts reproduce). |
| Not drafted: set-ups' own behaviour (what raises the flag) | AGREE, and keep it out of the three entries' wording. |
| Section 5.1 (EF-182 disagreement) | AGREE on every number in its table (all 12 rows reproduce). CLAIM TOO WIDE: "the worker's hub addresses moved" and "probable cause is the worker's hub slice alignment"; what is printed is the op-name addresses (+`$78`), the INIT value and the `.bin` size; the loop code did not move; the operand address is not printed. "Hub-operation cost depends on slice alignment (EF-144, EF-186)": EF-186 is the +1 crossing premise (PO:791-818); EF-144 I did not open. Its recommendation (an index note only) is superseded by the arbiter's new entry; if the entry is filed, the draft's "9 of 9" must be given as the 1B build's reading next to EF-182's, not as a correction. |
| Section 5.1, "do not touch EF-182" | AGREE. |
| Section 5.2, agreement table | AGREE for EF-136/137/107 (counts in 2.4 reproduce), EF-186 and the arm A rows I read. Not re-derived by me: EF-168-185 rows (X, L, S, rest of C). The VERDICT count rose 84 -> 88: +4 = the arm A sweep lines, consistent with "every verdict equals Visit 1 except the C pair and the W six" (not diffed line by line). |
| Section 6 Applicability for all three | AGREE: SHA-256 of both `.bin` recomputed (`f407f981...a2a4`, `f6c68cc9...bd3a`) and the logs' own `Size:` lines (84,996 / 60,875) agree. |

Served lines wrongly listed (section 7 of the draft):
- Section 7 C lists `architecture/event_system.yaml:39` ("streamer command buffer empty, ready for a new command") and `architecture/interrupts.yaml:339` ("Streamer ready for a new command (event 10)"). Both are event names or labels, not the "flag is set whenever the streamer is ready" rule. The rule itself is at `waitxmt.yaml:26-27`, `pollxmt.yaml:10`, `jxmt.yaml:6`, `jnxmt.yaml:8-9`, `xcont.yaml:46` and `event_system.yaml:132` (`set_by`). Drop :39 and :339 or label them "name only".
- `event_system.yaml:122` (`set_by` for PAT: "After SETPAT: ... == S with C=0, Z=1") lists the condition-true rule; the 1B PAT set-up (`SETPAT #1,#1`, pin goes true) is consistent with it. Only Visit 1's always-true case contradicts "set whenever", and that is the draft's own source, so this line is contradicted by outside evidence only, and only the words "whenever the selected condition holds" in `setpat.yaml:17`; do not cite it as contradicted by 1B.
- Section 7 A (the 46 pages, `branch_addressing.yaml:100`, `jpat.yaml:46-53`): reproduced (`grep -rlF "only backward DJNZ has been run"` = 46). Section 7 B (`waitxmt.yaml:3, 23-24`; the siblings' `no_setq_behavior` at line 3) reproduced. "No served YAML cites EF-182": reproduced (empty).

## Not checked

- Arms X, L, S and the rest of C against Visit 1 line by line; EF-168-181, EF-183-185 rows.
- `silicon-doc-text.txt`, the instruction CSV, `pasm2-manual-text.txt` citations; EF-144; the `waitxfi/waitxro/waitatn` pages beyond line 3.
- The GETBRK bit meanings (bit 8 PAT, 10 XMT, 11 XFI, 12 XRO) come from the source constants and its `SD:2568-2584` citation, not re-read from the silicon document; "bits 4,5,6 = stale SE" in the draft likewise.
- Whether the board, power and temperature were the same in the two P-O runs (the logs do not say).
- What the INIT line's second value is.
- The `.bin` was not recompiled; no source other than the lines cited and the `git diff --stat` / hunk list was read.
