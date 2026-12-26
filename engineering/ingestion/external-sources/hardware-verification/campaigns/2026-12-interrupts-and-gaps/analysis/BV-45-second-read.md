# BV-45 second read (AUTHORITATIVE-SOURCES §1.5.3)

Log `../2026-12-from-chip-bench/bench/logs/headless_261226-112804.log` (L = log file line), program
`tests/test-bv-45-math.spin2` (S = program line). Rows VO-J-227, VO-J-228, VO-J-231. One board, 200 MHz, bare, 2026-12-26.
Second reader.

**Order kept.** This reading was written before any first reading of BV-45 was seen; no other file in `analysis/` was opened.
**Method.** `/tmp/claude-1000/s/073422578145/scratchpad/bv45_second.py` and `bv45_extra.py`, both run on the log with my own
arithmetic: exact fractions for the floats, `zlib` and my own bitwise code for the CRCs, 50-digit decimals for the CORDIC. The design
record's host script was read, not run. L1-L276 and L1050-L1064 were read by eye, as were all fourteen `$8000_0000` lines; the other
raw lines were read in full by the scripts.

## 0. Log integrity and build
- Closing line: 1,037 lines above (L1058). Counted from `=== BV-45` (L21) to L1057: 1,037, contiguous. `=== END ===` at L1059.
- 419 `ROT` and 419 `VEC` lines, all well formed; every printed sum agrees with its values.
- Source SHA-256 `e57e1b4e…7f9991a` and `.bin` SHA-256 `1acca6c5…ffe3fd37d` are the reviewed build (rig review, round 2). The runner's
  `build/` copy has the same hash. Compiler `pnut-ts` v1.55.13 (`bench/run-summary.md`).
- No FAILED, NO VERDICT, INCONCLUSIVE, PASS 2 DIFFERS or "runs differ" line. All 17 leg and control lines say held.

## 1. VO-J-227, floats past the largest float

**Legs** (L33, L34, L148). + leg `FSQRT(-1.0)` = `$FFFF_FFFF`, `NAN()` TRUE, both passes. − leg 1.5 `*.` 2.0 = `$4040_0000`, `NAN()`
FALSE, both passes.

**Recomputed.** For all 112 cases (L35-L146) the class, the zone and the IEEE-754 column agree with mine. No sign is lost past the top.

| Kind | Cases past the top | INFINITY, `NAN()` FALSE | NAN, `NAN()` TRUE | LARGEST | OTHER | Verdict line |
|---|---|---|---|---|---|---|
| `*.` | 22 | 8 | 14 | 0 | 0 | L149 |
| `+.` | 10 | 6 | 4 | 0 | 0 | L150 |
| `-.` | 6 | 4 | 2 | 0 | 0 | L151 |
| `/.` | 12 | 6 | 6 | 0 | 0 | L152 |
| unary `-.` | 4 | 2 | 2 | 0 | 0 | L153 |
| `FLOAT()` products | 14 | 4 | 10 | 0 | 0 | L154 |
| all | 68 | 30 | 38 | 0 | 0 | |
| `/.` by 0.0 or -0.0 | 8 | 0 | 8, all `$FFFF_FFFF` | 0 | 0 | L155 |

**Matched outcomes: INFINITY in 30 cases, NAN in 38; NAN in all 8 with divisor zero.** So yes, an overflow can come out as Infinity,
and `NAN()` is FALSE for it. It is also FALSE for the constants `$7F80_0000` and `$FF80_0000` (L147).

**Which overflow gives which.** The rule was in the design record before the run, and its counts are printed at L30. All 68 cases fit it:

| Exact value of the last operation | Result | Example |
|---|---|---|
| rounds to 2^128 | Infinity, sign kept | MAX `+.` half a step: `$7F80_0000` (L71) |
| above that and below 2^129 | exponent 255 with the value's own fraction, a NaN | 1.125 × 2^128: `$7F90_0000` (L51) |
| 2^129 and above | `$7FFF_FFFF` or `$FFFF_FFFF`, a NaN | 2^200: `$7FFF_FFFF` (L59) |

