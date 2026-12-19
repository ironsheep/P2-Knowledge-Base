# BV-18 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `CB/bench/logs/headless_261219-132818.log` (L = log file line), program `CF/tests/test-bv-18-lut-end-2.spin2`
(S = program line), .bin sha256 `940430f631926a9a...aee60` (21,011 bytes). Group A bare board, no pins, 2026-12-19,
Rev C, N = 1 board, every engine in cog 1 (script). Second reader: every leg and the two case classes re-derived from
the raw register values with the program's own pre-registered classes (S:158-243, class code S:957-989, legs
S:871-955 and :1113-1158, engine S:1206-1308).

**Order kept.** Written before opening any first-read file in `CF/analysis/`. Form from
`CB/analysis/BV-04b-second-read.md`. Method: `/tmp/claude-1000/s/184978638686/scratchpad/second-a/s2_bv18.py`
(`python3 -I <script> <log>`) parses the 45 run lines, re-applies each leg's rule (kind, reach, PB, IRET1, which pad
register alone is non-zero, its value) and the ARM class rule. A "label" is a leg printed as `held`; every run line
here prints the raw `kind IRET1 reach PB c l h z p f ptr mark`, so every leg has its raw values behind it. Not printed:
which cog address or memory the executed long came from, and the instruction at PC `$400` (see 2).

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line L137 | `--- end of report: 116 lines above ---`, whole |
| Lines from the `=== BV-18` title (L21) to L136 | 116, contiguous, all `Cog0`: matches N |
| End marker | `=== END ===` L138; `* Hi! from FLASH *` L15 |
| Truncation, RIG FAIL, `rbBad`, "did not report", "differs from its saved copy" | none (longest line 284 characters with stamp, under LINE_MAX 400); window restored in all 45 runs |
| Layout control L43 | held (post-load pads at eng + `$7E0`, L38) |

All 45 engine runs reported (`rep 1`), `mark 1`. Pre-run sub-reading L42: 16 zero longs in hub `$000..$3FF`, none in
`$400..$4FF` (printed only; all of both spans are padded in the window, S:129-136).

## 1. Legs and controls (script, per run)

All 39 leg lines (13 legs x 3 runs) hold when re-derived: `+ JMP $000` kind 1 (LAND000), PB `$0000_0001`; `+ cog pad` e_lc `$1C1`; `+ LUT
pad` e_ll `$201`; `+ _RET_` kind 5, reach 3; `+ ISR LUT/cog/hub loop` kind 4 with IRET1 `$3FF`, `$3F`, `$1930`; `- JMP`
kind 3 with every pad register 0, both with the FIFO idle and primed; the four hub pads each write their own register
alone, saved value `$404` (pad `$400`), `$1944`, `$2178`, `$2278` (all X + 4, printed only, S:149-156). These show the
rig sees a cog pad, a LUT pad, a hub pad, a TRAP, an interrupt catch and a normal return, so a pad write is not
invisible. **The step is measured:** cog and LUT pads save pad + 1 (`$1C0` to `$1C1`, `$200` to `$201`, L47, L49); a pad
in hub saves pad + 4 (`$400` to `$404`, L61).

## 2. ARM and ARM-F (VO-J-107), what the rows show

