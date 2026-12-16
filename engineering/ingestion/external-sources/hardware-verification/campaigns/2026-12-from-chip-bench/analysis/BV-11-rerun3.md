# BV-11 async-serial, re-run 3 (diagnostic run): the pointer was 0 because the block read starts one long early

2026-12-15. Log `bench/logs/headless_261215-213855.log` (BV-11, 120 s runner timeout). Cross-read: `headless_261215-213844.log` (BV-08, the clean run) and `headless_261215-214055.log` (BV-12, see `BV-12-rerun3.md`). Programs at HEAD 61058d90, `tests/`. No hardware; read from the logs, the sources, the Silicon Doc and `deliverables/ai/P2/language/pasm2/concepts/setq_block_ops.yaml`.

Script: `/tmp/claude-1000/s/525132025012/scratchpad/r3/decode_r3.py` (`python3 -I decode_r3.py <bv11-log> <bv12-log>`): decodes the hub-low dumps as streamer data and replays the block read under two models (index honoured / index overridden with zero).

## 1. The proven cause

**The engine's block read does not start where its source says.** `tests/test-bv-11-async-serial.spin2:2093-2094`:

```
engine          setq    #PAR_N - 1
                rdlong  kind_, ptra[BK_KIND]    ' BK_KIND .. BK_ADDR
```

The Silicon Doc says (SD:3283): "For fast block moves, PTRx expressions cannot have arbitrary index values, since the index will be overridden with the number of longs ... In plain PTRA/PTRB cases, the index will be overridden with zero." `ptra[BK_KIND]` is a non-updating PTRA index expression, so with the SETQ in front the index (BK_KIND = 1) is dropped and the read starts at `ptra + 0` = `blk[BK_DONE]`, not `blk[BK_KIND]`. Every one of the 15 registers `kind_ .. addr_` then holds the long one place EARLIER than intended. The same fact is in the KB (`setq_block_ops.yaml`, the grep hit for "index will be overridden").

BV-11's block (CON L432-L436): BK_DONE 0, BK_KIND 1, BK_K 2, BK_TWN 3, BK_RL 4, BK_TXW 5, BK_TXX 6, BK_W1 7, BK_W2 8, BK_W3 9, BK_NW 10, BK_P5W 11, BK_P5X 12, BK_P5D 13, BK_MID 14, BK_ADDR 15; PAR_N = 15; the registers `kind_ .. addr_` (L2233-L2247) are in the same order. So `addr_` (the 15th register) receives `blk[14]` = BK_MID, which is 0 in every row but the V rows. WRFAST then got address 0 (`wrfast #0, addr_`, L2104) and the capture streamed into hub `$00..$7F`.

### Evidence lines (BV-11 log)

| Log line | Reads | Means |
|---|---|---|
| L56 | `cap` at `$0000_6EA0`; `blk[BK_ADDR]` sent `$0000_6EA0`; `addr_` as the engine saw it `$0000_0000` | cog 0 sent the right address; the register did not hold it. Nothing in the engine writes `addr_` but the block read (the only write is `wrlong addr_, ptra[BK_PTR]` at L2200, which stores it), so the read delivered a different long to `addr_`. **Proven by elimination.** |
| L57 | cap: 0 of 128 bytes differ from FILL; first eight longs `$3C3C_3C3C` | the capture never went to `cap`. |
| L58-L62 | clkfreq `$FFFF_FFFF`, clkmode `$FFFF_FFFF`; hub `$00..$7C` all `$FFFF_FFFF` bar `$04..$1C` | the capture sits at hub `$00..$7F`, covering clkmode `$40` and clkfreq `$44`. |
| L59 decoded (script) | lane 0 (P4): 1 for 25 samples, 0 for 88, 1 for 399; lane 1 (P5): 1 for all 512 | row 0 is a STEP row: DRVL at T0+16, DRVH at T0+104, 9 clocks to the sample, 25 and 113: exactly the design. The stream starts at sample 0 at hub 0 (proven, as in BV-11-rerun2). |
| L63 | `waitms(1)` 4,295,112 clocks | `$FFFF_FFFF / 1000` plus overhead: the time base is the overwritten clkfreq. |

### Which long was delivered: offset of exactly one long early

`addr_ = 0` alone fits any zero long. Three independent checks pin the offset to "one long early":