For 3^81 the rule must be applied to the running product: `$7EDE_65EB` × 3 gives `$7FA6_CC70`, as read (L133); the exact 3^81 would give
`$7FA6_CC6B`.

**Scope.** Firm: the values listed, both signs, two passes, with the interpreter `pnut-ts` v1.55.13 puts in. 30 of 68 is a property of the
chosen rows, not a rate. Not tested: another interpreter version; the pre-compiled float constants of the compiler; an Infinity or a NaN given
as an operand on purpose; float functions other than `FSQRT(-1.0)`; the comparison operators. This reads the interpreter, not the silicon.

## 2. VO-J-228, `GETCRC`

**Legs.** + leg: the bitwise code gives `$CBF4_3926`, `$4B37`, `$29B1` (L168, L169). − leg: the bytes in the wrong bit order give
`$1898_913F` (L170, L171). The row's own − leg, `GETCRC` on the bytes not reversed, also reads `$1898_913F`, which is not `$CBF4_3926`.

**Recomputed.** All six values at each Count 0 to 9 (L159-L168) equal mine, 10 of 10 lines.

| Case | Read | Matched outcome | Line |
|---|---|---|---|
| CRC-32, the served example | `$CBF4_3926` | MATCHES | L172 |
| CRC-16/MODBUS, reversed bytes, `$A001` | `$4B37` | MATCHES | L173 |
| CRC-16/CCITT-FALSE, `$8408`, `REV 15` | `$29B1` | MATCHES | L174 |
| `GETCRC` alone, Count 0, three polynomials | `$FFFF_FFFF`, `$FFFF`, `$FFFF` | MATCHES, three times | L175-L177 |

**Scope.** Firm: these three forms on "123456789" and its first 0 to 8 bytes, two passes. Not tested: any byte with bit 6 or 7 set (all nine
are `$31` to `$39`), so the recipe is not shown for all byte values; more than 9 bytes; other polynomials; a polynomial width other than 16
and 32; the served "verify a packet" example (`getcrc.yaml:31-36`).

## 3. VO-J-231, `QROTATE` and `QVECTOR` on long vectors

**Legs and controls.** All held for both commands.
- Runs in cog 1 and cog 2 differ at 0 of 6,707 and 0 of 426 points; empty reads 0 (L182, L202).
- EF-185's twenty results are exact (L183, L203).
- Wrong entries are seen: distance 0 to -1000, wrong results 0 to 64, 64, 16, 1 (L187, L189, L207, L209).
- 26 made-up results and 419 vectors (L179, L180).
- I recomputed both argument hashes from the printed vectors (`$AE8E_8860`, `$59F2_C9A6`), the table (148 of 148) and its hash `$FAE3_037E`.

**Recomputed.** Each class letter of the raw lines (13,408 for `QROTATE`, 838 for `QVECTOR`) agrees with mine, 0 differences.

| Command, vectors | Matched outcome | Exact value fits | Does not fit | Lines |
|---|---|---|---|---|
| `QROTATE`, 412 with no `$8000_0000` | **RIGHT-TO `$7FFF_FFFF`, then WRAPS, first at `$8000_0000`** | RIGHT 12,120 | WRAPS 1,064 | L192-L194 |
| `QROTATE`, 4 with x = `$8000_0000` | RIGHT-TO none, then SEVERAL (ZERO and OTHER) | RIGHT 16, ZERO 42, OTHER 36 | ZERO 22, OTHER 12 | L195-L197 |
| `QROTATE`, 3 with y = `$8000_0000` | RIGHT-TO none, then SEVERAL (ZERO and OTHER) | RIGHT 12, ZERO 30, OTHER 36 | ZERO 6, OTHER 12 | L198-L200 |
| `QVECTOR`, 412 with no `$8000_0000` | **RIGHT-TO `$B504_F333`, the longest run** | RIGHT 824 | none | L212, L213 |
| `QVECTOR`, 4 with x = `$8000_0000` | RIGHT-TO none, then SEVERAL | ZERO 4, OTHER 4 | none | L214, L215 |
| `QVECTOR`, 3 with y = `$8000_0000` | RIGHT-TO none, then SEVERAL | ZERO 3, OTHER 3 | none | L216, L217 |

