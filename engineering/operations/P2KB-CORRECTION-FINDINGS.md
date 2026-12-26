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

**Next finding ID: `F-833`** · gap IDs are **not allocated here** — `engineering/ingestion/KNOWLEDGE-GAPS.md` owns the `G-` allocator and declares its own counter.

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

---

## Knowledge base — held

### F-566 — our own `.yaml` files carry outside web links and OBEX / Quick Bytes pointer sections — `PENDING-VALIDATION` (found 2026-10-10, «#422»; widened 2026-12-25)
> **KB decision:** in batch v1.27.1
**Where:** 33 files: 25 in `hardware/` (among them `hardware/hub75_adapter.yaml`, `hardware/edge-32mb-module.yaml`), 4 in `application-notes/`, 2 in `architecture/`, `language/spin2/concepts/basic-io.yaml`, `guides/spin2-getting-started.yaml`. Owed before release: a whole re-read and new certification row for each file whose served wording changed, and a diff audit of the rest.
**Evidence:** Stephen, 2026-12-25: "we are the information source"; no `.yaml` outside OBEX and Quick Bytes should point to them.
**Fix:** applied in the working tree 2026-12-25; completed 2026-12-26 from the change-set audit, which found the bare `parallax.com` pointers left in eight hardware files, "DESCRIBED/LINKED only" in `application-notes/p2an001-single-pin-instrumentation-adc.yaml`, and the drivers link in a `source:` field of `hardware/programming-prop-plug.yaml`. Kept: the WiFi module's own address, `http://192.168.4.1`. No link needs probing.

### F-819 — nine `.yaml` files outside `community/` name an OBEX object as their source — `WONTFIX` (found 2026-12-25)
> **KB decision:** not KB: Stephen decided the five Jon McPhalen style files and the other source notes stay as they are
**Where:** the five JonnyMac-derived files in `language/spin2/conventions/`, `language/pasm2/muxq.yaml`, `language/spin2/methods/pinstart.yaml`, `architecture/smart_pin_patterns.yaml`, `architecture/multi_resource_management.yaml`.
**Evidence:** the same ruling as F-566.
**Fix:** none; no file changed.

