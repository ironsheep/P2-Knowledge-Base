# BV-08 output-mode-timing, re-run 2 (diagnostic run): the hub overwrite

2026-12-15. Log `bench/logs/headless_261215-181109.log` (runner timeout, 60 s). Program `tests/test-bv-08-output-mode-timing.spin2` at HEAD f47e9e69, the version run: a scratch compile with `pnut-ts -d` (1.55.13) reproduces `bench/build/test-bv-08-output-mode-timing.bin` byte for byte (`cmp`, 37,835 bytes). No hardware was used; everything below is read from the log, the source and the Silicon Doc.

Scripts: `/tmp/claude-1000/s/525132025012/scratchpad/r2g/decode_dump.py` (decodes the DIAG hub dumps as streamer data; `python3 -I decode_dump.py <log> 4`). The scratch compile and its `.lst`/`.map` are in `/tmp/claude-1000/s/525132025012/scratchpad/r2g/src/`.

## 1. Log integrity

- 52 lines. Program output runs from L21 (title) to L48 (`DIAG CT clocks across waitms(1)`, host stamp 18:11:10.818). L49 `Timeout expired` is 18:12:09.544, 59.998 s after the session start: the runner's 60 s limit.
- No `--- end of report` line and no `=== END ===` line from the program (the only `=== END ===` in the file is the runner's header, L4). So the run did not finish; it stopped printing 0.8 s after the download and sat silent for 59 s.
- No `[CUT]`, no ENGINE HANG line. The log is whole up to its stop; nothing is known to be missing before L48.
- L44 and L45 are the first-engine lines. L44 `done flag 1, stage 4` is read right after COGINIT returns: the print of that line (about 40 characters) takes cog 0 longer than the engine's 12,000-clock tail (60 us), so "the engine has barely begun" is not true by the time of the read. L45 `after its wait: done flag 1, stage 4`. **The first engine reached its stage 4 and wrote its done flag.** It did not hang.

## 2. The reading

**Where clkfreq and clkmode are.** The programs' DIAG lines and the rig reviews speak of clkfreq "at `$14`" and clkmode "at `$18`". They are at LONG[`$44`] and LONG[`$40`] in a Spin2 program (`deliverables/ai/P2/architecture/clock_system.yaml` lines 28-37; `language/spin2/system-variables/clkfreq`: `$00044`). The dump `$00..$3C` (L25, L26, L46, L47) therefore does not contain them; the `clkfreq`/`clkmode` the DIAG line prints (L24, L45) are the real ones, read through the variable. L45 prints clkfreq `$EEEE_EEEE` and clkmode `$EEEE_EEEE`, so **at least `$00..$47` was overwritten**, and the dump shows `$00..$3F` all non-zero (16 of 16 longs) against 0 of 16 before the engine (L25, L26). The extent past `$47` is not observed.

**What the bytes are.** Decoded as the capture engine's own stream (CAP_WORD `$E088_0200`: 4 pins, one sample a clock, 512 samples, low sample first in a byte; lane n = P(4+n)), the 64 bytes are 128 samples:

| lane | pin | levels over samples 0..127 |
|---|---|---|
| 0 | P4 | 0 throughout |
| 1 | P5 | 1 throughout |
| 2 | P6 | 0 for samples 0..38, 1 from 39 |
| 3 | P7 | 0 for samples 0..38, 1 from 39 |

Lanes 2 and 3 rise together at sample 39. The design puts the marker's `DRVH P6` at the capture's target + 32 (MK_CLKS), and P7 reads P6's pad (lane 3 = the marker, `k_lanes` requires it on lane 2's sample). 39 = 32 + 7; BV-11's DRVL/DRVH show 9 clocks from the instruction to the sample (see BV-11-rerun2.md). So the bytes are this engine's own capture data, **proven by shape** (pin patterns of the program's own four lanes; nothing else in the program produces that stream).

**Where the stream starts: not fully proven for BV-08.** In BV-11 the stream starts at sample 0 at hub `$00` (see BV-11-rerun2.md; the DRVL/DRVH edges at 25 and 113 match EN_CLKS 16 and W_CLKS 104 to the clock). BV-08's stream is consistent with starting at sample 0 at `$00` (the marker at 39 is the design's), but two things in these 128 samples do not match arm K row d = 0 as designed:

1. Lane 0 and lane 1 should both rise at the marker + 64 + d, that is at about sample 103, inside the 128 visible. Lane 0 never rises, and lane 1 is high from sample 0.
2. Lane 1 = P5 = "P4's pad", and it stays 1 while lane 0 = P4's own IN stays 0.

BV-11's dump shows the same constant-1 lane 1 while its lane 0 follows the P4 pad. So P5's monitor reading 1 regardless of P4 is the same in both, and is not explained here. The missing lane-0 rise at about sample 103 is specific to BV-08 and is **not explained**: either the `A_DRVH` action did not run, or the visible 128 samples are not row d = 0's stream from sample 0. This does not change the main finding (capture-shaped data sits at hub `$00..`), but it means BV-08's "sample 0 is at `$00`" is a lead, BV-11's is proven.

**The hub low overwrite explains the stop at L48, but not why nothing printed after it.** After L45 the clkfreq is `$EEEE_EEEE`. L48 `waitms(1) = waitus(1000) = 52,383` clocks. For BV-11's two cases the same lines equal clkfreq / 1000 (unsigned) to within 150 clocks (4,295,104 against $FFFF_FFFF / 1000 = 4,294,967; 2,863,456 against $AAAA_AAAA / 1000 = 2,863,311). For `$EEEE_EEEE` the same rule gives about 4,008,636. BV-08 gives 52,383, twice, which fits neither. Unexplained; recorded.

After L48 the program should have run decode(), 17 more engines and printed arm K's lines. It printed nothing for 59 s and no ENGINE HANG. A CT-bounded wait cannot produce that (`wait_done` is bounded at 20,000,000 CT clocks and prints). So cog 0 itself stopped producing output, or was stuck in code that is not CT-bounded. **The cause of the silence is not established** from this log. The overwritten region is where the Spin2 clock variables are; whether the overwrite reaches other runtime state is not observed (the dump stops at `$3C`).

## 3. Cause, at its strength

| Statement | Strength |
|---|---|
| The first engine completed (stage 4, done 1). | Proven (L44, L45). |
| Hub `$00..$3F` (and at least up to `$47`) now holds data decoded as this engine's own capture (marker lanes 2 and 3 rise together at sample 39). | Proven by shape. |
| That data is a capture stream written starting at hub address 0, from sample 0. | **Lead** for BV-08 (marker timing fits; lane 0/1 do not). Proven for BV-11. |
| Why the pointer is 0 (WRFAST pointer register read as 0 / FIFO wrap / block count / unflushed COGSTOP / other). | **Not established.** See section 4. |
| That the missing flush causes it. | Not supported: see BV-12-rerun2.md (flush present, hub still ends up clobbered or the capture still fails). |

## 4. The mechanisms asked about