CROSSED, CLAMPS and AT-LIMIT are 0 everywhere.

### 3a. The two readings of the limit
The design record allows two readings of one and the same chip, set by what the results of exact size 2^31 return. If all 24 at length
`$8000_0000` came back `$7FFF_FFFF`, the line would read RIGHT-TO `$8000_0000`, first at `$8000_0040`, AT-LIMIT 24. **They did not:** all 24
came back `$8000_0000` (L428-L441), and so did the 16 of size 2^31 at length `$8A8B_D3DF`. AT-LIMIT is 0, so the first reading applies.

Firm, whichever reading is used:
1. **The limit is on each result, not on the vector's length.** Each of the 12,120 results whose exact value fits a signed long is right, 5,464
   of them at lengths from `$8000_0000` to `$B504_F333`. The corner X = Y = `$7FFF_FFFF` rotated by 0 gives `$7FFF_FFFE`, `$7FFF_FFFF` (L634).
2. **Each of the 1,064 results that do not fit is the exact value modulo 2^32,** to within 0.94 LSB. The sign is flipped. The corner rotated by 45
   degrees gives X 0, Y `$B504_F332`, which is +3,037,000,498 read as a negative number (L634).
3. At length `$8000_0040`, where a small error cannot matter, 48 of 48 such results wrap (L442-L453).

Not firm: "first at `$8000_0000`" as an exact step. The exact values there are 2^31 + 0.02 and 2^31 + 0.05, so an error of about 1 LSB
decides it. EF-418's errors, and this run's, are that large. On other points a result of size 2^31 could come back `$7FFF_FFFF`.

"RIGHT-TO `$7FFF_FFFF`" must not be quoted alone. It means that below 2^31 every rotation fits; it does not mean that longer vectors fail.

### 3b. A component of `$8000_0000`
The verdict is SEVERAL, not ZERO. The design record's table predicted ZERO for x = `$8000_0000`; that prediction failed for the two vectors
whose y is not 0 or `$8000_0000`. Raw values:

| x, y | `QVECTOR` length, angle | Line | `QROTATE` by 0 | Line |
|---|---|---|---|---|
| `$8000_0000`, 0 | 0, 0 | L853 | 0, 0 | L434 |
| 0, `$8000_0000` | 0, 0 | L857 | 0, 0 | L438 |
| `$8000_0000`, `$3504_F334` | `$3504_F334`, `$4000_0000` | L1019 | 0, `$3504_F334` | L600 |
| `$8000_0000`, `$CAFB_0CCC` | `$3504_F334`, `$C000_0000` | L1020 | 0, `$CAFB_0CCC` | L601 |
| `$CAFB_0CCC`, `$8000_0000` | `$3504_F334`, `$8000_0000` | L1022 | `$CAFB_0CCC`, 0 | L603 |
| `$3504_F334`, `$8000_0000` | `$3504_F334`, 0 | L1023 | `$3504_F334`, 0 | L604 |
| `$8000_0000`, `$8000_0000` | 0, 0 | L1057 | 0, 0 | L638 |

**Observation, not a registered outcome:** every one of these results is what the command gives if the component `$8000_0000` is taken as 0. That
holds for 7 of 7 `QVECTOR` pairs exactly and for 224 of 224 `QROTATE` results within 0.39 LSB. The 28 letters R in these lines are results
whose exact value is 0 anyway. It rests on seven vectors, and the other component took only the values 0, ±`$3504_F334` and `$8000_0000`.

**How near.** Vectors with a component of −`$7FFF_FFFF`, −`$7FFF_FFFE`, −`$7FFF_FFF0` and −`$7FFF_FF00` (9 of each, 5 as x and 5 as y) are right
wherever the exact value fits. No effect was seen one step from `$8000_0000`.

