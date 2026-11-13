# P-M (Visit 4, load 1) — second read, Part A (AUTHORITATIVE-SOURCES §1.5.3)

Log `tests/logs/debug_261113-154709.log` (git-ignored; **L** = line of the log), program
`tests/test-evidence-trust-pm-smart-pin-modes.spin2` (**S** = line; commit 9825e495, 1,539 lines), design
`pm-design.md` §V4 (**D§**), review `pm-review-v4-1.md` (two rounds), all under
`engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/` or
`engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/`.

**Order kept.** Part A below was written from the program, the design §V4, the review, the raw log, the
Silicon Doc text for the modes (SD:3770-3843, :4575-4593, :4663-4727), the accepted ledger (EF-229 … EF-235)
and `smart_pins.yaml:492-498`. I did **not** open the first reader's `pm-analysis.md` for this run: the folder
`2026-11-13-evidence-trust-v4-results/` was empty when I started. I did read, as context the dispatch named, the
Visit-2 `pm-analysis.md` (§3.1 and the (h)/(i) entries) and `pm-second-read.md` (format model), and the
`RESULTS.md` P-M rows. Part B (rulings on the first reader's draft) is not written in this round.

Script (scratchpad, nothing reused from other folders), run as `python3 -I rederive.py <log> <container.bin>
<rebuilt.bin> <spin2>`:
`/tmp/claude-1000/-workspaces-P2-Knowledge-Base/5ca32868-ba99-4319-bb86-81d2060a92f4/scratchpad/v4pm2/rederive.py`
(output kept in `…/v4pm2/out.txt`). Every figure below comes from it unless it is one raw value quoted with its
line. Rebuild: `pnut-ts -d` on a scratch copy at `…/v4pm2/b/p.spin2`.

---

## Summary of verdicts

| Question | My verdict |
|---|---|
| Binary identity | **PASS** (size, hash, rebuild, download line; load-time identity by size and mtime, not by hash: A0) |
| Gates (PATH, CTL M4, M4R route, M4R ADC read state, premise on every cell) | **PASS**, all re-derived; premise 282 of 282 cells equal my own intended word |
| Visit-2 builder defect fixed | **Yes, on silicon**: every mode cell now ran as its intended condition (A1) |
| Any non-result word | **None**: no HUNG, TRAP, RIG FAIL, NO READING, NOT SEPARABLE, OTHER, `!`, `~` (A0) |
| (h) M4R ADC loading | **Answered**: EXERCISED, LOAD SEEN class U at OUT 0 and OUT 1 (A3) |
| (i) DOC cells | **Answered**: `%11100\|P_OE` L L, `%11110\|P_OE` H H, AS DOCUMENTED (A3) |
| ADC modes `%11000/1/2`, P4 | TT=%00 pad floats and rises as in M4R (U at both OUTs; attribution inferred); TT=%01 pad low, OUT not followed (A4) |
| `%11011` pair, 4 D[15:14] settings | **Both pads kept their pre-charge at TT=%00 and TT=%01** (F F F F); FLOATS BOTH PINS; no pull seen (A5) |
| `%11101`, `%11111`, P4 | TT=%00 F; **TT=%01 held low at OUT 0 and OUT 1** (F F L L); OUT not followed (A6) |
| Program's printed verdicts | **All 9 mode-arm pin lines, 3 ADC read-state lines, 4 USB IDLE lines, loading, DOC and gate lines agree with my re-derivation; no disagreement** |

---

## Part A — re-derived from the program, design, review and raw log

### A0. Gates before any reading

| Gate | Check | Result |
|---|---|---|
| Source identity | `git show 9825e495:<path> \| sha256sum` = working-tree file = `36a0f85e…495043`; the `.spin2` is committed and clean (git status lists only unrelated untracked paths) | pass |
| Binary identity | Rebuilt from a scratch copy with `pnut-ts -d` v1.55.12, exit 0: **21,678 B, SHA-256 `3fc6edbeecfc6e222e4c5da4a50587d533963a75017fa9329b0b80cd8e16777c`**. The container `.bin` is byte-identical to the rebuild (script A0) and equals the design's hash (D§V4 Build row) | pass |
| Download line | L14 `File: test-evidence-trust-pm-smart-pin-modes.bin \| Size: 21678 bytes \| Modified: 2026-11-13T19:52:40.688Z`: size equal; `Modified` equals the container `.bin`'s mtime (12:52:40.688 -0700 = 19:52:40.688Z); L16-17 checksum SUCCESS, download SUCCESS | pass |
| What the log cannot show | The log carries no hash of the loaded image. Identity of the *loaded* bytes rests on size + mtime + deterministic rebuild; a different file of 21,678 B with the same mtime is not excluded by the log | noted (NOT CHECKED) |
| `pins_ok` | No `RIG FAIL` line after the legend (L25 is followed by RAW PATH at L26). `pins_ok` includes `bldok` for all nine mode arms (S355-356) and the image-layout checks (S357-360) | pass |
| Line count | 94 physical lines + trailing newline; 75 `Cog0` lines = 2 `INIT` (L18-19) + **72 body lines (L20-L91, title to `=== END ===`)** + `<END_SESSION>` (L92). My count from the program's structure (S300-323 and the judge order S830-842): 6 header/legend + PATH 4 + CTL 4 + M4R 5 + loading 2 + DOC 2 + ADC arms 15 + USB arms 24 + `%11101` 4 + `%11111` 4 + PINS 1 + END 1 = **72**; equals D§V4.9 (about 72) | pass |
| RAW lines | 36 = 3 repeats × 12 arms (PATH, M4-CTL, M4R-PAD, nine mode arms) | pass |
| Non-result words | Searched by script: `HUNG`, `TRAP`, `RIG FAIL`, `OTHER`, `NO READING`, `NOT SEPARABLE`, `NOT EXERCISED`, `NOT AS DOCUMENTED`, `FAIL`, `DIFFERS`, `NO LOAD`, `IDLE IN EVERY`, `ONLY WHERE`, line-ending `~`, and `!` after a condition word: **0 occurrences each** | pass |
| Every other word explained | The distinct upper-case phrases in the verdict lines are all pre-registered readings of D§V4.5: `PASS` (4 gates, L29, L33, L37, L38), `EXERCISED` and `LOAD SEEN` (L39-40), `AS DOCUMENTED` (L41-42), `THE ADC CONVERTS IN EVERY SETTING` (L46, L51, L56), `THE FLOATING PAD MOVES AS M4R'S NORMAL-MODE ADC INPUT MOVED IT (attribution inferred; no hold claimed)` (L47, L52, L57), `FLOATS` (USB and serial TT00 lines), `HOLDS LOW REGARDLESS OF OUT` (L47, L52, L57, L85, L89), `FLOATS BOTH PINS` (L63, L69, L75, L81). `FLOATS BOTH PINS` is a reading (the IDLE comparison's second outcome, S1178-1179), not a non-result. The other lines are tool lines, not judged: L1-17 (logger header, baud, download), L18-19 `Cog0 INIT …` (loader lines), L90 `PINS … cleared`, L91-92 end markers | pass |
| Longest line | 282 characters including the 32-character timestamp prefix; `LB_N` is 400 (S288); no `~` | pass |

### A1. The Visit-2 defect, and what ran now

Visit 2's `o * F_OUT | pr * F_PRE` made flag words 0, 0, 2, 2 and ran every mode cell with OUT 0. Now S490 is
`(o * F_OUT) | (pr * F_PRE)`. I did not rely on that: I wrote the intended condition word of every cell from the
arm layout alone (flags {pre-high OUT0, pre-low OUT0, pre-high OUT1, pre-low OUT1} per TT, TT = cell >> 2; the
CTL and M4R literals from the DAT tables S1320-1344; word = flags | TT<<3 | `$60` if OUT | `$780` if pre-high;
the formula is the one the legend L24 prints) and compared all 282 recorded cells (36 rows, cell counts 12 / 10 /
8 per arm): **282 of 282 equal, none marked `!`**. The condition word's pad bits (7-10) are read on silicon after
the release and before any mode word (S1438-1445), so the pre-charge of P4 (through P3), P4, P5 and P6 in every
cell is a measured fact, not an assumption. The silicon pattern that betrayed Visit 2 (P6 = 0, 0, 1024, 1024, …)
is now P6 = **1024, 0, 1024, 0, 1024, 0, 1024, 0** in every ADC row (e.g. L43): the pre-charge alternates as built.
OUT readback bits 5-6 of the word (`$60` set in OUT-1 cells) agree. The review's own caveat stands (the OUT
readback is OUTA, not the pin; S1434-1437): it can fail on a worker-code error, not on silicon.

### A2. Gate re-derivation

| Gate | Rule (D§V4.5; S571-596, S844-906) | Values | Verdict |
|---|---|---|---|
| CTL PATH | P4>P3 and P5>P6 read 1024 high / 0 low, 3 repeats | L26-28: `1024/0` both routes, 3 of 3 | PASS (L29) |
| CTL M4 | premises 12 cells; P5 and P6 own pre-charge in cells 0-3; cell 0 P3 1024, cell 1 P3 0; pair (2,3) F on P3 | L30-32 identical in 3 repeats: cell 0 `1024/0/0 $065`, cell 1 `0/1024/1024 $786`, cells 2/3 `1024/1024/1024 $782`, `0/0/0 $000` | PASS (L33) |
| CTL M4R route | premises 10 cells; P6 own pre-charge in all 10; P5 1024 / 0 in cells 0/1 and 4/5; pair (2,3) F on P5; P3 = P5 in cells 0-3 | L34-36: P5 col 1024, 0, 1024, 0, 1024, 0 …; P3 = P5 in cells 0-3 (1024, 0, 1024, 0) every repeat | PASS (L37) |
| CTL M4R ADC read state | cells 4/5 P3 strictly inside 0..1024 and cell 4 > cell 5, every repeat | cell 4 / cell 5 P3 = 860/187, 864/194, 862/203 | PASS (L38) |

CTL PATH and CTL M4 are not new evidence of the modes: they show the two observer routes and the Hi-Z follow cells
work. The control cells can fail: each rule is an exact count test, and the old defect would have failed the premise.

### A3. Held Visit-2 items

**(h) M4R ADC loading** (`P_ADC_1X`, normal mode, DIR low; cells 6-9; D§V4.5; S908-956). Script, over all three
repeats (not only the repeat-1 echo in L39-40):

| OUT | P3 (read state), both cells, 3 repeats | P5 pad pre-high / pre-low | Class | Gate result |
|---|---|---|---|---|
| 0 | 444 … 591, always strictly inside | 1024 / 530 (all 3 repeats) | U | EXERCISED, LOAD SEEN (L39) |
| 1 | 465 … 607, always strictly inside | 1024 / 531 (all 3 repeats) | U | EXERCISED, LOAD SEEN (L40) |

The negative control sits in the same run: plain Hi-Z P4 cells (M4R cells 2/3, CTL M4 cells 2/3) read F on P3 and
P5 (L30-37), so the rise is not the observers'. P6, a plain Hi-Z pad, read its own pre-charge in all ten M4R cells.
Versus Visit 2 (as quoted in the Visit-2 `pm-analysis.md` §3.2, not re-derived here): class X then, pre-low 528 /
529; now class U (the new shape class), pre-low 530 / 531. The program's U is a stricter name for the same data
shape. **(h) is answered** and sets `lr[0] = lr[1] = U` for the attribution line.
If the reading is a single monotone crossing of P5's logic threshold (an assumption: only totals are printed,
D§V4.5 "Halves"), 494 reads × 12 clocks = 5,928 clocks = 29.6 µs; I do **not** propose that as a claim.