### F-820 — six lock-event examples watch a fixed lock number, with no lock allocated — `PENDING-VALIDATION` (found 2026-12-25)
> **KB decision:** in batch v1.27.1
**Where:** `language/pasm2/setse1.yaml` (2, one of them on lock 15, the debugger's), `language/pasm2/setse3.yaml` (1), `architecture/event_system.yaml` (3). The class search over the KB found no others.
**Evidence:** Silicon Doc, LOCKS (`silicon-doc-text.txt:3673-3674`): "In order to use a lock, one cog must first allocate a lock with LOCKNEW".
**Fix:** applied 2026-12-25: five build the event from a `LOCKNEW` number; `EVENT_CONFIG3` now shows a pin event. All compile. Owed before release: whole re-read and certification rows.

### F-821 — the streamer's LUT modes do not say that a paired cog's LUT write takes priority over a streamer read — `PENDING-VALIDATION` (found 2026-12-25)
> **KB decision:** in batch v1.27.1
**Where:** `architecture/streamer/modes-reference.yaml` (`immediate_lut`, `rdfast_lut`), `architecture/streamer/dds-goertzel.yaml` (`lut_read`).
**Evidence:** Silicon Doc, LOOKUP RAM, RAM SHARING BETWEEN PAIRED COGS (`silicon-doc-text.txt:500`).
**Fix:** applied 2026-12-25: each says to keep `SETLUTS #0` while the mode runs. What the streamer then outputs is VO-J-219. Owed before release: whole re-read and certification rows.

### F-822 — `X_ALT_ON` is said to change nothing where D[16] is already 1, which holds only with `|`; and two over-wide lines beside it — `PENDING-VALIDATION` (found 2026-12-26, the whole re-read for F-820 and F-821)
> **KB decision:** in batch v1.27.1
**Where:** `architecture/streamer/modes-reference.yaml`, `architecture/streamer/pin-selection.yaml`, `language/spin2/symbols/streamer-symbols.yaml` (`X_ALT_ON`); `modes-reference.yaml` ("only 0 and 1 bits in D[19:16]" for every wide mode); `architecture/event_system.yaml` (`across_restart`, every SETSEn where EF-288 ran SETSE1 only).
**Evidence:** `X_RFBYTE_8P_2DAC4 + X_ALT_ON` compiles to `$A008_0000`, the base being `$A007_0000`; Silicon Doc mode table (`silicon-doc-text.txt:1320-1345`: `bbbb`, `001a`); EF-288 Coverage.
**Fix:** applied 2026-12-26: join with `|`, never `+`; the wide modes carry no `%p` bit; the restart line names SETSE1. No KB example adds `X_ALT_ON` with `+`. Also applied 2026-12-26, from the whole re-read of `pin-selection.yaml` and `streamer-symbols.yaml`: `%a` is in the RFLONG 1-, 2- and 4-bit LUT modes only (`silicon-doc-text.txt:1342-1345`); `%w` / `X_WRITE_ON` turns on the automatic WFBYTE/WFWORD/WFLONG writes, it does not execute WRFAST (`:1441`, `:1535`); a capture lane on a smart pin records its IN flag, which stays high until acknowledged, not "pulses" (`:3845`). The change-set audit found one more `%w` site, `architecture/streamer/overview.yaml` (`D_23`), fixed the same day. Owed before release: certification rows.

### F-823 — interrupt lines: `NIXINTx` as the last instruction before the branch, `STALLI` against `TRGINT2`/`TRGINT3`, a CT1 target already passed at `RETI1`, an event during `WAITX` — `PENDING-VALIDATION` (found 2026-12-26, the interrupts-and-gaps bench)
> **KB decision:** in batch v1.27.1
**Where:** `architecture/interrupts.yaml`; `language/pasm2/`: `nixint1`-`3`, `stalli`, `allowi`, `trgint2`, `trgint3`, `setint1`-`3`, `waitx`, `rep`, `concepts/rep_instruction`, `concepts/event_interrupt_config`; `architecture/`: `cog`, `cog_state`; `application-notes/p2an002-…`.
**Evidence:** EF-433, EF-434, EF-435, EF-436, EF-437 (with EF-112, EF-383).
**Fix:** applied 2026-12-26: where `NIXINTx` may stand and how to stop a CT interrupt; the "do not rely on STALLI" caveat for `TRGINT2`/`TRGINT3` is out; the CT1 re-entry and the instruction after a `WAITX` are stated. The two `REP` files said "shielded" with no word on a `NIXINTx` at the block's end; found when the reports were checked item by item against the files, and added. `architecture/silicon_errata.yaml` has no entry for it, although EF-433 and EF-434 name that file: the Silicon Doc limits `NIXINTx` to use after `STALLI`, so this is not an erratum.

### F-824 — a hub branch target that is not long-aligned is said to cost one more clock, with `ALIGNL` advised — `PENDING-VALIDATION` (found 2026-12-26, the interrupts-and-gaps bench)
> **KB decision:** in batch v1.27.1
**Where:** `language/pasm2/call.yaml`; also in `language/pasm2/`: `calla`, `callb`, `calld`, `jmp`, `reta`, `retb`, `alignl`, `hubexec`, `concepts/execution_modes`, `concepts/branch_addressing`, `concepts/cog_hub_execution`; `architecture/`: `hub`, `fifo`, `cog`; `language/spin2/`: `methods/coginit`, `constructs/inline_pasm`, `integration/spin2-pasm2-integration`; `guides/pasm2-getting-started`.
**Evidence:** EF-442 (no extra clock, six forms, with a control that shows one clock), EF-198. The documents state the extra clock (`silicon-doc-text.txt:351`).
**Fix:** settled 2026-12-26: the served wording of v1.27.0 stays. "Can take one more clock" is true whichever way a form behaves, and the bench did not run cog to hub, backward targets, `CALL D`, `CALLD`, `RETA`, `RETB`, `CALLA #` or `CALLB #`. A first fix took the line out, and its narrower replacements were each found too wide by the change-set audit. EF-442 is now cited in the `source` fields of `call`, `jmp`, `concepts/branch_addressing`, `concepts/cog_hub_execution` and `concepts/execution_modes`. The extra clock of a block READ from an unaligned address (EF-307) and of an unaligned stack long stay.

### F-825 — `ALTx` before a `##` operand, the index register read right after `ALTx`, and where `JMPREL` counts from — `PENDING-VALIDATION` (found 2026-12-26, the interrupts-and-gaps bench)
> **KB decision:** in batch v1.27.1
**Where:** `language/pasm2/altd.yaml`; also in `language/pasm2/`: `alts`, `altr`, `altb`, `alti`, `augs`, `augd`, `jmprel`, `concepts/branch_addressing`; `architecture/cog_state`.
**Evidence:** EF-443, EF-444, EF-445 (with EF-066).
**Fix:** applied 2026-12-26. No KB example writes an `ALTx` before a `##` operand. The nibble, byte and word forms keep their advice, which is right either way.

### F-826 — the `DRVx`/`FLTx` files warn off a second pin instruction directly after the first — `PENDING-VALIDATION` (found 2026-12-26, the interrupts-and-gaps bench)
> **KB decision:** in batch v1.27.1
**Where:** the 16 `DRVx` and `FLTx` files in `language/pasm2/`, `language/pasm2/drvl.yaml` among them.
**Evidence:** EF-439 (36 of 36 ordered pairs, both changes took effect).
**Fix:** applied 2026-12-26: a pin instruction for another pin may follow directly; an instruction that uses DIRA or DIRB as a register keeps the two-instruction rule of the PASM2 Manual.

### F-827 — what the streamer puts out when a paired cog's LUT write lands on its read — `PENDING-VALIDATION` (found 2026-12-26, the interrupts-and-gaps bench; completes F-821)
> **KB decision:** in batch v1.27.1
**Where:** `architecture/lookup_ram.yaml`, `language/pasm2/setluts.yaml`, `architecture/streamer/modes-reference.yaml`.
**Evidence:** EF-438.
**Fix:** applied 2026-12-26: the previous sample can be output again, also when the write goes to another LUT address. `dds-goertzel.yaml` keeps F-821's sentence only (that mode was not run).

### F-828 — CORDIC operand limits: `$8000_0000` in Y, results that do not fit, and the unsigned `QVECTOR` length — `PENDING-VALIDATION` (found 2026-12-26, the interrupts-and-gaps bench)
> **KB decision:** in batch v1.27.1
**Where:** `architecture/cordic.yaml`; `language/pasm2/qrotate.yaml`, `qvector.yaml`; `language/spin2/methods/rotxy.yaml`, `xypol.yaml`; `language/spin2/concepts/cordic_solver.yaml`; `application-notes/p2an002-…`.
**Evidence:** EF-450, EF-451 (with EF-418).
**Fix:** applied 2026-12-26. `polxy`, `qsin` and `qcos` were read: their line about a length of `$8000_0000` stays right.

### F-829 — the ADC in the DAC smart-pin modes is said to be enabled by OTHER for every TT `%1x` — `PENDING-VALIDATION` (found 2026-12-26, the interrupts-and-gaps bench)
> **KB decision:** in batch v1.27.1
**Where:** `architecture/smart-pins/smart-pin-00001-…`, `-00010-…`, `-00011-…`; `architecture/smart_pins.yaml`; `architecture/silicon_errata.yaml` (E6); `language/spin2/methods/wrpin.yaml`.
**Evidence:** EF-448 (with EF-071, EF-219, EF-220, EF-221).
**Fix:** applied 2026-12-26: at `%10` it does not run; at `%11` OTHER runs it, usable on an odd pin only.

### F-830 — how many SINC2 sampling reports to discard, and a USB `WYPIN` to the lower pin alone — `PENDING-VALIDATION` (found 2026-12-26, the interrupts-and-gaps bench)
> **KB decision:** in batch v1.27.1
**Where:** `architecture/smart-pins/smart-pin-11000-…`, `architecture/smart_pins.yaml`; `architecture/smart-pins/smart-pin-11011-…`, `language/spin2/methods/wypin.yaml`.
**Evidence:** EF-449; EF-452.
**Fix:** applied 2026-12-26: three at a 32-clock period, two after an input change; USB states and bytes are written to both pins.

### F-831 — what a Spin2 float overflow returns — `PENDING-VALIDATION` (found 2026-12-26, the interrupts-and-gaps bench)
> **KB decision:** in batch v1.27.1
**Where:** `language/spin2/methods/nan.yaml`, `language/spin2/concepts/floating_point.yaml`.
**Evidence:** EF-446.
**Fix:** applied 2026-12-26: infinity where the result rounds to exactly 2^128, a NaN otherwise. Source lines only, the served text already right: EF-440 and EF-441 (`rep.yaml`, `concepts/rep_instruction.yaml`, `skipf.yaml`, `reta.yaml`), EF-447 (`methods/getcrc.yaml`).

### F-832 — four small edits of the same batch: signed `/` on large constants, a missing example named, and PSRAM not findable in three catalog one-liners — `PENDING-VALIDATION` (found 2026-12-25)
> **KB decision:** in batch v1.27.1
**Where:** `language/spin2/keywords/CON.yaml`; `application-notes/p2an002-…` (`prerequisites`); `community/obex/objects/4080.yaml`, `4087.yaml`, `4162.yaml` (our one-liner only).
**Evidence:** CP-087 and Spin2 v55's operator table; the published example set carries no code for the motor-control part; the three objects' archives carry PSRAM drivers.
**Fix:** applied 2026-12-25 and 2026-12-26.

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

### F-642 — Assembly Chapter 5 keeps "interrupt-free zone" where the REP entry says "shielded block" — `CONFIRMED` (found 2026-11-07)
> **KB decision:** not KB: Assembly master, fixed at its next release
**Where:** `chapter-05-hardware.md:209`, `:219` (p101). The two passages differ only in wording; neither is wrong.
**Fix:** use the Silicon Doc's "shielded" at both, as `instructions-r.md` does (p296).

### F-641 — two layout blemishes seen reading released pages — `CONFIRMED` (found 2026-11-06)
> **KB decision:** not KB: document masters, fixed at each document's next release
**Where:** Debug Window v1.1.5 p109 (`ch10-spectro.md:222`): a line ends 19.3pt past the right margin, inside the gate's 20pt tolerance. deSilva v3.0.10 p43: the code span `long @` splits across two lines.
**Fix:** reword so the list breaks earlier; reword so the span does not fall at a line end, or write `long @label`.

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
**Where:** the published Getting Started, Architect's Guide, PNut-Term-TS Guide and P2AN003 to P2AN007, until each is released again.
**Fix:** none in the masters. Close each when its released PDF reads `pnut-ts`.

### F-316 — published PDFs carry no copyright or licence in their metadata — `PARTIAL` (found 2026-08-21; the mechanism proven 2026-08-22)
> **KB decision:** not KB: PDF metadata
**Where:** 13 of 15 published PDFs on 2026-08-25 («#302»).
**Fix:** each document's `request.json` gives `copyright` and `license`, per document: the PNut-Term-TS Guide is Iron Sheep Productions only, so this is never a platform constant. XMP `dc:rights` waits on whether the Forge has `hyperxmp`; do not load it speculatively in a production build.

### F-317 — seven app notes' `request.json` subtitles contradict their printed covers, and that string becomes the PDF Subject at adoption — `PARTIAL` (found 2026-08-22; 2 of 9 resolved, re-verified 2026-10-05, «#386»)
> **KB decision:** not KB: PDF metadata
**Where:** P2AN001 to P2AN007, `request.json` `metadata.subtitle`.
**Fix:** the cover wins («#283»). Correct it before staging the document. Decide per note whether the cover's descriptive line or the catalog tagline is the subtitle; do not sweep one reading across all seven.

### F-301 — the cross-reference filter's adopt-at-next-release rule was passed over about a dozen times — `PARTIAL` (found 2026-08-19; re-verified 2026-10-05, «#386»)
> **KB decision:** not KB: document production
**Where:** P2AN003, P2AN005 and P2AN006 lacked `p2kb-platform-crossref` in `request.json` on 2026-10-05.
**Fix:** add it between `figures` and `tables` (after `tables`, references inside tables stay dead), then read the returned PDF for wrong links.

### F-300 — published PDFs have empty Title and Author properties — `PARTIAL` (found 2026-08-19; 10 of 17 adopted, 2026-09-21, «#344»)
> **KB decision:** not KB: PDF metadata
**Where:** empty on 2026-09-21: P2AN003, P2AN005, P2AN006, P2AN007, Architect's Guide, Debug Window, XBYTE.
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
| Assembly Reference · Streamer Guide · Architect's Guide · Debug Window | each one's `workspace/<slug>/PUNCH-LIST.md` | reach file |
| Getting Started | its `PUNCH-LIST.md` | `getting-started-body.md:632-634`: the no-cog-free value is `$8000_000F` (EF-120), not −1 |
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

---

## Carry-forward guardrails — investigated and settled; do NOT re-file (full detail in the archive)

- **F-002 (`WONTFIX`):** `?` / `||` operator-form failures were an agent usage error — the KB is correct (`??var` = XORO32 random; `ABS()` not `||`; `?` is the ternary operator).
- **F-036 (`WONTFIX`):** `calld.yaml` — LOC loading a 20-bit address into PA/PB/PTRA/PTRB is not a defect.
- **F-093 (`WONTFIX`):** `lockrel.yaml` C-flag polarity — the appendix's "inverted" claim is the error; the YAML is correct (C = lock-was-held).
- **F-114b (`RESOLVED-INVALID`):** the MIDI display modes KEYBOARD / GRID / ROLL / MONITOR do **not** exist in PNut v55 — do **not** add them to `midi.yaml` (it carries an explicit `not_supported:` claim).
- **Verified-resolved (don't re-chase):** the Jan-2026 streamer KB audit's issues were all reconciled in the 2026-05/06 passes (DAC routing, 32-pin groups, mode encoding, xcont/xzero phase wording, setxfrq 2³¹ formula, streamer symbols). Only the XZERO concept text was open and is fixed (F-003).