### 3c. Accuracy, printed only
Against each point's own exact value: `QROTATE` −1.04 (L575) to +1.12 LSB (L605); `QVECTOR` length −0.94 (L1041) to +0.23, angle −1.13
(L849) to +0.13. Lengths and angles lean low, means −0.22 and −0.26.

### 3d. Scope
Firm: 37 lengths from `$7000_0000` to the corner, 16 directions 22.5 degrees apart, 16 rotation angles, one command in the solver at a time, cog
execution, cogs 1 and 2. Above `$8A8B_D3DF` only the four diagonals fit. Not tested: other directions and angles; overlapped commands; hub
execution; other clocks; whether any flag marks a wrapped result (none was read). "Both runs equal" rests on the program's comparison, because
only run 1 is printed.

## 4. Against the ledger and the served pages
- **EF-418:** no contradiction. Its cases with x = `$8000_0000` had y = 0 or `$8000_0000` and gave 0, 0; so do the same cases here. Its length
  error of 0.64 is exceeded: 36 of 412 lengths are past 0.64, up to 0.94. EF-418 calls its figures the largest seen, not bounds.
- **BV-33's corner cases** (`headless_261222-155951.log` L35, L38, L80) have the same values here.
- **EF-185, EF-117, EF-119:** agree. EF-119's bit order is the one `GETCRC` shows.
- **No entry on floats or on `GETCRC`** was found in this ledger by a search for those terms, so there is nothing to contradict.
- `nan.yaml:41`, `floating_point.yaml:103` and `:105`, `getcrc.yaml:22-29`, `:38`, `:41`, `:42`: supported within the scopes above.
- `cordic.yaml:88`, `:97`, `:207` are true but incomplete: Y = `$8000_0000` fails as well; the results are not always 0 and can look
  plausible; and nothing there says that a `QROTATE` result past the signed range wraps.

## 5. Anomalies, all small
1. The design record's prediction ZERO for x = `$8000_0000`, and the program header's "both results 0 at x = 8000_0000 hex" (S:22), are wider
   than EF-418. See 3b.
2. Four in-range products differ from IEEE-754 rounded at each step: 3^80 reads `$7EDE_65EB` against `$7EDE_65E2` (L131, L132), 10^38 reads
   `$7E96_769C` against `$7E96_769A` (L135, L136). Against the exact powers they are 7.1 and 2.7 units in the last place high. Both values
   were predicted before the run (L30).
3. An Infinity does not last, by inference: in 2^129 built from factors, the product before the last factor is the one row 46 reads as Infinity
   (L127), and times 2.0 it reads `$7FFF_FFFF`, a NaN (L129). IEEE-754 keeps Infinity. The intermediate value was not printed.
4. Overflow at or above 2^129 gives `$7FFF_FFFF` when positive, not the `$FFFF_FFFF` of divide by zero. Code that compares with
   `$FFFF_FFFF` instead of calling `NAN()` would miss it.
5. The board's flash program ran for a moment before the download (L14, L15), as in this campaign's other runs. It has no bearing here.

## 6. Summary
| Row | My verdict | Printed reproduced | VOID |
|---|---|---|---|
| VO-J-227 | past the top INFINITY 30, NAN 38 of 68; divisor zero NAN 8 of 8; `NAN()` FALSE for every INFINITY | yes | no |
| VO-J-228 | MATCHES, six of six | yes | no |
| VO-J-231 `QROTATE` | RIGHT-TO `$7FFF_FFFF`, then WRAPS; x or y = `$8000_0000`: SEVERAL | yes | no |
| VO-J-231 `QVECTOR` | RIGHT-TO `$B504_F333`, the longest run; x or y = `$8000_0000`: SEVERAL | yes | no |

## 7. NOT CHECKED
A recompile (hashes compared instead). Run 2's and pass 2's raw values, which are not printed because they did not differ. The Spin2 v55
interpreter listing behind the float rule: only the design record's account of it was read. A second board.