**(i) DOC cells** (cells 4-11 of CTL M4, TT=%01, pad on P3, P5 and P6 float controls):
`%11100|P_OE` OUT 1 / OUT 0 L L (cells 4-7: P3 0 in all four, with P5 and P6 reading 1024 / 0 = own pre-charge),
`%11110|P_OE` H H (cells 8-11 read `1024/1024/1024 $7EB`, `1024/0/0 $069`, `1024/1024/1024 $78A`,
`1024/0/0 $008`, L30: P3 = 1024 in all four, P5 and P6 own pre-charge). Re-derived pair classes (OUT 1, OUT 0) per
repeat: L L, L L, L L and H H, H H, H H. **AS DOCUMENTED** (L41-42; SD:4660 held low, SD:4714 held high). The same
cells were read at Visit 2 (Visit-2 `pm-analysis.md` EF-NNN(i)); the DAT tables are unchanged.

### A4. ADC modes `%11000`, `%11001`, `%11010` on P4 (pad read on P5; L43-57)

Per arm, 3 repeats; the row layout is `P3/P5/P6 $cond` for cells 0-7 (TT00 OUT0 hi, OUT0 lo, OUT1 hi, OUT1 lo; TT01 the same).

- P3 (P4's read state) is **strictly inside 0..1024 in all 72 cells (9 rows × 8)**: code C C C C per repeat
  → "THE ADC CONVERTS IN EVERY SETTING" (L46, L51, L56). TT00 range 434-605 (pre-high 563-605, pre-low 434-503);
  TT01 range 157-204.
- Pad on P5: cells 0/1 = 1024 / **530**, cells 2/3 = 1024 / **530-531** (all 9 rows; set {530, 531}); cells 4-7 = **0**
  in all four. P6 own pre-charge in all cells (0 failures of 72). Classes per pair: U (OUT 0), U (OUT 1), L (TT01
  OUT 0), L (TT01 OUT 1) in all 9 rows → **U U L L**.
- **TT=%00 reading.** U at both OUTs, `lr` = U at both OUTs, P3 state C in those pairs, ADC line a reading: all
  the V4.3 row-5 conditions hold, so the pre-registered name is correct and I agree with the printed
  "THE FLOATING PAD MOVES AS M4R'S NORMAL-MODE ADC INPUT MOVED IT (attribution inferred; no hold claimed)"
  (L47, L52, L57). **Beyond the pre-registered class equality**: the counts themselves equal M4R's (530 /
  531, in both) and the P3 range at TT00 (434-605) is the M4R loading range (444-607). I read that as the same
  state, not just the same class. It is still an inference by comparison, as the printed name says.