ARM (FIFO idle), L59 / L89 / L119 identical: `kind 2` (PAD), `reach 3`, `mark 1`, `PB 0`, `IRET1 0`, `c $0000_0402`, `l h z
p f` all 0, `ptr $0` in run 1. ARM-F (primed), L73 / L103 / L133: same but `c $4000_0402`, `ptr $2274`. Script:
**COG-PAD, value `$402`** in 6 of 6 reads (ARM 3, ARM-F 3); the `$4000_0000` in ARM-F is the Z flag the CALLD saved
(the engine's last `cmp ... wz` is Z = 1 for the ARM-F mode and Z = 0 for ARM), so the saved flags are this run's own.
Reproduces L135 and L136 (value taken as the low 20 bits, S:979).

**Which long ran, at which PC.** The long is one that wrote `e_lc` and nothing else: the cog pad `calld e_lc,e_lreg`
(`$FB20_A05E`, L41). A CALLD saves the PC after it; `$402` therefore means the pad ran when PC = `$401` if the
cog/LUT step 1 holds (measured in 1: pad + 1), and it cannot be a hub-style save, where a pad saves a multiple of 4
(`$404` at L61; `$402 mod 4 = 2`). `reach 3` shows `$3FF`'s `mov e_reach,#3` ran (S:1191), so the pad ran **after**
`$3FF`, and a value over `$3FF` cannot come from a pad before it. The log does not print the address of memory that
supplied the long. The long's identical copies are cog 1's RAM `e_end..$1F3`, PA and IRET1 (S:1217-1223) and the hub
`h_img` word (S:1175). A wrap of `$400` and `$401` onto cog `$000` and `$001` would have run `calld pb` or the
`tjnz` to `e_land0` and shown `PB` non-zero or kind 1 (they did not: `PB 0`, kind 2). So **the memory and address
are unexplained by this log**. What ran at PC `$400` is unknown: it set no pad register, changed no flag, left `reach`
and `mark` as they were (class text S:182-183 says the pad names the FIRST landing, not every long run).

**Attack on the rig as a source.**
- *The fill.* The fill puts the cog pad in `e_end..$1F3`, PA and IRET1, the LUT pad in `$200..$3FB`; this explains why
  a pad exists to be run, not why the PC reached `$401`. A cog pad run before `$3FF` could not save `$402`.
- *The engine's own code.* `e_lc` is written only by the cog pad (S:1288); the engine never executes into the fill range
  before `jmp #\$3FC` (S:1257).
- *A stale fetch / FIFO.* Run 1 ARM has `ptr $0`, the same as every cog-only leg (L45..L57) and unlike every hub leg
  (`ptr $408, $1948, $217C, $227C`): GETPTR shows no hub fetch began (sub-reading, S:184-193, never a gate). Runs 2 and
  3 print `ptr $2274` for every mode, a FIFO pointer **carried across COGINIT in cog 1** (a leftover from the previous
  cycle's ARM-F, visible in the cog-only legs of runs 2 and 3), yet ARM reads the same class and value with it carried
  (run 2, 3) and without it (run 1). ARM-F's pointer is unchanged from the RDFAST value (`$2274` at L71 and L73): no pad
  of the FIFO block was fetched.
- *The interrupt.* `kind 2`, `IRET1 0`: INT1 did not cut in before the landing's STALLI (the `- JMP` legs show the same).
- *A leftover from an earlier leg.* Each run is a fresh COGINIT; LUT `$200..$3FF` is rewritten
  by the engine (WRLUT `$1FB` down to `$000`, then `$3FC..$3FF`). The only carried state seen is the FIFO pointer above.

## 3. Verdicts

| Case | My verdict | Printed line reproduced | VOID |
|---|---|---|---|
| ARM (FIFO idle) | COG-PAD, saved value `$402`, 3 of 3 | yes (L135) | no |
| ARM-F (primed) | COG-PAD, saved value `$402`, 3 of 3 | yes (L136) | no |

**Narrowest claim.** On Rev C silicon (N = 1), a cog that executes the non-branching `mov e_reach,#3` at LUT `$3FF` runs
on and reaches a `calld e_lc,e_lreg` (the cog-pad long) that saves PC bits `$402`, which is `$401` + 1 under the
cog/LUT step; no LUT, hub, post-load or FIFO pad and not cog `$000` ran first, in 3 of 3 runs with the FIFO idle and 3
of 3 primed. **Limits travelling with it:** the memory and address that supplied the long are not read (only the pad
long's value identifies it); the first long run at `$400` is not seen; "COG-PAD" names the first landing, not every
long; one `$3FF` instruction (a `MOV`), one pad value, one FIFO block, N = 1. It does not say the cog wraps, rolls into
hub execution, or reads cog RAM at `$400`; the program's name "a pad in cog RAM past the image" is the register it
wrote, not a measured address.

## 4. NOT CHECKED

- A different `$3FF` instruction, a different cog, a cog other than cog 1, a FIFO left by hub execution.
- The recompile (arbiter verified the .bin) and any run beyond N = 1 board.
- What PC `$400` executed and which memory held the pad long at `$401` (needs a redesign that names each address).

## 5. Compared with the first read

Opened only after sections 0 to 4 were final (`CF/analysis/BV-18.md`). My verdicts were not changed.

- **Per case: agree.** ARM and ARM-F each COG-PAD with saved value `$402`, 3 of 3, not VOID, legs and controls held
  (46 `held` lines = 15 x 3 + the layout control; I count the same 39 leg lines plus 6 controls plus L43).
- Both reads say the same about the claim: the class holds, the value shows a PC beyond `$3FF` (pad at `$401` by the cog
  step), and the memory and address that supplied the long are not given by the log; the "cog RAM past the image" gloss
  is the class's label (their section 3, my 2 and 3). Both read ptr as printed (0 in run 1; `$2274` carried in runs 2, 3).
- **Statements of theirs my derivation does not support**
  - Section 3, "Cog `$002..$061` ... none ran (every other register 0, kind 2). Executing those longs as data would have
    left traces; none shows." The printed registers exclude cog `$000` and `$001` (PB 0, kind 2) but not `$002..$061`:
    those are the engine's set-up instructions (`mov e_blk`, `rdlong`, the fill loop), which write only registers this
    report does not print, and a re-run of that code ends at `jmp #\$3FC` again. I leave "ran or not" for that stretch
    **undecided**, not excluded; it does not change the verdict, since the pad's saved `$402` still needs PC `$401`.
  - Section 3, "Flags at the pad: ... C = 0, exactly what the engine's two `cmp` left (S:1250-1251)". Those two `cmp`s are
    `wz` only (they set Z); C = 0 is left by the fill loop's `cmp ... wc` (S:1220). The values (Z 0 and 1, C 0) are as
    they say; "any long run before it did not change C or Z" holds only for a long that changed them to a different value.
  - Section 6 "the FIFO pointer did not move" as agreement with SD:351 is supported for ARM run 1 (`ptr 0`) and ARM-F
    (`$2274` = the RDFAST value), not for ARM runs 2 and 3, where the carried pointer hides it (they say as much in
    section 3; the section 6 wording is wider).
- **Where theirs is sharper than mine.** Their section 3 "Pipeline" alternative (a CALLD that saved PC + 2 at a rolled PC
  would put the pad at `$400`) is not excluded by the log; my claim says `$401` "under the cog/LUT step", and I accept
  that the step at a rolled PC is not measured, so the PC of the pad is `$401` or `$400`, not `$401` alone. That narrows
  my claim sentence; it does not change a verdict. Their re-run design (3 last paragraphs) I did not assess.
- **Was I wrong anywhere?** Only in the sense above: I wrote PC `$401` more firmly than the step measurement allows.