1. **BV-12, same defect, a non-zero value** (`BV-12-rerun3.md`): its 11-register block read puts `blk[BK_PIN]` into `cp_addr` where `blk[BK_ADDR]` belongs; arm D's pin is 4, and the log prints `cp_addr` `$0000_0004` (L105). Only the offset "one long early" gives 4 from that block (the script replays it).
2. **Lane 1 of this log.** `p5w_` is the 11th register and is meant to be `blk[BK_P5W]` = MON_WORD `$7000_0000` (P5 reads P4's pad, A = relative -1). Shifted, it receives `blk[BK_NW]` = 0: P5 is a plain input on its own floating pad, so lane 1 is 1 for all 512 samples while P4's pad goes low. This is the "lane 1 constant 1" that BV-11-rerun2 and BV-08-rerun2 left unexplained. (A consequence, not a second proof: it holds in both runs.)
3. **Clean control.** BV-08's re-run 3 changed ONLY the read form to a register pointer (`mov p_, ptra / add p_, #BK_MODE*4 / setq / rdlong b_mode, p_`, BV-08 L3423-L3426): its DIAG shows `b_addr` = `capBuf` = `$0002_94E0` (L47), 256 of 256 bytes written (L48), hub `$00..$7C` intact before and after (L50-L53) and at the end (L215-L218), 199 report lines and `=== END ===` (L220-L221).

Strength: **proven** that the read delivered a wrong long to `addr_`; **proven to the strength of SD:3283 plus checks 1 to 3** that it is the documented index override. The proof of the exact offset rests on BV-12 (value 4) and BV-08 (clean with the register form), not on BV-11's zero alone.

### Compare with BV-08's old and new forms

| | read | `b_addr` / `addr_` gets |
|---|---|---|
| BV-08 old (f47e9e69 L3378-3379) | `setq #IN_N-1 / rdlong b_mode, ptra[BK_MODE]` | the 4th register (`b_addr`) = `blk[BK_L]` instead of `blk[BK_ADDR]` (block `BK_DONE 0, MODE 1, K 2, L 3, ADDR 4`); the first arm K row's L is expected 0 (`sp_kl(k, l)`, L855-862; not printed in re-run 2). |
| BV-08 new (HEAD L3423-3426) | `mov p_, ptra / add p_, #BK_MODE*4 / setq #IN_N-1 / rdlong b_mode, p_` | `blk[BK_ADDR]` = `@capBuf` (log L47). |
| BV-11 (HEAD L2093-2094) | the old BV-08 form | `blk[BK_MID]` = 0. |

## 2. Does this explain BV-08's re-run 2 overwrite?

**Yes, by the same mechanism, with one unprinted step.** BV-08's old read is the same `setq` + `rdlong ... ptra[idx]` form; `b_addr` would take `blk[BK_L]` (expected 0), and re-run 2's stream began at hub `$00` (BV-08-rerun2 section 2). Re-run 2 did not print the pointer, so the value of `blk[BK_L]` in that row is unverified. What is verified: the form is identical, and swapping ONLY that form made the program clean (BV-08 re-run 3). Its other re-run 2 oddities (lane 0 never rising near sample 103, lane 1 high from sample 0) follow from the same shifted parameters (every WRPIN/WXPIN word and pin number in the engine came from the neighbouring long); not individually decoded.

**Consequence: the earlier "silicon candidate" readings are withdrawn.** That covers the "pointer = `@cap`, cap all FILL, hub overwritten: the FIFO ignored the pointer, silicon candidate" row of BV-11 round 5 (rig-review/BV-11.md L665), the "Silicon behaviour or program defect? Not decidable" sections of BV-08-rerun2.md and BV-11-rerun2.md, and the "block-read effect only if BV-08 comes back clean" caveat of BV-11 round 5/6 (BV-08 came back clean, so it is the block-read form). No FIFO fault was seen; no finding. The behaviour is documented silicon (SD:3283), the programs misused it. The "one variable" experiments of rounds 5/6 (no stage-2 write before WRFAST in BV-11; fresh streamer state in BV-12) were each run against a defect all three programs shared and each could not cure: those edits are NOT shown to matter either way.

## 3. Is BV-11 fixed by BV-08's read form alone?

For the pointer: yes, that is BV-11's only defective site (section 5; grep over the whole `tests/` tree finds `setq` + `rdlong ... ptra[...]` only in BV-11 L2093-2094 and in BV-12). "Alone" is a prediction, not a result: this engine has never run with correct parameters (every re-run 2 and 3 row ran as a STEP row because `kind_` = `blk[BK_DONE]` = 0 always). Expect after the fix, in this order: L56 `addr_` = `@cap`; cap bytes differing about 128 (a few fewer: a captured byte can equal `$3C`); hub dump unchanged; arm lines. Anything else wrong in the engine (the `Z`, `U`, `V` word engines, the P5 receiver set-up) is untested and would show only then.

## 4. Proposed fix (a proposal; the program is not edited)

**Minimal, one change:** replace L2093-2094 by BV-08's form:

```
engine          mov     p_, ptra
                add     p_, #BK_KIND * 4
                setq    #PAR_N - 1
                rdlong  kind_, p_               ' BK_KIND .. BK_ADDR into kind_ .. addr_
```

`p_` (L2252) is already reloaded at L2105-2106 before the results are written, so no other line changes. The timed section is anchored on `getct t0_` after WRFAST, so the two extra instructions move nothing that is measured.

Ship in the same pass (stale text the change makes false): header item 7 (L356-362: "this round's ONE engine change ... a pointer of 0 here is a block-read effect only if ..." and the earlier line about `ptra[idx]` in the engine comment L2080-2091), `stage_name` text if a stage write is restored, and the round notes in `rig-review/BV-11.md`.

**Optional, not needed for the cure:** restore the stage-2 write after the block read (`wrlong #2, ptra`, as BV-08 keeps stage 1 and 2 before WRFAST and ran clean), with `stage_name` stage 2 re-worded; it returns the hang line's ability to say "block read done". The run does not depend on it.

**Optional guard (one `if` in cog 0, after the first engine):** if `clkfreq <> _clkfreq` print a RIG FAIL line and go to `finish()`, so a recurrence cannot run 655 rows on a destroyed time base.

### DIAG prints: keep and drop

Keep: `diag_cap` (cap address, address sent, pointer as the engine saw it, bytes differing, first eight longs; L56-L57); `diag("before the first engine")` and `diag("after the first engine")` (clkfreq, clkmode, hub `$00..$7C`: the line that would have shown this defect in the first run); `diag("end of run")` (hub intact at the end, as BV-08 L214-L219). These cost milliseconds and are the in-run guard. Safe to drop once a full clean run exists: the "first engine started" line (racy by its own text), the 100 ms fixed-wait line and the `waitms/waitus` CT line (time-base sanity only; harmless).

## 5. Every defective site (3 programs)

Search: every `setq` in the three programs and in the whole `tests/` tree, and the next instruction (`grep -n -A1 setq`), plus every `ptra[`.

| Program | Site (HEAD) | Form | Defective |
|---|---|---|---|
| BV-08 | L3425-3426 `setq #IN_N-1 / rdlong b_mode, p_` | register pointer | **no** (fixed in re-run 3) |
| BV-08 | L3427, 3446, 3530, 3572, 3573 `wrlong ..., ptra[BK_STG]/[BK_PTR]` | single long, no SETQ | no (index honoured; L3572's write is what BV-08 L47 prints) |
| BV-08 | L3577-3578 `setq #RN-1 / wrlong flt_, p_` | register pointer | no |
| BV-11 | **L2093-2094 `setq #PAR_N-1 / rdlong kind_, ptra[BK_KIND]`** | **PTRA index under SETQ** | **YES (the only site)** |
| BV-11 | L2200 `wrlong addr_, ptra[BK_PTR]` | single long, index 28 | no (honoured: L56 shows the value, not `$DEAD_BEEF`) |
| BV-11 | L2201, 2208, 2212 `wrlong #n, ptra` | plain PTRA | no |
| BV-11 | L2210-2211 `setq #RES_N-1 / wrlong c_, p_` | register pointer | no |
| BV-12 | L2624-2625, 2808-2809, 2957-2958, 3020-3021, 3175-3176 | PTRA index under SETQ | **YES, five engines** (`BV-12-rerun3.md`) |
| other `tests/` programs | all other `setq`/`rdlong`/`wrlong` pairs use a register pointer | | no |

## 6. Remains unexplained

- **Cog 0's silence after L63.** The log ends at the `waitms(1)` line (host 21:38:56.424) and runs silent to the timeout (21:40:55). No `ENGINE HANG` (a CT-bounded wait would print one). The overwritten hub `$00..$7F` is the only known fault, but the same overwrite did NOT silence BV-12's cog 0 in re-run 2 (arms D, S, and part of SP printed after it), so "the overwrite alone stops cog 0" is not shown. The fix removes the overwrite; if silence recurs with a clean hub, it is a separate defect.
- **The second "first engine" block of re-run 2 (`engCount` read 1 again)** did not recur in re-run 3 (one block, one DIAG). Not explained; not chased.
- Whether any BV-11 arm (B, Z, U, V) gives valid readings: not seen; 0 of 655 rows have a reading in re-runs 2 and 3.

## NOT CHECKED

- That the fixed engine runs (it compiles: `pnut-ts -d`, 30,811 bytes; fix applied the same day, rig-review round 8, pending independent review). BV-11 drives only P4 and P5 (constants) in every version.
- The value of `blk[BK_L]` in BV-08's re-run 2 first row.
- That the K0/K1/K2 controls of BV-11 pass with correct parameters.
- Whether PNut's assembler rejects or warns on `ptra[idx]` after a SETQ (pnut-ts accepted it silently; no warning was seen).