- **TT=%01 reading.** Pad 0 of 1024 reads after both pre-charges and both OUTs: **held low, OUT not followed**
  ("HOLDS LOW REGARDLESS OF OUT [held = drive, pull or ADC input load, strength not measured]"). Corroboration
  that does not depend on P5: the ADC's own bits (P3) at TT01 are 157-204, the low-rail region: M4R cell 5 (P_ADC_1X
  driven low) read 187 / 194 / 203, cell 4 (driven high) 860-864. A floating mid-level pad would read 434-605.
  Neighbours P5 and P6 kept their own pre-charge while P4 was held low (L43-57 cells 4-7), so the low reading is
  not coupling into the plain pads.
- Not claimed: that the ADC input load made the TT00 rise; that TT01's low is a drive and not a pull.

### A5. `%11011` USB pair, P4 = DM (read on P3), P5 = DP (read on P6), four X settings (L58-81)

All 12 raw rows (4 variants × 3 repeats) are **identical** (script): P3 `1024, 0, 1024, 0, 1024, 0, 1024, 0`, P6 the same,
condition words as intended in every cell. Codes **F F F F** for DM and for DP in every variant and repeat.
Names: "TT=%00 FLOATS; TT=%01 FLOATS (OUT overridden, SD:3843: OUT names the cell)" (L61-62, L67-68, L73-74, L79-80);
no rider, because there is no H or L. The IDLE comparison, with my own expected classes (host DM L, DP L; device FS
DM F, DP H; device LS DM H, DP F), gives for **all four variants, both TT: FLOATS BOTH PINS** (L63, L69, L75, L81):
agrees with the program, which uses the same expectation table (S1148-1150).

