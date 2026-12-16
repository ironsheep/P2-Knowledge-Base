# BV-01 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `bench/logs/headless_261215-160218.log` (L = log file line), program
`tests/test-bv-01-getbrk-ct.spin2` (S = program line). Bare board, no wires, 2026-12-15, Rev C, N = 1 board.
Second reader: every verdict re-derived from the raw log lines with the program's own pre-registered rules
(header S:29-116, controls S:521-539, class and verdict S:541-606, engine S:626-691).

**Order kept.** The analysis folder held only the BV-15 files when I listed it at the start; no BV-01 analysis
existed to see, and I did not open `BV-01.md`, `BV-02.md` or `BV-02b.md`. I read `BV-15-second-read.md` as the
form only.

**Method.** The source was read first, then the log, then a script
(`/tmp/claude-1000/s/525132025012/scratchpad/s1/recompute-bv01-02-02b.py`, run as `python3 -I`) that parses the
raw record lines, recomputes the CT field from each printed `D`, applies K1..K5 and the class rule, and compares
with the printed verdict. Its BV-01 section printed 11 PASS and no DIFF. The only file written for this
reading, besides the script, is this one.

---

## 0. Log integrity

| Check | Result |
|---|---|
| Closing line (L103) | `--- end of report: 82 lines above ---`, whole, on one line |
| Report lines counted from the `=== BV-01` title (L21) to the line before L103 | L21..L102 = 82 lines, no gap, no foreign line between |
| N against count | 82 = 82: **matches** |
| Cross-check: `Cog0  ` lines in the whole log (`grep -c`) | 89 = 5 loader and boot lines (L13-15, L19-20) + 82 report + L103 + L104 (`=== END ===`) |
| Truncated lines | `grep -c -F "[CUT]"` = 0 |
| End marker | `=== END ===` L104, then the runner's shutdown lines (L105-L106); no hang |

LOG TAIL LOST does not apply. (The header's "about 90 report lines" was an estimate; the count is 82.)

---

## 1. Arm A, VO-J-089 (which GETBRK D bit is CT-passed-CT1, which CT-passed-CT3)

**Raw lines used:** L36-L85 (50 records: run r, phase p is L36 + 5(r-1) + p, p = BASE, CT1, CT3, CT2, ALL in
that order), L87-L88 (controls), L90-L101 (classes), L102 (verdict).

### Controls, from raw values (not from the label)

| Control | Required | Raw | Result |
|---|---|---|---|
| K1 POLL | each phase's POLLCT1/2/3 equal the armed set exactly | BASE 0/0/0, CT1 1/0/0, CT3 0/0/1, CT2 0/1/0, ALL 1/1/1 in all 10 runs (50 of 50 records) | held |
| K2 PRE | CT field %000 before the stimulus | `pre D=$0000_0000` in all 50 records | held |
| K3 BASE | %000 with nothing armed | `after D=$0000_0000` in all 10 BASE records | held |
| K4 CT2 | %010 with CT2 alone | `after D=$0000_0004` in all 10 runs | held |
| K5 ALL | %111 | `after D=$0000_000E` in all 10 runs | held |

L88 prints `failed controls: 0`: reproduced.

### The reading

Plain bit numbers of the printed `after D`, identical in all 10 runs:

| Phase | after D | bits set |
|---|---|---|
| CT1 alone | $0000_0002 | D[01] |
| CT3 alone | $0000_0008 | D[03] |
| CT2 alone | $0000_0004 | D[02] |
| ALL three | $0000_000E | D[01], D[02], D[03] |
| BASE | $0000_0000 | none |

The program's field `(D >> 1) & %111` printed as D[03] D[02] D[01] equals the printed binary in all 100 prints
(the script checks each). CT1 alone reads %001, CT3 alone reads %100 in every run: class EVENT 10 of 10,
LAYOUT 0, NEITHER 0 (L91-L101). The class rule S:553-558 and the verdict rule S:600-605 give
**READING-EVENT-NUMBERS** (CT-passed-CT1 at D[01], CT-passed-CT3 at D[03]). **Reproduced** (L102).

No bit of D outside 3..1 is set in any of the 100 printed D values (the whole 32-bit D is printed), and the
printed second read equals the first read in all 50 GETBRK records (S:115-116: printed only, gates nothing).

### Could the verdict be reached for another reason the controls do not exclude

- **Stale or untouched register.** The engine's `d1_` starts as a DAT long of 0 (S:682), so a GETBRK that did not
  run would read 0. Four of the five phases read non-zero, different per phase, and the values track the armed
  set; a stale 0 can only explain BASE, which is the expected value there.
- **Sentinel read as data.** No sentinel value is used; 0 is both "untouched" and "no flag" for BASE only, as
  above.
- **The GETBRK pass armed a different timer than the POLL pass.** The two passes are separate cog starts running
  the same engine code with the same `mask_` (S:627-628, 646-655); the POLL pass shows what that mask armed
  (K1, 50 of 50), the GETBRK pass is not itself polled (the header says why, S:77). The mask lookup order
  (`phase_mask`, S:415) matches the name order (`phase_name`, S:396) and the printed row names (L37-L39), so the
  CT3 row is the CT3-armed phase, and the POLL pass of that row reads POLLCT3 = 1 alone (L38).
- **Phase order.** Run order is BASE, CT1, CT3, CT2, ALL every run; a carry-over between phases is excluded
  because each phase is a fresh COGINIT and K2 shows `pre` = 0 every time (CLEAR step S:630-643).
- **K4 as the proof that the readout moves a known bit.** CT2 alone reads D[02] in all 10 runs, the bit both
  readings share. K3 and K5 together show D[01], D[02] and D[03] each reading 0 and 1.
- **Repeats.** Ten identical runs show stability under one condition; they add no input coverage and cannot
  remove a shared interpretation error (§1.5.5). What is tested: a fresh cog, `GETBRK D WC` only (not WZ or
  WCZ), CT1..CT3 targets 1,000 clocks ahead, read 3,000 clocks later, 200 MHz. Not tested: another target
  distance, a cog that has already run, the SE and INT bits, other GETBRK forms.

Verdict: **READING-EVENT-NUMBERS**, printed verdict reproduced. VOID: no.

---

## 2. Summary table

| Arm | My verdict | Printed verdict reproduced | VOID |
|---|---|---|---|
| Log integrity (N, END, no cut) | intact | yes | no |
| K1 POLL | held (50 of 50) | yes | no |
| K2 PRE | held (50 of 50) | yes | no |
| K3 BASE | held (10 of 10) | yes | no |
| K4 CT2 | held (10 of 10) | yes | no |
| K5 ALL | held (10 of 10) | yes | no |
| A, VO-J-089 | READING-EVENT-NUMBERS (CT1 at D[01], CT3 at D[03]); 10 of 10 EVENT | yes | no |

**VOID list:** none.

**Points where I could not reproduce a printed value:** none. Every printed binary field, class and the verdict
recompute from the printed D values.

## 3. NOT CHECKED

- A recompile and the built binary's hash (no hash in the log).
- That the log came from the intended build and load (operator statement, not in the log).
- The Silicon Doc line numbers the program cites (silicon-doc-text.txt:2037-2046, 2568-2583); the verdict does
  not depend on them.
- Other cogs and other cog numbers: the engine ran in whichever cog COGINIT gave; the cog number is not printed.