- **A WRFAST pointer of 0.** The only reading under which the stream's first sample lands at `$00`. The source loads the pointer from `blk[BK_ADDR] := @capBuf` after `longmove(@blk, @spec, BK_LONGS)` (L999-1002), the block read `setq #IN_N - 1 / rdlong b_mode, ptra[BK_MODE]` covers `b_mode..b_win` with `b_addr` fourth (BK_ADDR = 4; IN_N = 19 = BK_MODE 1 .. BK_WIN 19), and `wrfast #0, b_addr` is at L3400. By reading, `b_addr` is `@capBuf`. A runtime pointer of 0 is therefore not explained by the source. The same read form (a `setq` block read through `ptra[idx]`) is in BV-12's EV and TM engines, which ran (hub dump intact after the first of them, BV-12 L52-L54) before any WRFAST engine did (BV-12-rerun2.md), so the block read alone is not shown to be the difference.
- **The FIFO wrapping / the block count running out.** WRFAST `#0` means no wrap until the whole 1 MB map has been sequenced (SD:3020; `fifo.yaml` `D_bits_13_0`). 256 bytes cannot reach it. Against.
- **A COGSTOP with the FIFO unflushed.** SD:3120 says to `WAITX #20` first "to allow time for any lingering FIFO data to be written to the hub". It concerns the last data, which would land at the end of the buffer, after a 10,000-clock drain already passed (`DRAIN_CLKS`, L528). It does not put the first sample at address 0. Against as the cause of the observed placement. (It may still be a real hazard; nothing here tests it.)
- **Something else.** Candidates the source cannot exclude: the pointer register `b_addr` taking a value the log cannot show; an effect of hub writes issued before WRFAST (the engine writes stage 1 and stage 2 before it, L3380, L3399; BV-07, BV-09, BV-14 and BV-15, whose captures work, write the hub only at the end); an effect of the `setq` block read form. The three programs share the stage-write + `ptra[idx]` block-read shape; BV-07/09/14/15 do not. That is a correlation across five programs, not a cause, and BV-12's EV engine shares the shape without a WRFAST.

## 5. Silicon behaviour or program defect?

Not decidable from this log. The Silicon Doc documents WRFAST's operands and the COGSTOP caution (SD:3020-3043, SD:3120); nothing found documents a write landing at hub 0 from a WRFAST at a non-zero address. No finding is claimed. The proven programs BV-07, BV-09 and BV-15 run the same WRFAST/XINIT/XSTOP/COGSTOP shape and give captures in their buffers, which makes a plain silicon FIFO fault unlikely and points at a difference in these three engines, but "unlikely" is not a test.

## 6. Did any row produce valid data?

No. The run stopped inside arm K's first row (the engine of row 0 run 1 completed; `decode()` and the later 17 engines produced no output). 0 of 798 rows have a reading. L44-L48 are diagnostics only.

## 7. Proposed fix (a proposal; the program is not edited)

**Not safe to apply as a single blind change.** The cause of the pointer is not established, so no change can be promised to cure it. The minimal set that is safe and makes the next run decisive:

1. **Correct the DIAG addresses and widen the dump.** clkmode is LONG[`$40`], clkfreq LONG[`$44`]; dump `$00..$7C` (32 longs) so both are in view, and print the first eight longs of `capBuf` and `capBuf`'s address after the first engine. The next run then separates "pointer 0" (capBuf still the FILL byte `$A5`, hub low full) from "buffer written and hub low also written". Safe: cog 0 reads only.
2. **Change one thing in the engine, the one that restores the proven shape:** compute the block pointer in a register as BV-09 and BV-15 do (`mov p_, ptra`, `add p_, #BK_MODE * 4`, `setq #IN_N - 1`, `rdlong b_mode, p_`) and write stage 1 and stage 2 after the capture instead of before WRFAST (or not at all for the first run). BV-08 then equals BV-15's engine in every respect except its timed section. If the hub low stays clean, the difference is found; if it does not, the pointer is not a block-read effect.
3. **Make the failure harmless meanwhile:** save `clkfreq` and `clkmode` before the first engine and restore them (and print them) after every engine, so a repeat cannot hide the arm's later lines behind a corrupted time base. This hides nothing: the capture would still fail its controls, which print.

Safe to apply without another round of discovery: item 1 and item 3. Item 2 is the experiment; whether it cures the overwrite is unknown until the run.

## NOT CHECKED

- Whether `b_addr` held `@capBuf` at run time (no instrument prints it).
- Why nothing printed after L48 (cog 0 stopped; cause not observed).
- Why `waitms(1)` read 52,383 clocks at L48.
- Whether the missing lane-0 rise in the visible 128 samples is a missing DRVH or a different stream position.
- The extent of the overwrite beyond `$47`.
- A recompile of the other programs' engines for byte-level comparison (read at source level only).