- What the data say: with DIR low, in reset, for both TT settings, neither pad was pulled to either rail inside about
  62 µs. That is a finding on the pull resistors' state in reset, not on drive strength. (A 15 k or 1.5 k pull
  would move a pad's charge in far less than 62 µs for any plausible pad capacitance, but I have not measured
  the capacitance and I do not propose that as part of a claim.)
- The pre-registered prediction (D§V4.5 "Stated predictions"): host FS F F both pins at TT00 and TT01. **Met**, and
  extended to host LS, device FS and device LS.
- The relation to SD:4581-4583: those lines describe the IDLE state of an enabled pair; they say nothing about a pair
  held in reset. The result neither agrees nor contradicts them. At TT00 SD:4579 ("will disable the output drive"
  for `%0_11011_0`) agrees with a floating pair.
- DP is read by P6 through P5's read state (plain P6, A = -1, S197). That P5's read state follows P5's pad in a
  USB-mode pin is shown by the data themselves: P6 reads 1024 after a high pre-charge and 0 after a low one in all
  96 cells (12 rows × 8); a constant smart IN could not do that. The D§V4.10 risk 1 caveat (no in-run proof of its own) stays, and I
  do not weaken it.
- Odd pin tested is P5 in this pair only; the modes on an odd pin outside the USB pair are not tested (ruling).

### A6. `%11101` and `%11111` on P4 (pad on P3; P5 and P6 plain Hi-Z float controls; L82-89)

All 6 raw rows identical (script): P3 `1024, 0, 1024, 0, 0, 0, 0, 0`, P5 and P6 own pre-charge in every cell (0
failures). Codes **F F L L** in both modes and all repeats → "TT=%00 FLOATS; TT=%01 HOLDS LOW REGARDLESS OF OUT
[held = drive or pull, strength not measured]" (L85, L89); the TT-rule name ("= AS THE TT RULE", pattern F F L H)
was **not** printed and its pattern did not occur.
- At TT01 with OUT 1 and a high pre-charge (cell 6, `$7EB`) P3 read 0 of 1024: the pad did not stay high, did not
  go high; the OUT bit read back 1 (`$060` set). So in reset TT=%01 did not pass OUT to the pad in either mode, in
  the tested window.
- Relation to the documents: `smart_pins.yaml:496, :498` say "Not documented: the state during reset" for both
  modes; the Silicon Doc TT table (SD:3797, :3804) says smart modes enable the output at x1 and non-DAC smart modes
  take "SMART/OUT" and marks overridden-OUT modes with `*` (SD:3843); `%11101` and `%11111` carry no `*`. A literal
  reading ("OUT drives") predicts OUT 1 → H at TT01. The measurement is L. The document does not say what SMART is
  in reset, so I classify the relation as **silent** (the reset case), with a note that the literal reading of
  SD:3804 is not what was seen. **This is a QUESTION for the arbiter** (end of file).
