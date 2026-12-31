# P2KB Correction Findings — Consolidated Register

**Purpose:** the register of everything we find that is **wrong or needs correction** — primarily in the P2 Knowledge Base YAML (`deliverables/ai/P2/`), but also any other source/content correctness issue worth tracking. This is the hand-off document for the agent that corrects the P2KB (via `yaml-knowledge-base-maintenance`).

**This file carries OPEN work only.** Closed findings are archived, not kept here. Ask "what is
outstanding?" of this file alone — never re-derive completion state from an archive.

**How to use it:**
- When any work (manual production, audits, example compilation, ingestion, bench) surfaces something incorrect, **add it here** — do not leave it only in a per-manual note.
- **Every entry takes the short form (Stephen, 2026-12-22, «#555»), about 600 characters in all:**
  1. the heading: ID, the wrong claim, status;
  2. the `> **KB decision:**` line, where the KB is concerned;
  3. **Where:** `file:line`, with the YAML file named in the entry (`audit-kb-pending.py` skips an entry that names none);
  4. **Evidence:** record IDs and source `file:line` only;
  5. **Fix:** what the line will say.

  Longer reasoning, line lists and class searches go in `correction-details/F-NNN.md` (or one dated file for a group), tracked, and named in the entry.
- **Annotate as you fix, in the same pass** — flip the status, add an applied-note and source trace, and log newly-surfaced defects as new findings. A register whose statuses lag the YAML lies and invites re-chasing.
- **One finding lives in exactly one place.** When a finding is revised, **rewrite its entry in place**; never append a correction below the entry it corrects. The prior text is in git and in the archives.
- Consultation protocol (status-before-content, duplicate IDs are a STOP): the project's
  `REGISTER-CONSULTATION` protocol (agent-side; not shipped with this repo).

**Status legend:** `CONFIRMED` (verified against an authority; ready to fix) · `NEEDS-VERIFICATION` (suspected; must be checked before acting) · `PARTIAL` (some of it applied; the rest still owed) · `PENDING-VALIDATION` (the fix is fully applied; only its validation — a render, a release, a re-test — is owed) · `DONE` (corrected + verified) · `WONTFIX` (investigated, not a defect) · `RESOLVED-INVALID` (the reported defect does not exist) · `TRACKED → ingestion` (real, but the resolution lives in the ingestion head) · `RESOLVED` (the defect is gone AND its validation has landed: the render, release or re-test was run and the artifact read).

**A closed entry is swept to an archive in the same pass that closes it.** The hygiene gate treats a live `DONE` or `RESOLVED` as a violation, so this file reads CLEAN only while it carries open work alone.

**A fix applied but not yet validated is NOT done** — it stays here until its validation lands (the `[~]` rule from `punch-list-maintenance`). That covers a YAML edit awaiting its EF entry, and a manual fix awaiting its re-test.

**Authority order for P2 facts:** empirical / hardware-verified results in `engineering/ingestion/external-sources/hardware-verification/` (strongest — they have overturned every other tier) → the `pnut-ts` compiler, for legality only → Parallax documentary sources under `engineering/ingestion/sources/` → the published P2KB YAML. Community/forum material is an upstream lead, never a citable authority.

**No inference or derivation.** Every correction must trace to an authoritative source. Aligning a file to an authority it contradicts is fine; **inventing a value or claim that no source states — by computation, reasoning, or "it must logically be" — is not.** If a change can only be justified by inference, log it as a finding that needs a source. Match the source's wording, not an interpretive paraphrase.

**Served text carries no citation.** The fact goes in the served field, the citation in the file's `source:` field, which the delivery filter strips (`engineering/ingestion/AUTHORITATIVE-SOURCES.md` §1.7.1; `.claude/doctrine-overlay.md`, *Provenance is for us*). Where a scope limit matters to code, the served line gives the form that is right beyond it, never the limit as prose. A missing figure, rating, count or rule is not served at all (Stephen, 2026-12-23).

**Next finding ID: `F-855`** · gap IDs are **not allocated here** — `engineering/ingestion/KNOWLEDGE-GAPS.md` owns the `G-` allocator and declares its own counter.

**Archives** (local and git-ignored; this file's git history holds the same text) — search them before re-filing; a finding that reappears is usually a regression:
- F-001…F-124 → `correction-sweeps/2026-06-13-P2KB-CORRECTION-FINDINGS-archive.md`
- F-125…F-266 (closed) → `correction-sweeps/2026-08-15-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-08-19 (18 findings: F-227, F-228, F-254, F-255, F-257, F-258, F-259, F-260, F-261, F-262, F-263, F-264, F-265, F-266, F-267, F-269, F-270, F-273) → `correction-sweeps/2026-08-19-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-09-10 (1 finding: F-415, `RESOLVED-INVALID`) → `correction-sweeps/2026-09-10-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-01 (24 findings: F-449, F-450, F-451, F-452, F-462, F-463, F-464, F-465, F-466, F-467, F-468, F-469, F-470, F-471, F-472, F-473, F-474, F-475, F-476, F-477, F-478, F-480, F-481, F-482) → `correction-sweeps/2026-10-01-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-03 (45 findings: F-440, F-445, F-446, F-447, F-448, F-483…F-505, F-506…F-520, F-522) → `correction-sweeps/2026-10-03-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-04 (4 findings: F-400, F-523, F-526, F-540) → `correction-sweeps/2026-10-04-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-04 after the manual releases (2 findings: F-521, F-524) → `correction-sweeps/2026-10-04-manual-releases-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-04 after the Debug Window v1.1.4 release (1 finding: F-531) → `correction-sweeps/2026-10-04-debug-window-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-04 after the Streamer Guide v1.1.3 release (2 findings: F-539, F-479) → `correction-sweeps/2026-10-04-streamer-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-05 after the XBYTE Guide v1.1.1 release (2 findings: F-537, F-538) → `correction-sweeps/2026-10-05-xbyte-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-05 after the I/O & Smart Pins v1.0.11 release (4 findings: F-533, F-534, F-535, F-536) → `correction-sweeps/2026-10-05-iosp-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-05 after the Assembly Reference v3.1.11 release (4 findings: F-527 `RESOLVED-INVALID`, F-528, F-530, F-541) → `correction-sweeps/2026-10-05-assembly-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-05 after the deSilva v3.0.9 release (3 findings: F-529, F-532, F-276) → `correction-sweeps/2026-10-05-desilva-release-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-05 by the register reconciliation «#386» (130 findings) → `correction-sweeps/2026-10-05-register-reconciliation-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-10 by the close-out sprint «#423» (5 findings: F-218, F-336, F-364, F-405, F-441) → `correction-sweeps/2026-10-10-close-out-sprint-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-11 by the close-out release MCP validation «#398» (34 findings: F-381, F-383, F-386, F-387, F-389, F-392, F-393, F-398, F-421, F-436, F-439, F-454, F-525, F-542, F-543, F-544, F-546, F-547, F-548, F-549, F-550, F-551, F-552, F-553, F-554, F-555, F-556, F-557, F-558, F-559, F-560, F-563, F-568, F-570) → `correction-sweeps/2026-10-11-mcp-validation-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-11 at the v1.24.1 release «#398» (1 finding: F-572) → `correction-sweeps/2026-10-11-v1.24.1-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-12 at the v1.24.3 release «#425» (1 finding: F-573) → `correction-sweeps/2026-10-12-v1.24.3-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-12 at the v1.24.5 release (1 finding: F-574) → `correction-sweeps/2026-10-12-v1.24.5-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-12 at the P2AN006 v1.0.2 / v1.24.6 release (1 finding: F-575) → `correction-sweeps/2026-10-12-p2an006-v1.0.2-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-10-15 by «#434» (1 ID never used: F-616, `RESOLVED-INVALID`) → `correction-sweeps/2026-10-15-unused-id-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-05 at the v1.25.0 release (49 findings: F-576 … F-615, F-617 … F-624, F-629; F-588 and F-589 withdrawn) → `correction-sweeps/2026-11-05-v1.25.0-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the XBYTE Guide v1.1.2 release (F-627, F-628) → `correction-sweeps/2026-11-06-xbyte-v1.1.2-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the P2AN003 v1.0.3 release (F-561) → `correction-sweeps/2026-11-06-p2an003-v1.0.3-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the P2AN007 v1.0.4 release (F-565) → `correction-sweeps/2026-11-06-p2an007-v1.0.4-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the P2AN004 v1.0.4 release (F-638) → `correction-sweeps/2026-11-06-p2an004-v1.0.4-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the P2AN007 v1.0.3 release (F-630) → `correction-sweeps/2026-11-06-p2an007-v1.0.3-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-06 at the v1.25.1 release (F-632, F-633) → `correction-sweeps/2026-11-06-v1.25.1-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-07 at the Assembly Reference v3.1.12 release (F-625, F-626, F-631, F-634, F-635, F-639, F-268) → `correction-sweeps/2026-11-07-assembly-v3.1.12-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-07, KB findings served (F-637, F-636, F-569, F-567, F-564, F-545, F-377, F-375, F-372, F-361, F-359, F-352, F-347, F-337, F-320) → `correction-sweeps/2026-11-07-kb-closure-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-07 at the I/O & Smart Pins v1.0.12 release (F-356, F-202) → `correction-sweeps/2026-11-07-iosp-v1.0.12-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-10 by the #64006A Control add-on re-extraction (F-344) → `correction-sweeps/2026-11-10-control-addon-reextraction-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-10 after the v1.26.0 live read (F-643, F-640) → `correction-sweeps/2026-11-10-v1.26.0-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-11-27 by the Hardware Manual and PASM2 Manual superscript re-extraction (F-332, F-341, F-719) → `correction-sweeps/2026-11-27-superscript-reextraction-P2KB-CORRECTION-FINDINGS-archive.md`
- the whole register as it stood at the v1.27.0 release, 2026-12-25: every batch v1.27.0 finding closed by the release and its live read, and the full text of every entry below → `correction-sweeps/2026-12-25-v1.27.0-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-12-25, the live OBEX listing confirmed by Stephen (F-562) → `correction-sweeps/2026-12-25-F-562-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-12-26 at the v1.27.1 release and its live read (F-566, F-819 `WONTFIX`, F-820 … F-832) → `correction-sweeps/2026-12-26-v1.27.1-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-12-26 at the v1.27.2 release and its live read (F-834) → `correction-sweeps/2026-12-26-v1.27.2-P2KB-CORRECTION-FINDINGS-archive.md`
- closed 2026-12-30 at the Assembly Reference v3.1.13 release (F-642) → `correction-sweeps/2026-12-30-p2-assembly-language-manual-v3.1.13-P2KB-CORRECTION-FINDINGS-archive.md`

---

## Knowledge base — held

### F-354 — whether the #64013 RTC board carries its own SDA/SCL pull-ups is in no document we hold — `PARTIAL` (found 2026-08-25, «#307»)
> **KB decision:** held (document): the #64013 RTC schematic
**Where:** `hardware/addon-rtc.yaml`.
**Evidence:** `sources/P2-RTC-Add-on/` holds the guide, the PCF8523 datasheet and the example archive, no schematic. The other seven holes of this finding are closed.
**Fix:** obtain and ingest the #64013 schematic (Stephen / ingestion), then state what it shows.

---

## MCP server

### F-571 — `p2kb_obex_get` shows a zero quality score for every OBEX object, and a download link for five that have none — `PARTIAL` (found 2026-10-11, «#398»)
> **KB decision:** not KB: the p2kb-mcp server half
**Where:** the p2kb-mcp server's OBEX summary; the KB files are right (`community/obex/objects/2842.yaml`).
**Evidence:** probed on p2kb-mcp 1.5.0. Objects 4442, 4571, 4581, 4616 and 4617 have no download on OBEX, and a link built from the id answers `invalid!`.
**Fix:** `engineering/tools/p2kb-mcp/MCP-OBEX-SUMMARY-CHANGE-REQUEST.md` (for 1.5.1), acceptance probes O1-O7 there.

---

## Knowledge base — goes with an app note's release

### F-835 — the P2AN001 companion describes the programs of v1.0.6; three of its lines are wrong once v1.0.7 is released — `CONFIRMED` (found 2026-12-27, «#596»)
> **KB decision:** pending: ship with the P2AN001 v1.0.7 release, not before
**Where:** `application-notes/p2an001-single-pin-instrumentation-adc.yaml:64` ("the program does not clamp a reading below GIO"), `:67` (the same advice for the three-pin program), `:70` (edit the literal `3_300_000` in the `QMUL` line; "FULLSCALE_UV only sets the test DAC").
**Evidence:** `adc-single-pin-base.spin2`, `adc-three-pin.spin2` and `adc-filter-cascade.spin2` as updated 2026-12-27: all three scale by `FULLSCALE_UV`, and the first two hold a reading below GIO at 0.
**Fix:** each recipe says "set FULLSCALE_UV to the pin group's actual VIO" and nothing more about clamping or the literal. `:70` adds that each stage keeps an average, so no stage overflows.

### F-836 — the P2AN002 companion describes the programs of v1.0.5; two of its lines are wrong once v1.0.6 is released — `CONFIRMED` (found 2026-12-27, «#597»)
> **KB decision:** pending: ship with the P2AN002 v1.0.6 release, not before
**Where:** `application-notes/p2an002-cordic-for-real-work.yaml`, the `pipeline-throughput` recipe ("Do not copy the program's middle loop …") and `prerequisites` ("the throughput and log/exp recipes use assembly").
**Evidence:** `cordic-pipeline-throughput.spin2` as updated 2026-12-27 has no middle loop: it issues seven commands and reads seven results in each batch. `cordic-fixed-point.spin2` calls `QLOG()` and `QEXP()`.
**Fix:** the recipe note ends at "one result every 8 clocks"; the prerequisite names the throughput recipe alone.

### F-837 — the P2AN003 companion describes the programs of v1.0.3; two of its lines are wrong once v1.0.4 is released — `CONFIRMED` (found 2026-12-27, «#598»)
> **KB decision:** pending: ship with the P2AN003 v1.0.4 release, not before
**Where:** `application-notes/p2an003-dac-analog-signal-generation.yaml:85` ("swept over codes 0 to $FC00"), `:105` ("the R5 mix clamp to +/-$7FFF").
**Evidence:** `dac-dithering.spin2` and `dac-mixing-panning.spin2` as updated 2026-12-27.
**Fix:** `:85` "swept over 0 to $FF00 in steps of $40, a quarter of an 8-bit level"; `:105` "+/-$7F00". Add to Recipe 5: its three QROTATEs are overlapped, because three taken one at a time do not fit in 256 clocks.

---

### F-839 — the P2AN004 companion warns about the programs of v1.0.4, and its R1 timing sequence floats the pin one step late — `CONFIRMED` (found 2026-12-27, «#599»)
> **KB decision:** pending: ship with the P2AN004 v1.0.5 release, not before
**Where:** `application-notes/p2an004-frequency-rotation-rc-timing-measurement.yaml`: the `light-to-freq-reader` note under `runnable_code` ("Do not copy its counter start … its fraction print … Its wait on IN has no timeout"); `r1_mechanism` and the `pinlow.yaml`/`pinfloat.yaml` comments ("pinl … floats the pin").
**Evidence:** the three programs as updated 2026-12-27; `language/spin2/methods/pinfloat.yaml` (PINFLOAT clears OUT as well as DIR, so with `P_OE | P_LOW_FLOAT` the pin floats at PINF; PINL starts the timing).
**Fix:** drop the three warnings and say what the program now does (both DIR bits raised by one PINLOW, every wait on IN time-limited, two-digit fraction); in `r1_mechanism` give the float to `pinf` and the start of timing to `pinl`.

### F-840 — the P2AN005 companion describes the programs of v1.0.2; four of its lines are wrong once v1.0.3 is released — `CONFIRMED` (found 2026-12-27, «#600»)
> **KB decision:** pending: ship with the P2AN005 v1.0.3 release, not before
**Where:** `application-notes/p2an005-cooperative-multitasking-tasks.yaml`: the `halt-resume-flow` note ("Do not copy the program's start"); `toolchain` ("all four recipes use debug()"); the `verify` entry under `gotchas` ("one heartbeat line per 13 crunch-pass lines", "worker-census=0").
**Evidence:** the four programs as updated 2026-12-27; R1 has no `debug()` in the released version either.
**Fix:** the producer's first line is `TASKHALT(THISTASK)`, so the warning goes; R2 to R4 use `debug()`; R2 prints about four heartbeat lines per pass (391 turns, one line per 100), checksum `$2A06_B550`; R3's `EXTRA_YIELDS = 3` shows state 2; R4 ends with "workers after shutdown = 0".

### F-841 — the P2AN006 companion explains a gap before the sentinel wrongly, and its verify line does not fit the v1.0.3 programs — `CONFIRMED` (found 2026-12-27, «#601»)
> **KB decision:** pending: ship with the P2AN006 v1.0.3 release, not before
**Where:** `application-notes/p2an006-sizing-cog-task-stacks.yaml`, under `gotchas`: the sentinel pitfall ("or the check reads the wrong long") and the `verify` entry ("R1/R3/R4: silent guard = pass").
**Evidence:** `isp_stack_check.spin2`: `prepStackForCheck`, `isStackGuardIntact` and `checkStack` all compute the same address, the long just past the buffer. The programs as updated 2026-12-27.
**Fix:** if that long belongs to another variable, `prepStackForCheck` overwrites it and its next write reads as an overflow. R3 prints three step names, then "all steps done"; R4 prints a depth line once a second; only R1 is silent.

### F-842 — the P2AN007 companion describes the mailbox recipe of v1.0.4, whose writer waits — `CONFIRMED` (found 2026-12-27, «#602»)
> **KB decision:** pending: ship with the P2AN007 v1.0.5 release, not before
**Where:** `application-notes/p2an007-data-structures-new-facilities.yaml`: the `latest-wins-mailbox` note ("The writer waits for the worker's ack"); the R3 pitfall under `gotchas` ("THREE separate reads", "For a writer that must never wait: pack the payload"); the `verify` entry ("R3: 5 exec lines op 1..5").
**Evidence:** the programs as updated 2026-12-27.
**Fix:** R3's writer keeps the newest command and offers it again on its next pass, as in `spin2_latest_wins_mailbox.yaml`. Verify: ops 1, 2, 6, 10, 15, 19, 20, then "issued 20, posted 7". R4's writers offer a job again when the queue is full.

---

## Knowledge base — next release

### F-838 — no `.yaml` file says that a raw 1x ADC reading is not 0 at GIO or full scale at VIO — `CONFIRMED` (found 2026-12-27, «#598»)
> **KB decision:** pending: a gap, not an error; for the next KB release
**Where:** `architecture/smart-pins/smart-pin-11000-adc-internal-clock.yaml` (`gain_mode_window` covers 3x to 100x only). It affects code that sends raw readings straight to a DAC, as in `application-notes/p2an003-dac-analog-signal-generation.yaml`, Recipe 4.
**Evidence:** EF-359 (12 pins: GIO at 0.153 to 0.193 of the range, VIO at 0.821 to 0.852), EF-024, EF-231.
**Fix:** say that at 1x the GIO and VIO readings lie well inside the raw range, so a raw reading must be scaled between them; give the form `(pin - gio) / (vio - gio)`.

### F-843 — no `.yaml` file says which break condition is armed when the single-step debugger opens — `CONFIRMED` (found 2026-12-27, «#604»)
> **KB decision:** pending: a gap, not an error; for the next KB release
**Where:** `language/spin2/debug-commands/debug.yaml` and `language/spin2/constants/special-configuration-symbols.yaml` (`DEBUG_MAIN` says only that `DEBUG()` statements are ignored until "DEBUG" is selected).
**Evidence:** `ingestion/sources/spin2-v55/spin2-v55-text-2026-11-27.txt:3486, 3493`.
**Fix:** a plain `DEBUG` opens the window with DEBUG armed; `DEBUG_COGINIT` arms INIT and `DEBUG_MAIN` arms MAIN. DEBUG excludes every other condition but INIT, so to single-step from a plain `DEBUG` the user arms MAIN first.

### F-844 — two decomposition `.yaml` files disagree on whether copying frames costs hub bandwidth — `NEEDS-VERIFICATION` (found 2026-12-27, «#606»)
> **KB decision:** pending: for the next KB release
**Where:** `architecture/decomposition/data-flow-contracts.yaml:111` ("The cost is POOL SLOTS, not bandwidth") against `worked-derivation-streaming-pipeline.yaml:13, 92, 104, 119-121` (hub bandwidth is "THE BINDING CONSTRAINT"; copy or refcount is a "bandwidth/pool-pressure trade").
**Evidence:** `architecture/hub.yaml:76, 201`: every cog reaches a hub slice on every clock, up to 32 bits per clock each, so cogs do not share one hub bandwidth. The frames are 128 bytes at under 400 a second.
**Fix:** probably the streaming file: name what binds that design (pool slots, PSRAM traffic or something else) from the project's own record. The Architect's Guide v1.1.2 speaks of pool slots only.

### F-845 — no `.yaml` file gives the signal level of a VGA color line, or which DAC mode drives it — `NEEDS-VERIFICATION` (found 2026-12-27, «#608»)
> **KB decision:** pending: a gap, not an error; for the next KB release
**Where:** `architecture/streamer/dac-routing.yaml` (names `P_DAC_124R_3V` with no VGA level).
**Evidence:** `ingestion/external-inputs/source-code/obex-projects/2847-VGA_Text_routines/vga_tile_driver.spin2:207-208` uses `P_DAC_124R_3V` for sync and `P_DAC_75R_2V` for the colors. Into 75 ohms those give about 1.25 V and 1.0 V at full scale (derived, not measured).
**The level (found 2026-12-28):** VESA Video Signal Standard (VSIS) Version 1, Rev. 1, March 2000: maximum luminance voltage 0.700 V, +0.07/−0.035 V, into 75 Ω. So neither mode may be driven at full scale. Working drivers scale it down: #2847 uses `P_DAC_75R_2V` with intensity 80 of 128 (about 0.63 V); `p2videodrv` uses the 75 Ω mode with 90 of 128 (about 0.70 V).
**Fix:** state the 0.700 V level citing VSIS, and that the colors use `P_DAC_75R_2V` scaled to about 90/128 of full scale. The Streamer Guide's §15.1 does this from v1.1.5, on Stephen's word (2026-12-28), and gives the level as calculated.

### F-846 — `xbyte_engine.yaml` forbids a bytecode routine to call hub code, then gives the restart that makes it work — `CONFIRMED` (found 2026-12-27, «#609»)
> **KB decision:** pending: a wording fix; for the next KB release
**Where:** `architecture/xbyte_engine.yaml:247` ("nor call or jump to hub code. To change the stream it restarts RDFAST #0 …").
**Evidence:** the v55 Spin2 interpreter does it as a matter of course: `Spin2_interpreter.spin2:705-713` (`getptr pb`, the hub call, then `callgo rdfast #0,x`, "return from hub, start new bytecode read") and the hub-bytecode routines from `:902`. Silicon Doc: hub execution takes over the FIFO, so the stream has to be started again.
**Fix:** "Hub code takes over the FIFO: a routine that calls it restarts the stream with `RDFAST #0` at the next bytecode address before the next dispatch." The XBYTE Guide §12.3 already teaches this and is unchanged.

### F-847 — `logic.yaml` gives LINESIZE without its unit — `CONFIRMED` (found 2026-12-27, «#611»)
> **KB decision:** pending: a wording fix; for the next KB release
**Where:** `language/spin2/debug-displays/logic.yaml:43` ("waveform line thickness, 1..32 (default 3)"). `scope.yaml:36` and `fft.yaml:35` say half-pixels.
**Evidence:** EF-027 with its 2026-07-14 correction: LOGIC widths of 1, 3, 5, 11 and 17 pixels at 1, 3, 7, 20 and 32 follow half a pixel per step; EF-041 measured the same law on SCOPE.
**Fix:** "in half-pixels, 1..32 (default 3)". The Debug Window Manual already says so.

### F-848 — `precedence.yaml` leaves unary `+` out of level 2 — `NEEDS-VERIFICATION` (found 2026-12-27, «#613»)
> **KB decision:** pending: a small addition; for the next KB release
**Where:** `language/spin2/operators/precedence.yaml:14` (the level 2 operator list).
**Evidence:** pnut-ts 1.55.13 compiles unary `+` in CON and DAT expressions. The Assembly manual's §2.9.2 lists it at level 2, as it did before.
**Fix:** add unary `+` with its level from the language document or the compiler source, or say why it is absent.

### F-849 — `augd.yaml` does not say whether the AUGD that `##` adds takes its own skip-pattern bit — `NEEDS-VERIFICATION` (found 2026-12-27, «#613»)
> **KB decision:** pending: a gap, not an error; for the next KB release
**Where:** `language/pasm2/augd.yaml`; `augs.yaml:44` states it for AUGS (EF-091).
**Evidence:** none for AUGD. The Assembly manual states it for AUGS only.
**Fix:** check whether EF-091's run covered AUGD; if so state it, otherwise note it for a bench run.

### F-850 — `special-configuration-symbols.yaml` describes `DEBUG_MAIN` two ways — `CONFIRMED` (found 2026-12-27, «#613»)
> **KB decision:** pending: for the next KB release
**Where:** `special-configuration-symbols.yaml:291` (each cog's debugger starts at its COGINIT) against `:382` (enter the PASM debugger at main).
**Evidence:** the two lines of the same file. The Assembly manual's Appendix E says only that the debugger is entered at program start.
**Fix:** settle from the language document which cogs break, and say it once.

### F-851 — `smart_pins.yaml` warns against every `WRPIN` with DIR high, but the reason applies only to a change of smart-pin mode — `CONFIRMED` (found 2026-12-28, «#596»)
> **KB decision:** pending: one sentence, for the next KB release
**Where:** `architecture/smart_pins.yaml:36`. `language/pasm2/wrpin.yaml` already limits it to selecting a new mode; `application-notes/p2an001-single-pin-instrumentation-adc.yaml:48` teaches live source switching.
**Evidence:** Silicon Doc v35 gives the reason: the pin's state bits are re-multiplexed in the newly selected mode, which does not happen when `%SSSSS` stays the same. Chip Gracey's own programs switch the ADC source with the pin running (`OnePinADC.spin2`, `ThreePinADC.spin2`, OBEX #4858). On our bench EF-449 changed only the M bits with the pin running, 10 starts a cell at four periods, and settled as the flush rule predicts.
**Fix:** limit the warning to a change of smart-pin mode, and say that an ADC source change in the same mode is allowed with the pin running, after which the first reports are discarded.

### F-852 — Two files read as if a P2 Edge must declare `_xinfreq`; `_clkfreq` alone runs it — `CONFIRMED` (found 2026-12-29, Stephen's review of the Debug Window Manual)
> **KB decision:** pending: two lines, for the next KB release (Stephen, 2026-12-29)
**Where:** `language/spin2/patterns/applications/hardware_specific_app.yaml:97` lists `_clkfreq` alone on an oscillator board as an anti-pattern; `language/spin2/methods/clkset.yaml:42` says to declare `_xinfreq` on the Edge modules. The rules themselves (`architecture/clock_system.yaml`, `special-configuration-symbols.yaml`) are right, and right for a custom board: `_xinfreq` for an external clock signal, `_xtlfreq` for a crystal, either one needed when the source is not 20 MHz.
**Evidence:** pnut-ts gives `$010009FB` for `_clkfreq = 200_000_000` alone and `$010009F7` with `_xinfreq = 20_000_000`: same source frequency and PLL fields, different `%CC`. The bench ledger records runs on a bare P2 Edge with the first (its CLKMODE `$010009FB` entries). Parallax's own `64013_RTC_Example.spin2` calls the line optional, with a 20 MHz default.
**Fix:** change these two lines only; the general clock rules stay as they are.
- `hardware_specific_app.yaml:97`: drop `_clkfreq` alone from the anti-pattern where the source is 20 MHz. A source of another frequency still needs its own symbol.
- `clkset.yaml:42`: on the Edge modules `_clkfreq` alone is enough; `_xinfreq = 20_000_000` is optional there.

### F-853 — Four files say values shared between cogs must be long-aligned; a byte needs nothing and a word needs word alignment — `CONFIRMED` (found 2026-12-29, Stephen's review of the Assembly manual)
> **KB decision:** pending: a wording fix; for the next KB release
**Where:** `architecture/hub.yaml:100`, `language/pasm2/alignl.yaml:28`, `language/pasm2/alignw.yaml:26` and `language/spin2/assembly-directives/alignl.yaml:6` say to keep "values shared between cogs long-aligned". The advice is safe, but stricter than bytes and words need, and `alignw.yaml` gives it in the file for word alignment.
**Evidence:** `hub.yaml:100` itself says a hub access within one long is atomic. `language/pasm2/rdword.yaml:18` and `wrword.yaml:18` say a word crosses only when address bits 1..0 are %11, which a word-aligned address never has. EF-389 and EF-417 cover the crossing word and long.
**Fix:** give the rule by size: a byte is always whole; `ALIGNW` before words that cogs share; `ALIGNL` before longs; otherwise a lock.

---

## Application notes — for each note's next release

The application notes' `.yaml` companions were corrected in v1.27.0. These entries are the published documents and the example programs shipped with them. Paths are under `engineering/document-production/app-notes/<note>/`: `opus-master/` for the document, `examples-library/` for programs.

### F-812 — P2AN001 scales every ADC reading by 3.3 V instead of the pin group's actual VIO, and a reading below GIO can wrap to a huge value — `CONFIRMED` (found 2026-12-23)
> **KB decision:** not KB: the app note and its programs; the YAML half shipped in v1.27.0
**Where:** `P2AN001.md:7, 33, 37, 94, 117, 208, 237, 259, 277, 404, 486, 570, 635, 647`; `adc-single-pin-base.spin2:27, 50`; `adc-three-pin.spin2:29, 47`; `adc-filter-cascade.spin2:109` (literal in the `QMUL`; the constant at `:27` only sets the test DAC). Fixed in `application-notes/p2an001-single-pin-instrumentation-adc.yaml`.
**Evidence:** Datasheet pin-mode table; `p2-datasheet-text.txt:2161` (VIO 3.15 to 3.45 V).
**Fix:** VIO is a value the reader measures with a meter and enters; `MULDIV64((pin - gio) #> 0, vio_uv, vio - gio)`. The cascade already takes the absolute value.

### F-813 — P2AN002 Recipe 6 reads one CORDIC result and issues one command in a 16-clock loop while results arrive every 8 clocks, so results are lost — `CONFIRMED` (found 2026-12-23, EF-053, EF-182)
> **KB decision:** not KB: the app note and its program; the YAML half shipped in v1.27.0
**Where:** `P2AN002.md:70, 235, 284-292, 318, 322`; `cordic-pipeline-throughput.spin2:64-72`. Fixed in `application-notes/p2an002-cordic-for-real-work.yaml` and `architecture/cordic.yaml`.
**Evidence:** EF-053, EF-182; Silicon Doc OVERLAPPING CORDIC COMMANDS, `silicon-doc-text.txt:2272`. The shipped program has not been run for this fault.
**Fix:** the forms in `architecture/cordic.yaml:30-47`: at most 8 instruction clocks per pass, or batches of up to 7 with one `REP` loop to issue and one to read, `STALLI` and `ALLOWI` around both.

### F-833 — P2AN002 divides `$8000_0000` with the signed `/`, so the circle's step is negative and the dots are placed the other way round — `CONFIRMED` (found 2026-12-26, the v1.27.1 impact survey)
> **KB decision:** not KB: the app note and its program; no `.yaml` file carries the expression
**Where:** `P2AN002.md:145, 157`; `cordic-draw-circle.spin2:25`.
**Evidence:** CP-087: `2147483648 / 32` is `$FC00_0000`, `2147483648 +/ 32` is `$0400_0000`. The finished circle looks the same.
**Fix:** `ASTEP = $8000_0000 +/ (STEPS / 2)`, and the text says why the divide is unsigned.

### F-814 — P2AN003 Recipe 4 uses SINC2 samples before the third, and clamps the DAC value to $FFFF where $FF00 is the limit — `CONFIRMED` (found 2026-12-23)
> **KB decision:** not KB: the app note and its program; the YAML half shipped in v1.27.0
**Where:** `P2AN003.md:333-334, 344-345, 357`; `dac-adc-passthrough.spin2:49-50, 60-61`. Fixed in `application-notes/p2an003-dac-analog-signal-generation.yaml`.
**Evidence:** `silicon-doc-text.txt:4394` (accurate from the third sample; Hardware Manual p.52 says the second period, so the later is safe under both); Hardware Manual p.46 ($FF00).
**Fix:** discard two differences before using one; clamp to `$FF00`.

### F-815 — P2AN004: both reading programs hang with no signal, the frequency program starts its two counters at different times, and its fraction prints x.05 as x.5 — `CONFIRMED` (found 2026-12-23, EF-017)
> **KB decision:** not KB: the app note and its programs; the YAML half shipped in v1.27.0
**Where:** `P2AN004.md:111, 158-159, 167, 172, 175`; `light-to-freq-reader.spin2:45-46, 54, 59, 62`; `rc-decay-reader.spin2:50`. Fixed in `application-notes/p2an004-frequency-rotation-rc-timing-measurement.yaml`.
**Evidence:** EF-017 and `silicon-doc-text.txt:4244` (the window closes only when a period completes, so the `if ticks` test is never reached); `spin2-v55-text-2026-11-27.txt:2454` (`PINSTART` raises DIR itself).
**Fix:** a timeout on every wait for IN; configure both pins with DIR low, then one `PINLOW(SIG_PIN ADDPINS 1)`; print the fraction with two digits.

### F-816 — P2AN005 says its producer is held "before it runs a single step"; `TASKSPIN` runs the new task first, so it has already put an item in the ring — `CONFIRMED` (found 2026-12-23)
> **KB decision:** not KB: the app note and its program; the YAML half shipped in v1.27.0
**Where:** `P2AN005.md:192-195, 223`; `halt-resume-flow.spin2:22-27`. Same recipe, `:229`: a slower consumer does not fill the ring, because each task takes one turn per pass. Fixed in `application-notes/p2an005-cooperative-multitasking-tasks.yaml`, `language/spin2/methods/taskspin.yaml` and `taskcont.yaml`.
**Evidence:** `Spin2_interpreter.spin2` (v55) `:2939-2951`: saves the caller, makes the new task current, jumps to its method.
**Fix:** `TASKHALT(THISTASK)` is the new task's first line; the caller prepares the data, then `TASKCONT(id)`. To see state 2, the consumer calls `TASKNEXT` several times per item (not `waitms`).

### F-817 — P2AN006 and P2AN007 each state one rule too widely: "128 longs can't overflow", and swap "works at any size" — `CONFIRMED` (found 2026-12-23)
> **KB decision:** not KB: the two app notes; the YAML half shipped in v1.27.0
**Where:** `P2AN006.md:83, 192, 316`; `P2AN007.md:57`. Fixed in `application-notes/p2an006-sizing-cog-task-stacks.yaml` and `p2an007-data-structures-new-facilities.yaml`.
**Evidence:** `Spin2_interpreter.spin2` (v55) `:683-691, 713-717` (each call adds its frame, so depth has no fixed bound); pnut-ts 1.55.13 refuses `:=:` on a nameless structure ("Variable needs an operator").
**Fix:** "128 longs is a starting size; if the reading equals the buffer, enlarge it and measure again"; "swap works at any size, except on a nameless structure: write `a, b := b, a`".

---

## Manuals — for each manual's next release

### F-641 — a layout blemish seen reading released pages — `PARTIAL` (found 2026-11-06; the Debug Window half closed at v1.1.6, 2026-12-30)
> **KB decision:** not KB: the document master, fixed at the document's next release
**Where:** deSilva v3.0.10 p43: the code span `long @` splits across two lines.
**Fix:** reword so the span does not fall at a line end, or write `long @label`.

### F-854 — two public pages say the Debug Window Manual's pictures are the output of the exact programs on its pages — `CONFIRMED` (found 2026-12-30, the v1.1.6 release)
> **KB decision:** not KB: public pages beside the PDFs
**Where:** `deliverables/documents/HOW-THESE-MANUALS-ARE-MADE.md:59-64`, `WHY-YOU-CAN-TRUST-THESE-MANUALS.md:73-81` (which also says "PID strip-chart"; it is a PI loop).
**Evidence:** the figures of Chapters 5 (sprite), 6, 8, 9 and 10 were captured from other programs than the listings beside them (v1.1.6 packet, `CHANGES.md`, "Found and not changed"). No v1.1.6 program was run on hardware for that edition; 5 of the 34 compile to a different binary than in v1.1.5.
**Fix:** say that the pictures are real captures from programs running on a P2, and drop "the exact program printed on the page". Or recapture the figures from the printed programs.

### F-424 — I/O & Smart Pins §2.5 gives `~1.65V` as an ADC comparator threshold without the supply caveat the manual carries elsewhere — `CONFIRMED` (found 2026-09-11)
> **KB decision:** not KB: the I/O & Smart Pins master
**Where:** `P2-IO-and-Smart-Pins-User-Guide.pdf` p59, §2.5 ADC modes, the `WRPIN(adc_pin, P_ADC_1X)` example.
**Evidence:** the manual's own p184: thresholds are fractions of `Vxxyy`, which is specified 3.15 to 3.45 V.
**Fix:** state the trip point as mid-supply and 1.65 V as its value at a nominal 3.3 V. Re-read every site in the manual that gives an input threshold in volts.

---

## Platform and PDF properties — per document, at its next render

Per-document adoption state is `engineering/document-production/PLATFORM-FEATURE-ADOPTION.md`, which `prepare-manual` reads. The counts below are the last measurements, with their dates.

### F-280 — published documents name the compiler `pnut_ts`, a command that does not exist — `PARTIAL` (found 2026-08-17; every master corrected 2026-08-25, «#301»)
> **KB decision:** not KB: publication only
**Where:** the published PNut-Term-TS Guide and P2AN003 to P2AN007, until each is released again. Also three pages beside the PDFs, in `deliverables/documents/` (found 2026-12-30): `README.md:17`, `HOW-THESE-MANUALS-ARE-MADE.md:53`, `WHY-YOU-CAN-TRUST-THESE-MANUALS.md:59-68`, `:137`.
**Fix:** none in the masters. Close each when its released PDF reads `pnut-ts`. The three pages: write `pnut-ts`.

### F-316 — published PDFs carry no copyright or licence in their metadata — `PARTIAL` (found 2026-08-21; the mechanism proven 2026-08-22)
> **KB decision:** not KB: PDF metadata
**Where:** 13 of 15 published PDFs on 2026-08-25 («#302»).
**Fix:** each document's `request.json` gives `copyright` and `license`, per document: the PNut-Term-TS Guide is Iron Sheep Productions only, so this is never a platform constant. XMP `dc:rights` waits on whether the Forge has `hyperxmp`; do not load it speculatively in a production build.

### F-317 — seven app notes' `request.json` subtitles contradict their printed covers, and that string becomes the PDF Subject at adoption — `PARTIAL` (found 2026-08-22; 2 of 9 resolved, re-verified 2026-10-05, «#386»)
> **KB decision:** not KB: PDF metadata
**Where:** P2AN001 to P2AN007, `request.json` `metadata.subtitle`. P2AN001 and P2AN002 are corrected in the working tree (2026-12-27) and close at their releases, v1.0.7 and v1.0.6.
**Fix:** the cover wins («#283»). Correct it before staging the document. Decide per note whether the cover's descriptive line or the catalog tagline is the subtitle; do not sweep one reading across all seven.

### F-301 — the cross-reference filter's adopt-at-next-release rule was passed over about a dozen times — `PARTIAL` (found 2026-08-19; re-verified 2026-10-05, «#386»)
> **KB decision:** not KB: document production
**Where:** P2AN003, P2AN005 and P2AN006 lacked `p2kb-platform-crossref` in `request.json` on 2026-10-05.
**Fix:** add it between `figures` and `tables` (after `tables`, references inside tables stay dead), then read the returned PDF for wrong links.

### F-300 — published PDFs have empty Title and Author properties — `PARTIAL` (found 2026-08-19; 10 of 17 adopted, 2026-09-21, «#344»)
> **KB decision:** not KB: PDF metadata
**Where:** empty on 2026-09-21: P2AN003, P2AN005, P2AN006, P2AN007, XBYTE.
**Fix:** the identity strings live once, in `request.json`, through the `\Doc*` macros. Each document adopts at its next render; re-measure with `pdfinfo` on the released files. Reconcile F-317 first.

### F-299 — wide 6-column tables extend 5 to 6pt past the text edge — `CONFIRMED` (found 2026-08-19; polish, inside the 20pt margin tolerance)
> **KB decision:** not KB: `p2kb-platform-tables.lua`
**Where:** Streamer Guide §6.2 and §8 tables, 6.1pt and 5.3pt. `audit-pdf-margin-overflow.py` reads CLEAN.
**Fix:** in the platform filter, when no manual is mid-render, in one sweep with F-300. Blocks nothing, and no document re-renders for it.

### F-418 — the layout torture test uses 44 constant names that exist in no Parallax source — `CONFIRMED` (found 2026-09-10; a scope decision is owed)
> **KB decision:** not KB: an internal test instrument, never published
**Where:** `p2-layout-torture-test/opus-master/P2-Layout-Torture-Test.md`, the synthetic mode tables. The 6 sites that read as a symbol reference are fixed.
**Fix:** decide whether the no-fabricated-names rule reaches an instrument's fixtures. Changing the names shifts column widths and voids its `VerifiedBox` claims.

---

## Ingestion tree

### F-722 — the Datasheet's derived instruction tables carry three wrong clocks cells and drop the "+1 if crosses hub long" footnote — `CONFIRMED` (found 2026-11-27)
> **KB decision:** not KB: the derived table artifact in the ingestion tree; the served pages are right
**Where:** `sources/p2-datasheet/pasm2-complete-instruction-tables.md:237`, `:238` (CALLD, `4 / 4`), `:245` (EXECF, `4 / ILLEGAL`).
**Evidence:** Datasheet p.40 as rendered: `4 / 13...20` for CALLD, `4 / 4` for EXECF; the instruction CSV agrees. Datasheet audit of record §11.2.
**Fix:** re-derive the table beside the old file with a SUPERSEDED-BY note, or mark the rows "do not read" in the folder's audit. The old file is not edited. Its description column also drops trailing clauses (unexplained).

### F-720 — the Silicon Doc captures write *"automatic 2ⁿ SINC2"* as `2n SINC2` — `CONFIRMED` (found 2026-11-27)
> **KB decision:** not KB: the captures are in the ingestion tree; no served page carries `2n SINC2`
**Where:** `sources/silicon-doc/silicon-doc-text.txt:201`, `complete-silicon-doc-reference.md`, `p2-documentation.txt`.
**Evidence:** `audit-docx-superscript-fusion.py`: 1 superscript run, 0 marked.
**Fix:** a re-extraction with the superscript marked, or a reading note in the source's audit of record naming the line and the printed form. The same phrase in other documents' captures was not checked.

### F-367 — `external-inputs/p2/` holds a different Silicon Doc under the same filename as `sources/silicon-doc/` — `CONFIRMED` (found 2026-08-26, «#314»; Stephen's accept-or-fix)
> **KB decision:** not KB: a staging copy in the ingestion tree
**Where:** the two DOCX copies differ by 972 characters at 4 sites, among them GETBRK's Z flag and a smart-pin reset paragraph that only the `sources/` copy has.
**Evidence:** the staging copy gives Z = 1 in both GETBRK branches, so the `sources/` copy is the right one, and it is the one we used.
**Fix:** label `external-inputs/p2/` as staging only, with a pointer to `sources/`; or reconcile the copies.

- **F-123 — TAQOZ-Forth and ROM-Monitor capability detail rests partly on preliminary web research.** `TRACKED → ingestion` Plan: `engineering/ingestion/sources/taqoz/taqoz-content-gaps-and-grounding-plan.md`. Mine `rom_booter_v33_01j.lst`, the chip's ROM; `ROM_Booter.lst` is the FPGA build. The Forth-vocabulary half waits for Peter Jakacki's `TAQOZ.spin2`, which is not in the repo.

---

## Enhancement proposals (new content, not corrections)

- **ENH-02 — make the platform fail loudly on a code line that cannot fit.** *Filed 2026-08-21.* `p2kb-platform-code-coloring.lua` emits `Verbatim` with no break options, so an over-long line runs off the page and the compile log stays clean. `audit-code-line-length.py` and `audit-pdf-margin-overflow.py` catch it from outside; the missing guard is the platform refusing to typeset it.
- **ENH-01 — harvest the Architect's Guide project front-end into a new KB node set.** *Deferred 2026-07-08; Stephen go/no-go before authoring.* Part I of the guide covers what comes before decomposition: feasibility before design, narrow or broad communication, offload or port, pin budget to adapter board, characterization as the spec, firmware-loaded devices; also performance need → P2 resource. Do not harvest the Act III agent principles. Rationale table: the manual's `PLANNING.md`.

---

## Impact survey — v1.27.0 (`release-yamls` §8, run 2026-12-25)

v1.27.0 changed 832 YAML files, in every part of the KB, so it reaches the declared sources of every live document with KB sources. Each row is a **re-audit-against-HEAD** signal for that document's next pass; documentation work is suspended (2026-10-15). A re-audit against HEAD also covers the earlier surveys' flags. The last column carries what earlier surveys located and is not yet drained; "reach file" is `engineering/history/sprints/P2KB-CONTRACT-GAPS-MANUAL-REACH.md`, one row per site. No v1.27.0 site is located yet except the app-note entries above.

| Document | Flag held in | Already located |
|---|---|---|
| Assembly Reference | drained: released against KB v1.27.2 as v3.1.13, 2026-12-30 | — |
| Streamer Guide | its `workspace/<slug>/PUNCH-LIST.md` | reach file |
| Debug Window | drained: released against KB v1.27.2 as v1.1.6, 2026-12-30 | — |
| Getting Started | drained: released against KB v1.27.2 as v1.0.5, 2026-12-30 | — |
| I/O & Smart Pins | this row | reach file, ~32 sites; F-424 |
| deSilva Tutorial | this row | reach file, ~13 sites |
| Interpreters & Emulators (XBYTE) | this row | reach file, ~13 sites |
| Single-Step Debugger | this row | — |
| PNut-Term-TS User Guide | this row | — |
| P2AN001 · P2AN002 · P2AN003 · P2AN004 | this row | reach file; F-812 to F-815 |
| P2AN005 | this row | F-816 |
| P2AN006 | this row | `P2AN006.md:83`, `:333` cite the KB's `cogspin` guidance for stack sizes it does not state; `:333` "not detected in hardware" is stronger than the KB; F-817 |
| P2AN007 | this row | `P2AN007.md:281` points to lock-ordering advice the KB no longer gives; F-817 |
| AI Privacy Guide | no impact: no P2 technical content | — |

P2 Errata (in progress, not live) takes the reach file's one row with its own build.

**v1.27.1 (survey run 2026-12-26).** 118 files changed, in `architecture/`, `language/`, `hardware/`, four app-note companions and one guide. The flags above stand and now mean HEAD at v1.27.1. Sites below were found by search, not by a full read.

| Document | Located |
|---|---|
| Assembly Reference | drained at v3.1.13 |
| Streamer Guide | its `PUNCH-LIST.md` |
| I/O & Smart Pins | none new; `appendix-b-p-constants.md:239-240` and `chapter-02-enhanced-direct-io.md:378-379` give the TT values the DAC-mode ADC rule changed (EF-448) |
| P2AN002 | F-833 |
| P2 Errata (not live) | E6: TT = `%10` and `%11` are now run (EF-448); `e6-dac-mode-adc-enable.md:19`, `verification/e6-sources.md:109` |
| Debug Window · PNut-Term-TS · AI Privacy | no impact from this release |

**v1.27.2 (survey run 2026-12-26).** One file, `language/spin2/methods/waitms.yaml`. No published document repeats the old ceiling formula: no impact.

---

## Carry-forward guardrails — investigated and settled; do NOT re-file (full detail in the archive)

- **F-002 (`WONTFIX`):** `?` / `||` operator-form failures were an agent usage error — the KB is correct (`??var` = XORO32 random; `ABS()` not `||`; `?` is the ternary operator).
- **F-036 (`WONTFIX`):** `calld.yaml` — LOC loading a 20-bit address into PA/PB/PTRA/PTRB is not a defect.
- **F-093 (`WONTFIX`):** `lockrel.yaml` C-flag polarity — the appendix's "inverted" claim is the error; the YAML is correct (C = lock-was-held).
- **F-114b (`RESOLVED-INVALID`):** the MIDI display modes KEYBOARD / GRID / ROLL / MONITOR do **not** exist in PNut v55 — do **not** add them to `midi.yaml` (it carries an explicit `not_supported:` claim).
- **Verified-resolved (don't re-chase):** the Jan-2026 streamer KB audit's issues were all reconciled in the 2026-05/06 passes (DAC routing, 32-pin groups, mode encoding, xcont/xzero phase wording, setxfrq 2³¹ formula, streamer symbols). Only the XZERO concept text was open and is fixed (F-003).
