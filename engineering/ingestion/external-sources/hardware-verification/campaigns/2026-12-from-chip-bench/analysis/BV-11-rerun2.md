# BV-11 async-serial, re-run 2 (diagnostic run): the hub overwrite

2026-12-15. Log `bench/logs/headless_261215-181219.log` (runner timeout, 120 s). Program `tests/test-bv-11-async-serial.spin2` at HEAD f47e9e69, the version run (a scratch `pnut-ts -d` compile succeeds; the build file `bench/build/test-bv-11-async-serial.bin` was not compared byte for byte for this program, only BV-08's was). No hardware; read from the log, the source and the Silicon Doc.

Script: `/tmp/claude-1000/s/525132025012/scratchpad/r2g/decode_dump.py` (`python3 -I decode_dump.py <log> 2`).

## 1. Log integrity

- 67 lines; program output L21 (title) to L63 (`DIAG CT clocks across waitms(1)`, 18:12:20.551). L64 `Timeout expired` 18:14:19.234, 120.0 s after the start. No `--- end of report`, no program `=== END ===` (the only one is the runner header, L4). The run stopped printing at 0.3 s and sat silent for 119 s.
- No `[CUT]`, no ENGINE HANG line. Whole up to its stop.
- L51 `rows: row 0 of 655 at CT ms 0`, then two "first engine" blocks (L52-L57 and L58-L63). The second block printing "first engine" again means `engCount` read 1 again on a later engine, though `engCount := 0` is only in `main` (L545). `engCount` is a VAR at object offset `$11078` (scratch map), far from hub low. **Unexplained**; recorded, not chased. Either the second block is a run of the same row's later runs and `engCount` was reset, or the first block's counter was disturbed; the log does not tell.
- The clkfreq line before the first engine is `$0BEB_C200` and `waitms(1)` is 200,144 CT clocks (L28), the fixed 100 ms wait shows 89 to 105 ms by the host's batched stamps (.291 or .275 to .380): the time base was intact before the engine.

## 2. The reading

**clkfreq and clkmode are at `$44` and `$40`**, not `$14`/`$18` (see BV-08-rerun2.md section 2; `clock_system.yaml` lines 28-37). The dump `$00..$3C` does not contain them. L54 prints clkfreq `$FFFF_FFFF`, clkmode `$FFFF_FFFF`; L60 prints `$AAAA_AAAA` for both. At least `$00..$47` was overwritten each time.

**The bytes are the engine's capture, and for this program the start is proven.** The dump after the first engine (L55, L56) is 64 bytes, 256 samples of the 2-pin capture (CAP_WORD `$D088_0200`: 2 pins, one sample a clock, 512 samples, 4 samples a byte, low sample first; lane 0 = P4's IN, lane 1 = P5's IN). Decoded (script):

| lane | levels over samples 0..255 |
|---|---|
| 0 (P4) | 1 for samples 0..24 (25 samples), 0 for 25..112 (88 samples), 1 from 113 |
| 1 (P5) | 1 throughout |

Row 0 is a STEP row: P4 plain, DRVL at T0 + EN_CLKS (16), DRVH at T_W + k = T0 + 104 + k (k = 0 for row 0) (engine L2074-L2101: the DRVL at the first CT1 target, `.step` L2097; CON L373-L375: EN_CLKS 16, W_CLKS 104). The low stretch is 104 - 16 = 88 samples: exactly the design. Both edges show the same 9 clocks from instruction to sample (16 + 9 = 25; 104 + 9 = 113). **So the data is this row's capture from its sample 0, and sample 0 is at hub address 0.** That is proven by the 25/88 match, not just by shape.

The second dump (L61, L62) is 256 samples with lane 0 = 0 and lane 1 = 1 throughout: a quiet capture with the pad low, a different stream from the first (a STEP row's edges would show). It is another engine's capture, again starting at hub 0 (the whole dump is new data; the first dump's edges are gone).

Lane 1 (P5) is 1 for all 256 samples while the pad (lane 0) goes 1, 0, 1. The design says lane 1 = the pad for a plain monitor. BV-08's lane 1 is likewise 1 throughout. Not explained here (the BV-07 engine configures P5 the same way). It does not bear on where the stream lands.

**The time base after the overwrite.** `waitms(1)` read 4,295,104 clocks (L57) and 2,863,456 (L63): unsigned clkfreq / 1000 (4,294,967 and 2,863,311) plus 137 and 145 clocks of call overhead. So Spin2's `waitms` divides the unsigned clkfreq; with `$FFFF_FFFF` one `waitms(1)` is 21.5 ms. This also explains the round-1 "2 to 16 ms" timeouts of `waitus(10)`-based polls without needing the engine to hang: a clkfreq of `$FFFF_FFFF` makes `waitus(10)` 43 ms, a clkfreq of 0 makes it 0.

**After L63.** Nothing for 119 s, no ENGINE HANG (a CT-bounded wait would have printed one). Cog 0 stopped producing output; cause not observed. The second `DIAG after the first engine` at L60 is followed by only the 21 ms-scale `waitms` of L63, and then silence.

## 3. Cause, at its strength

| Statement | Strength |
|---|---|
| The first engine completed (L53: `done long 1`, "1 - done"). | Proven. |
| The capture stream of the first engine begins at hub 0 sample 0 (25/88/113 match the design to the clock). | **Proven.** |
| That means the FIFO's write pointer for this capture was 0 (or the stream was relocated to 0 by some mechanism with the same effect). | Proven as an effect; the mechanism is not shown. |
| Why the pointer is 0. | **Not established**; candidates in section 4. |
| Silence after L63. | Not explained. |

## 4. The mechanisms asked about

- **A WRFAST pointer of 0.** Matches the effect. The source: `set_row` clears the block (`longfill(@blk, 0, BK_LONGS)`, L774) and then sets `blk[BK_ADDR] := @cap` (L775) per row, before the engine starts (L899-L900), so cog 0 hands over a non-zero address. The engine reads `PAR_N` = 15 longs (BK_KIND 1 .. BK_ADDR 15) in one `setq` block into `kind_..addr_` (15 registers, same order) and executes `wrfast #0, addr_` (L2059). The source gives `addr_` = `@cap`. A zero there is not explained by reading.
- **FIFO wrap / block count.** WRFAST `#0` is no wrap (SD:3020). 128 bytes cannot reach 1 MB. Against.
- **COGSTOP with the FIFO unflushed.** The data is the *first* samples at hub 0, not the last bytes of the buffer, and the engine's 10,000-clock drain (L2153) precedes XSTOP. Lingering data (SD:3120) would be the tail. Against as the cause of this placement.
- **Something else.** BV-07, BV-09, BV-14 and BV-15, whose captures land in their buffers, write the hub only at the end of the engine; this engine writes stage 2 (L2049) before WRFAST and stage 3 and 4 after it (L2155, L2162). BV-09 and BV-15 read the block through a register pointer; this engine through `ptra[idx]`. These are correlations, not causes.

## 5. Silicon behaviour or program defect?

Not decidable here. Nothing in the Silicon Doc says a WRFAST at a non-zero address can write at 0. No finding is claimed.

## 6. Did any row produce valid data?

No. The first row's capture is the only capture seen and it sits at hub 0, not in `cap`; the arms read `cap` (L852, `pRef`). Nothing was decoded from `cap`. 0 of 655 rows have a reading.

## 7. Proposed fix (a proposal; the program is not edited)

**Not safe to apply as a single blind change** (cause of the pointer unestablished).

1. **Correct and widen the DIAG** as for BV-08: clkmode `$40`, clkfreq `$44`; dump `$00..$7C`; after the first engine print the first eight longs of `cap` and `@cap`. Safe (cog 0 reads only).
2. **The experiment:** compute the block pointer in a register (`mov p_, ptra`, `add p_, #BK_KIND * 4`, `setq #PAR_N - 1`, `rdlong kind_, p_`) as BV-09 does, and move the stage-2 write after the capture. If the hub low stays clean the difference is found.
3. **Save and restore clkfreq and clkmode** around each engine (print them), so a repeat does not take the time base with it. Safe.
4. Do not rely on the flush: BV-11 stays unflushed by design, as the review said; BV-12's flush result (BV-12-rerun2.md) does not support it as the cure.

Safe without another round: 1 and 3. Item 2 is the experiment.

## NOT CHECKED

- The runtime value of `addr_`.
- Why `engCount` read 1 on a second engine (L58).
- Why nothing printed after L63.
- Why lane 1 reads 1 while the pad is low.
- The extent of the overwrite beyond `$47` (a 128-byte capture from hub 0 would cover `$00..$7F`; the dump stops at `$3C`, and clkfreq is read at `$44`).
- Whether the build's `.bin` equals a scratch compile for this program.