- Neighbours P5 and P6 kept their charge while P4 was held low, as in A4.

### A7. Every printed line against D§V4.5

| Lines | My verdict from the raw rows | Printed | Agree |
|---|---|---|---|
| RAW PATH L26-28 | PASS | PASS (L29) | yes |
| RAW M4-CTL L30-32, gate L33 | PASS | PASS | yes |
| RAW M4R-PAD L34-36, gates L37, L38 | PASS, PASS | PASS, PASS | yes |
| Loading L39, L40 | EXERCISED; U at each OUT | same | yes |
| DOC L41, L42 | L L; H H, AS DOCUMENTED | same | yes |
| `%11000/1/2` RAW L43-45, L48-50, L53-55 | C C C C; U U L L | L46/L47, L51/L52, L56/L57 | yes |
| `%11011` ×4 RAW L58-60, L64-66, L70-72, L76-78 | F F F F both pins; FLOATS BOTH PINS at TT01 and TT00 | L61-63, L67-69, L73-75, L79-81 | yes |
| `%11101` RAW L82-84, `%11111` RAW L86-88 | F F L L | L85, L89 | yes |

My names were built by my own phrase table from D§V4.5 (not from the program's `lpart`) and the three ADC lines,
four pair lines and four IDLE lines compared equal in text where the script prints both. Repeats: all three repeats
give the same class in every arm (the script checks 13 pin-code columns and 3 read-state columns across repeats). No cell fell to X, N or P.

### A8. Coverage and independence

- The 9 mode arms are different configurations (3 ADC words, 4 USB X values, 2 serial words), not repeats: identical
  results across them add coverage of settings, not independent confirmation of one setting. The three repeats per
  arm add stability under one load only (§1.5.5).
- Window: the first read is about 84 clocks after the release (design V4.9); 1024 reads at 12 clocks per read triple
  (`rep #6` of six two-clock instructions, S1480-1486) end about 12,380 clocks, about 62 µs, after it. A count of 0 or
  1024 of 1024 means the pad was never read in the other state during that window.
- Arm order was fixed (PATH, CTL, M4R, ADC arms, USB, `%11101`, `%11111`) on one load; `PINCLEAR` runs before and
  after each run and at the end. A residual smart-pin state (Z outliving WRPIN 0 and DIR 0, a Visit-2 observation)
  is not excluded by the log. The TT01 L readings occur in the first mode arm after the DOC cells (`%11110`, held
  high) and again two arms after USB (F), so they do not look order-driven. A different order was not run.

---

## My proposed EF claims (scope terms; arbiter decides entries and ids)

Applicability common to all: Rev C P2 Edge, bare board (no jumpers), 200 MHz, VIO group as the Edge supplies it (not
measured), RAM load, `pnut-ts -d` v1.55.12, **21,678 B, SHA-256 `3fc6edbeecfc6e222e4c5da4a50587d533963a75017fa9329b0b80cd8e16777c`**,
pins P3-P6 only, pin under test **P4** (even; DM in the USB pair, DP on P5), pad window about 62 µs after release,
smart word written with DIR low (reset), pad pre-charged high and low in normal mode and released. Support:
`single-run` (one load) with 3 identical repeats per arm, `re-derived` by this reader. Kind: characterization (the
documents say "Not documented" for these states, `smart_pins.yaml:492-498`). Relation: silent unless stated.
Outcome of each: CONFIRMED (the pre-registered reading printed, the re-derivation agrees).

1. **ADC smart modes, TT=%00.** With P4 written `P_ADC|P_ADC_1X`, `P_ADC_EXT|P_ADC_1X` or `P_ADC_SCOPE|P_ADC_1X`
   (X as in the program), DIR low, TT=%00, at OUT 0 and OUT 1, a floating pad pre-charged high read high in 1024 of
   1024 reads and a pad pre-charged low read high in 530-531 of 1024 (as seen by P5's B input); the ADC read state on P3 was strictly
   inside 0..1024 in every cell. The same counts and P3 range were read with P4 in normal mode with `P_ADC_1X`, DIR low (M4R,
   same run), while plain Hi-Z pads kept their pre-charge. Reading is "moves as M4R's normal-mode input moved it":
   attribution to the ADC input is **inferred from class and count equality**; no cause is measured. *Not tested:*
   an odd pin, other ADC input modes (3x … 100x, FB), other X, windows above 62 µs, a pad level that was not pre-charged.
   *Controls:* CTL PATH, CTL M4, M4R route, M4R ADC read-state gate, 282 of 282 premises, P6 own pad per cell.
2. **ADC smart modes, TT=%01.** Same words: the pad read low in 0 of 1024 reads after either pre-charge, at both OUTs;
   the ADC's own bits read 157-204 (the low-rail region the M4R driven-low cell gave, 187-203). Held = drive or pull
   or ADC input load; strength not measured; OUT is not followed. *Not tested:* as in 1.
3. **`%11101` and `%11111`, P4.** TT=%00: pad kept its pre-charge (F). TT=%01: pad read low (0 of 1024) after either
   pre-charge and at OUT 0 and OUT 1 (held low, drive or pull, strength not measured), with P5 and P6 keeping their
   own pre-charge. Relation: silent for the reset state; the literal reading of SD:3804 for non-`*` modes is not what
   was seen (QUESTION). *Not tested:* X values other than those in the program, odd pin, IN/Z, TT %10/%11.
4. **`%11011` pair (P4 = DM, P5 = DP).** In all four D[15:14] settings (host FS `$CF5C`, host LS `$81EB`, device FS
   `$4F5C`, device LS `$01EB`), at TT=%00 and TT=%01, with DIR low, neither pad was pulled to either rail inside about
   62 µs (both read F: DM on P3, DP on P6 via P5's read state). Relation to SD:4581-4583: neither agrees nor contradicts
   (it describes IDLE of an enabled pair); SD:4579 agrees at TT=%00. *Not tested:* DIR high, other pairs,
   strength or resistor values, windows above 62 µs.
5. **(h) and (i), as RESULTS.md plans:** fold into the record, not standalone. (h) is the premise reading of claim 1
   (EXERCISED, class U at both OUTs, P3 444-607, P5 1024 / 530-531). (i) goes under Controls of the M4-out record:
   `%11100|P_OE` held low and `%11110|P_OE` held high at TT=%01 with OUT 0 and 1 over both pre-charges, relation
   `agrees` with SD:4660 and SD:4714 (held = drive or pull; TT=%00 not tested).

Served-text constraints of D§10-11 are unchanged: nothing above says "drives", names a resistor as measured, or states
that the ADC input is the cause without "inferred".

## Not checked

- The loaded image's hash (the log has none); identity rests on size, mtime and a deterministic rebuild.
- Halves (512-read halves are not printed; D§V4.5), so no crossing time or settling reading is derived from this log.
- Arm order and carry-over between arms (A8); capacitance of the pads; neighbouring-pin coupling beyond P5 and P6.
- The first reader's draft (Part B, not yet written in this round).
- I did not hand-trace the analysis code through the review's constructed records; the equivalence between my re-derived
  lines and the program's printed lines is by recomputation from the raw rows.

## QUESTION for the arbiter

1. SD:3804 ("0x = SMART/OUT drives output") for the non-`*` modes `%11101` and `%11111`: shall the relation be filed
   `silent` (reset case not described; the literal reading of the table is not what was seen) or `contradicts`?
   I propose `silent` with the note. Needs your ruling before any EF text.
2. (h) and (i): fold into the M4-out record as RESULTS.md plans (my proposal), or file standalone?

(Both questions were ruled by the arbiter after Part A: (1) `silent`, (2) fold. Part B applies the rulings.)

---

## Part B — ruling on the first reader's `pm-analysis.md`

Written after Part A was complete. Rulings carried in: relation for `%11101` / `%11111` is `silent`; the Silicon Doc
line (`part4-smart-pins.txt:103`, = `silicon-doc-text.txt:3804`) "0x = SMART/OUT drives output" names the smart pin's
own output (SMART) standing in for OUT, not OUT. **So "OUT is not followed" at TT=%01 is expected, not a tension;
the document does not say what SMART outputs while the pin is in reset, and a held-low pad is consistent with it.**
This replaces my Part A wording in A6 ("a literal reading predicts H at OUT 1") and the QUESTION 1 framing, which
treated OUT as the named driver. (h) and (i) fold into the M4-out record.

### B1. Verdicts, cell by cell

| First reader (§) | Mine (Part A) | Ruling |
|---|---|---|
| §0 binary: 21,678 B, container hash `3fc6edbe…`, rebuild equal, log mtime = container mtime | A0 same | **AGREE**. |
| §0 Not checked: log timestamps carry no zone, so a 15:47 load could precede the bin's mtime | I did not raise it | **AGREE it was open, and it closes**: the log file's own mtime is 15:47:10.287 -0700 and its last timestamp is 15:47:10.284, so the log's clock is the container's local zone (-0700). The bin's mtime 12:52:40 -0700 precedes the load by 2 h 54 m. |
| §0 lines: 94 lines, 75 `Cog0`, RAW 36, `M4` 22 | A0: 75 `Cog0` = 2 INIT + 72 body + END_SESSION; 36 RAW | **AGREE** (their 22 `M4` lines = 2 + 3 + 3 + 12 + 1 + 1 equal the lines I tabulate in A7). |
| §0 non-result words 0 | A0 same, with a longer word list | **AGREE**. |
| §0 timing: 17 ms L25→L26 is the 36 runs | not used in Part A | **AGREE as plausibility only** (the stamps are host receipt times; all RAW lines print after the runs). Not a measurement of test time. |
| §0 **Carry-over "not a concern for any reading"** | A8: not excluded | **DISAGREE on strength.** Their argument (PINCLEAR, WRPIN 0 per cell, each cell writes its own mode and X, plain pads behave) does not reach smart-pin Y or Z; the Visit-2 observation they themselves cite in my format model is that Z can outlive WRPIN 0 and DIR 0 inside one load, and no cell writes Y. Plain-pad families are not evidence about smart state. The readings do not look order-driven (A8), but the sentence must read "not excluded; not seen". Non-blocking: reword, keep the caveat in each EF's *not tested* (arm order fixed, one load). |
| §2.1 gates | A2 | **AGREE** all four, with the same values (860/187, 864/194, 862/203). |
| §2.2 loading: U at both OUTs, P3 inside, 530 / 531 | A3 | **AGREE**. Their limit (totals only, no crossing-time statement) also matches mine. |
| §2.3 DOC | A3 | **AGREE**. |
| §2.4 ADC arms: C C C C, U U L L, attribution, TT01 L | A4 | **AGREE**. Their cross-check ranges (TT00 563-605 / 434-503, TT01 157-204; M4R 860-864, 187-203, 556-607, 444-495) equal mine. Their contrast sentence (TT00 pre-high pad stayed 1024 with the ADC converting, so the ADC load alone does not pull a high pad down) is sound; the further "the change comes with the TT setting" is fine as the reading of the raw rows and I accept it as stated. |
| §2.5 USB pair F F F F, FLOATS BOTH PINS | A5 | **AGREE**. |
| §2.6 `%11101` / `%11111` F F L L; TT-rule name not earned | A6 | **AGREE** on data. Their prediction line ("it does not [follow OUT], in any of the five modes read") is **AGREE**. |
| §3 Visit-2 defect gone on silicon | A1 | **AGREE**. |
| §6 EF-071 agreement; no supersession | not covered | **AGREE**. |
| §7 SD citation: program's "SD:4581-4583" is two lines off (D[15] is `:4583`, D[14] `:4585`, sniffer paragraph `:4579`) | A5 repeated the program's range | **AGREE, and correct my Part A.** `grep -n` on `silicon-doc-text.txt` gives `:4579`, `:4583`, `:4585`. The printed text is correct; only the cited range in the program header (S39-43, S154-163) and the printed ` against the IDLE state of SD:4581-4583` (S1153) is off. It is not a reading; it must not be copied into an EF or YAML citation. Cite `:4583-4585`. |

### B2. Proposed EFs

| Draft | Ruling | Reason |
|---|---|---|
| **(a)** ADC modes | **AGREE with the data, DISAGREE with two wordings, then accept.** (1) The heading says TT %00 "left P4's pad floating **with the ADC input's load on it**". That states the cause. The evidence is class and count equality with the normal-mode reference (inferred); the printed name itself says "attribution inferred; no hold claimed". Heading should read "…TT %00 left P4's pad floating, and a pad pre-charged low rose as it does with normal-mode `P_ADC_1X`…", with the inference kept to the *Verdicts* field as they already do. (2) §5 item 1: "configuring such a pin on a live bus with `P_OE` pulls the pad low" says *pulls* (drive/pull not separated) and *live bus* (nothing was attached; not tested). Say "the pad reads low". Everything else (coverage, controls, not-tested list, served wording) **AGREE**. |
| **(b)** USB pair | **AGREE**, with one wording change. Data, relation `silent`, coverage, the P6-route caveat and the SD:4579 note are all as mine. Served wording "the USB pins are not driven" claims more than 1024-of-1024 pre-charge-following shows: a weak drive or pull slower than the window is not excluded (their own coverage line says so). Use "neither pad was moved by a drive or pull within about 62 µs". Their "32 cells per pin" is per repeat and per pin (4 variants × 8 cells): correct. |
| **(c)** `%11101` / `%11111` | **AGREE** (data, `silent`, controls, not-tested). **DISAGREE with the relation note's second half** ("so a reader may expect OUT to drive the pad at TT %01 … OUT did not drive the pad"), per the ruling: the doc line names SMART as the driver, and the unmarked status of these modes (no `*`) is not a promise that OUT reaches the pad. Replace with: "SD:3804 names SMART/OUT; the document does not say what SMART outputs in reset; the pad read low at OUT 0 and OUT 1, consistent with it". The served candidate (§5 item 3, "a reader of the TT table may take OUT to drive these modes at TT %01") is **DISAGREE** as a *contradiction* framing; as a plain caution it survives: "in reset, with TT=%01, the pad read low whatever OUT was" is the measurement; nothing else is claimed. |
| **(d)** DOC conformance, standalone | **AGREE to fold, DISAGREE with folding it under (c) alone.** Per ruling 2 it folds into the M4-out record. The DOC cells are the in-run evidence that P3 reads a smart M = 0 pin's held level (D§V4.10 risk 1, review N7), which (b) uses for DM and (c) uses for every `%11101` / `%11111` reading. Put it in the shared **Controls** of the M4-out record, cited by (b) and (c) (and by (a) only for its P3 route, which it does not test for ADC bits; (a)'s own route proof is the M4R read-state gate). Keep its conformance verdict (satisfies SD:4660, :4714; TT %01 only) as a line in that Controls block. (h) folds as the premise reading of (a), as they have it: **AGREE**. |

Support rows: all drafts say "second reader pending". With this file, each of (a)(b)(c) and the folded (h)(i) is
`re-derived` (second reader), same figures. The Visit-2 reading of (h) and (i) adds a second load of the same DAT cells
on a different build (`65e67b23`), to be named in *Support*; it is not a repeat of the mode arms, which are new.

### B3. Scope caveats

AGREE with their common applicability (Rev C, bare, P3-P6, P4 under test, ~62 µs, DIR low only, build and hash, no VIO)
and with the *not tested* lists, **adding** to each of (a)(b)(c): "arm order fixed on one load; smart-pin Y / Z carry-over
between arms not excluded". Also add, as mine: **the TT %01 low in (a) and (c) is one of three explanations (drive, pull,
SMART output = 0) that the rig does not separate.** AGREE that no pin other than P4 (P5 only as DP) and no strength is claimed.

### B4. The first reader's two unexplained items

1. **USB pair floats at TT %01 while the ADC modes, `%11101`, `%11111`, `%11100` and `%11110` hold a level.** **AGREE
   it is unexplained, record and do not chase.** I add that the `*` marking of SD:3843 does not sort the modes into
   "held" and "floating" either: marked `%11100` and `%11110` hold (documented), marked `%11011` floats, unmarked
   ADC and RX modes hold low. So no explanation is available from the mode list.
2. **Pre-low totals 530 / 531 here, 528 / 529 in Visit 2; constant to ±1.** I confirm the count (script `cnt.py`:
   ADC arms 530 × 14, 531 × 4; M4R 530 × 3 at OUT 0, 531 × 3 at OUT 1). **I can offer an explanation the first reader
   did not use, as a hypothesis, not a finding.** The design (V4.9) says the condition word moved the release-to-first-read
   time from about 46 to about 84 clocks (38 clocks later). If the pad crosses P5's threshold at a fixed time after release
   (single monotone crossing, assumed; halves not printed), a read start 38 clocks later puts the crossing about 38 / 12 ≈
   3 reads earlier in the sequence, so about 3 more highs. Observed: +2 (528 / 529 → 530 / 531). Right sign, size within
   about one read. A pad charging deterministically from a fixed starting charge, read at a fixed 12-clock cadence, would also
   be constant to ±1. **Status: consistent with the design's own timing; not tested here.** If the arbiter wants the
   item closed rather than recorded, the closing test is a half-count print on the loading cells (design V4.5 declined to
   print halves), not a repeat. I would record it as "explained by timing, hypothesis" and not put it in an EF.

### B5. Items I would hold

- **Hold (a), (b), (c) text until the wording changes in B2 are made**; the data and verdicts need no change.
  None needs a re-run.
- **Hold the SD citation** in any EF or YAML: use `:4583-4585`, not the program's `:4581-4583`. The program's wording
  is not a reading and needs no re-run; it is a header and printed-string citation fix for the next edit of the file
  (which would change the binary: rebuild and re-hash if made before any further run).
- **Hold nothing on the data.**

### B6. Part B: not checked

- I did not re-run the first reader's `pm4_check.py`; I compared their stated values with my own script's output.
- The Visit-2 figures (528 / 529, half counts) are quoted from the Visit-2 documents, not re-derived.
- The timing hypothesis in B4.2 uses the design's 38-clock figure (D§V4.9) and was not measured.
