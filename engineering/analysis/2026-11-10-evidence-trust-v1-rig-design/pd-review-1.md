# P-D review 1 (fresh task-survey reader, 2026-11-11) — NOT READY

Programs: `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pd-goertzel-a.spin2` and `-b.spin2` (identical except line 177, `DEBUG_COGS`; 19,813 B each; DEBUG 175 B). Line numbers are into build a at review time.

**BLOCKING**
1. Run B polls XFI twice; the second poll fails in exactly the case the BRK control expects. `runb` (:1360) does `pollxfi wc` / `wrc xm_`, then calls `xfi_end` (:1370, body :1441-1443), which polls again and counts a miss on `if_nc`. POLLXFI clears the flag (CSV:306; SD:2183); SD:2182 sets it when the streamer runs out of commands, not again while idle. In the debug cog's BRK trials (ISR ≥ 988 clocks, read after the 256-clock burst) the first poll reads XM = 1 and clears the flag, so `xfi_end` reads C = 0 → `xfif_` non-zero → `controls()` (:445-453) sets `gCtl := FALSE` → `v_ef057`, `v_resid`, `v_class`, `v_sinc2` all print RIG FAIL. Two trials per build; the first hardware run fails. The header's "XM prints; 1 expected" for MOVED contradicts the "XFI ended after every wait" control. (The EF-069 rig's `xfi_end`, so80:662-667, only ever followed a mid-burst poll that read 0.) Fix: skip the `xfi_end` miss when `xm_` is already 1; keep it for XM = 0. Not confirmed on silicon that an idle streamer never re-sets the flag — treat as a defect.

**SHOULD-FIX**
2. A not-landed run turns the SINC2 read-inside verdict into MIXED (:1031-1034): `ap := mrg(ap, ptc(...))` merges `PT_NOLAND` with real readings, so one unlanded run of 12 gives MIXED. Fix: skip `PT_NOLAND` in the merge; report "n of 12 not landed" separately.

**MINOR**
3. The `$4000` control row (:882-890) prints its raw reading when it misses; the header says it must read UNCHANGED else RIG FAIL, and the six other class rows print RIG FAIL. Fix: the `gC2` RIG FAIL text on the c = 0 row.
4. A hung debug cog stopped inside its ISR leaves lock 15 held, so cog 0's next `debug()` blocks and `=== END ===` never appears (DBG:201, :235). Window tiny (50 ms step vs ~1 ms ISR). Note it in the run sheet.

**Verified:** BRK word (`FD640236` = BRK #1, CSV:355) in the loaded image, copied well before the site; the debugger leaves streamer and LUT untouched (DBG:204, :232, :400-410); non-debug BRK a no-op (SD:2491); cond $10/$110 path (DBG:368-376, :417, :240); a/b diff line 177 only; cD/cN; record layout (REC_N 220) and canaries; image under $148; mode-word fields vs SD:1316-1396, :1563; seven classes; P3 safety (one worker alive at a time, released on stop; no clock change; debugger on P62/P63); SINC2 arithmetic (−38,304 / −39,520 / −4,864 / N = 65 set / read-inside dd); control order; EF-057 crossover pairing, residue t vs t−2 in the same cog; Spin2 traps; comments clean; no hub-exec windows (mod-8 rule not applicable).

**Not read:** build b's `.bin`/listing; SD:3257, 2397, 2743-2761; DBG past :424; EF-056/057/069/070/072 bodies; plan :418/:893; VO-J-078/079 rows; `sqrt()` semantics.
