# Compile record — engineering/ingestion/sources/spin2-v55/assets/code-20260610

**Run date:** 2026-11-27 · **Compiler:** PNut-TS: v1.55.12 · **Tool:** `engineering/tools/validation/compile-source-examples.py`

Every file is copied into a temporary directory and compiled there; nothing is written into the source folder. `-d` is added for any file that contains `debug(`.

## Summary (counts of the rows below)

| Class | Files |
|---|---:|
| compiles | 29 |
| needs harness | 7 |
| fragment | 133 |
| defect | 0 |
| **rows** | **169** |

Files compiled with `-d`: 21.

## Controls

- **(a) real example holding `debug()`:** `ex-126.spin2` — row below shows `-d: yes`, class `compiles`. HELD
- **(b) synthetic broken copy** of `ex-126.spin2` (an unclosed parenthesis appended, made in the temporary directory; synthetic because no real block of this source is known not to compile): class `defect`, `-d` added, message: broken-ex-126.spin2:36:error:Expected an instruction or variable. HELD

## How a file is classed

- **compiles** — pnut-ts exits 0 as the file stands.
- **needs harness** — fails as it stands and compiles with one of the harnesses listed below, or (judged) is a program that needs files or objects the document does not carry.
- **fragment** — fails and does not begin with a block keyword (CON VAR OBJ DAT PUB PRI), or begins with one but the compiler names a symbol or object the text does not declare. A fragment is classed, never counted as a failure.
- **defect** — begins with a block keyword and the compiler rejects it with no missing declaration named. A candidate only: filed as an erratum when our own compile proves it.
- Harnesses tried, in order, on a file that fails as it stands: a `PUB main()` appended; a `{Spin2_v55}` directive before it; both; the text inside `PUB main()`; the text after a `CON` line; and, for a block holding several programs, each part alone.

## Judgements applied to non-compiling files

Read from `engineering/ingestion/sources/spin2-v55/spin2-v55-compile-judgements-2026-11-27.tsv` (`--judgements`). The rule above reads the compiler's message and the first line; it cannot read what the text is. Where the content was read, the class below overrides the rule class, and the row says so. A file that compiles as it stands is never overridden. A harness that compiles text which is not code (bare names read as enumerated constants) is overridden, and the reading says so.

| Files | Class | Reading |
|---|---|---|
| ex-014,ex-015,ex-016,ex-017 | fragment | a column of bare names (operators, methods, constants); the appended-method harness only reads them as enumerated constants, which says nothing about the content |
| ex-001,ex-003 | fragment | pointer / child-object structure declaration forms naming types that are not declared in the text (`structname`, `Object.StructA`); the compiler also needs {Spin2_v45} |
| ex-012,ex-013 | fragment | structure declaration plus bare member-access lines (`vMulti.A, vMulti.B`) that are not statements; illustrates use, not a program; the compiler also needs {Spin2_v45} |
| ex-023 | fragment | structure declarations of which the last names a child object's structure that is not declared; with {Spin2_v55} and a method added, the first nine declarations compile (checked at scratchpad level) |
| ex-002,ex-025 | fragment | pointer-variable forms with the placeholder name `ptrvar`; syntax notation, not a program |
| ex-004,ex-007,ex-053 | fragment | code with prose lines between it ("This code...", "Generates...", "...where...") in the same monospace block; the prose is in the block, so the block is not code |
| ex-006 | fragment | a table of escape sequences (`\a = 7, alarm bell`, `\x01 to \xFF = $01 to $FF`); not code |
| ex-008 | fragment | syntax pattern with a placeholder (`PUB/PRI...`) |
| ex-009,ex-010,ex-011,ex-044,ex-045,ex-046,ex-047,ex-057,ex-058,ex-068,ex-072 | fragment | syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| ex-020 | needs harness | a complete program that needs the child object `VGA_640x480_text_80x40.spin2` and the text file it includes, which are not in the document; the compiler stops at the object and what follows it is not checked |
| ex-024 | needs harness | OBJ declarations naming child objects (`VGA_Driver`, `USB_Mouse`, `PWM_Driver`, `VocalSynth`) that are not in the document |
| ex-026 | fragment | VAR declarations naming structure types (`StructTypeA`, `StructTypeB`, `StructTypeC`) that are not declared in the text |
| ex-027 | fragment | the file merges the four monospace columns of one table (method headings, 0..3 indexes, sizes in longs); not code |
| ex-028 | needs harness | a DAT listing that includes a file named `Filename`, which does not exist; the compiler stops at `FILE "Filename"` and what follows it is not checked |
| ex-030 | fragment | a seven-line cog program (compiles alone, checked at scratchpad level) followed by alternative ORG / ORGF / FIT / RES forms listed one after another; run in sequence the origin passes the ORGF target, so the listing does not assemble as one program and was not meant to |
| ex-031 | fragment | a six-line hub-exec program (compiles alone, checked at scratchpad level) followed by alternative ORGH / FIT forms listed one after another; run in sequence the address passes the FIT limit |
| ex-032,ex-033 | fragment | prose sentences and two ORGH lines in one monospace block |
| ex-034,ex-035,ex-036,ex-052,ex-054,ex-055,ex-061,ex-062 | fragment | statements or a CASE excerpt that need an enclosing method and declared variables; comment-form and statement illustrations |
| ex-037..ex-043 | fragment | value listings (number forms, float forms, register addresses, register names); not code |
| ex-048,ex-049,ex-050,ex-051 | fragment | table cells showing notation (`.[BitfieldCon]`, `13..9`, `:=`, `symbol = x`); not code |
| ex-056 | fragment | three PRI methods that reference `ErrorCode`, which is not declared, and no PUB; an ABORT illustration excerpted from a larger program |
| ex-071 | fragment | the file merges the columns of a table of register and hub-variable forms with their bit encodings; not code |
| ex-073..ex-116 | fragment | three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| ex-117 | fragment | LONG member listing with comments and no VAR / DAT header; the layout of a mouse record, not a program |
| ex-119,ex-121 | fragment | a DEBUG terminal transcript (`Cog0  INIT ...`, `Cog0  i = 1`), program output, not code |
| ex-135 | needs harness | two programs in one block: the second compiles alone; the first needs the five .bmp files its DAT includes, which are not in the document (the compiler stops at the first, `bird_lut1.bmp`; what follows is not checked) |
| ex-138..ex-151 | fragment | tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| ex-152..ex-163 | fragment | command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| ex-164 | fragment | a Windows batch script (`@echo off`, `pnut_v48 %1`); not Spin2 |
| ex-165,ex-166,ex-169 | fragment | the file merges table cells holding clock-mode bit values (`10_11`, `1x_11`, `01_11`) with CON clock settings; not a program |
| ex-167,ex-168 | fragment | PASM instruction lines with no DAT / ORG header, using `clkmode_` and `x` that the text does not declare |

Files overridden: 137.

## DOCX block reconciliation

Blocks re-derived from `word/document.xml` of `Parallax Spin2 Documentation v55.docx`: every `w:p` of the body and of table cells, monospace test of `docx_walk.is_monospace`, a block being consecutive monospace paragraphs in one container.

- monospace blocks (any length): 987
- blocks of 3 or more paragraphs with text: 197 (of them hosted in a table cell: 177)
- files in the folder: 169
- block matched to a file, identical: 142; differs from its file: 16; no file: 39; files with no block: 11

### Findings

- block 1 (table 1 r32 c3 p14, 7 lines, first line `structure~			'fill structure with $00's`): **no file**
- block 3 (table 1 r32 c3 p35, 7 lines, first line `ptrvar		'read/modify/write the pointed-to variable`): **differs (similarity 0.92)** — ex-002.spin2 (block 7 lines, file 6 lines; first difference at line 7: block `All [++]/[--] operations on pointers wil`, file `(ends)`)
- block 4 (table 1 r34 c3 p10, 3 lines, first line `All tasks must periodically execute TASKNEXT() to maintain m`): **no file**
- block 5 (table 1 r34 c3 p17, 4 lines, first line `Top-level returns from methods and tasks effectively execute`): **no file**
- block 6 (table 1 r34 c3 p25, 6 lines, first line `TASKCONT(task)`): **no file**
- block 7 (table 1 r34 c3 p37, 4 lines, first line `PNut_v47 filename -c		- compile source file`): **no file**
- block 9 (table 1 r37 c3 p34, 11 lines, first line `New @\"string\n" works like @"string", but allows escape-cha`): **differs (similarity 0.84)** — ex-006.spin2 (block 11 lines, file 8 lines; first difference at line 1: block `New @\"string\n" works like @"string", b`, file `\a = 7, alarm bell`)
- block 13 (table 1 r38 c3 p5, 5 lines, first line `CON STRUCT sABC(Method, Time)`): **differs (similarity 0.75)** — ex-008.spin2 (block 5 lines, file 3 lines; first difference at line 4: block ``, file `(ends)`)
- block 17 (table 1 r39 c3 p36, 4 lines, first line `text_color {back_color}`): **no file**
- block 18 (table 1 r40 c3 p3, 3 lines, first line `OFFSETOF(structure.member)   'returns offset of member withi`): **no file**
- block 21 (table 1 r42 c3 p2, 2 lines, first line `i.[3..0]~                 'takes one less bytecode than it d`): **no file**
- block 29 (body paragraph 85, 4 lines, first line `structvar{[index]}{.substructure_name{[index]}...}{.byte_wor`): **no file**
- block 34 (body paragraph 141, 10 lines, first line `ptrvar             'read/modify/write the pointed-to-variabl`): **no file**
- block 58 (table 22 r9 c1 p1, 5 lines, first line `.[31..20]`): **no file**
- block 60 (table 23 r7 c1 p1, 5 lines, first line `PINLOW(49..40)`): **no file**
- block 64 (table 25 r91 c1 p1, 2 lines, first line `FLOAT()`): **no file**
- block 65 (table 25 r92 c1 p1, 2 lines, first line `ROUND()`): **no file**
- block 66 (table 25 r93 c1 p1, 2 lines, first line `TRUNC()`): **no file**
- block 78 (body paragraph 515, 6 lines, first line `IF / IFNOT <condition>			- Initial IF or IFNOT`): **no file**
- block 79 (body paragraph 528, 9 lines, first line `CASE target					- CASE with target value`): **no file**
- block 80 (body paragraph 548, 28 lines, first line `REPEAT						- Repeat forever (useful for putting at end of p`): **no file**
- block 81 (body paragraph 580, 8 lines, first line `REPEAT`): **no file**
- block 101 (table 46 r9 c3 p1, 3 lines, first line `0`): **no file**
- block 109 (table 46 r18 c3 p1, 3 lines, first line `-2_147_483_648`): **no file**
- block 117 (table 46 r27 c3 p1, 3 lines, first line `$0000_0000`): **no file**
- block 125 (table 46 r36 c3 p1, 3 lines, first line `-$8000_0000`): **no file**
- block 133 (table 46 r45 c3 p1, 3 lines, first line `%00000000_00000000_00000000_00000000`): **no file**
- block 142 (table 48 r19 c1 p1, 5 lines, first line `DEBUG_MASK`): **no file**
- block 154 (table 73 (nested) r1 c1 p1, 7 lines, first line `CON _clkfreq = 10_000_000     'Normal mode`): **no file**
- block 155 (table 74 (nested) r1 c1 p1, 7 lines, first line `CON _clkfreq = 10_000_000     'LOGSCALE mode magnifies low-l`): **differs (similarity 0.61)** — ex-129.spin2 (block 7 lines, file 16 lines; first difference at line 1: block `CON _clkfreq = 10_000_000     'LOGSCALE `, file `CON _clkfreq = 10_000_000     'Normal mo`)
- block 161 (table 92 r1 c1 p1, 37 lines, first line `CON _clkfreq = 100_000_000`): **differs (similarity 0.76)** — ex-135.spin2 (block 37 lines, file 60 lines; first difference at line 38: block `(ends)`, file ``)
- block 162 (table 93 r1 c1 p1, 20 lines, first line `CON _clkfreq = 100_000_000`): **no file**
- block 165 (table 99 r2 c1 p1, 5 lines, first line `A Input Polarity`): **no file**
- block 166 (table 99 r5 c1 p1, 5 lines, first line `A Input Selection`): **no file**
- block 167 (table 99 r14 c1 p1, 5 lines, first line `B Input Polarity`): **no file**
- block 168 (table 99 r17 c1 p1, 5 lines, first line `B Input Selection`): **no file**
- block 169 (table 99 r26 c1 p1, 5 lines, first line `A, B Input Logic`): **no file**
- block 170 (table 99 r36 c1 p1, 5 lines, first line `Logic/Schmitt/Comparator Input Modes`): **no file**
- block 171 (table 99 r46 c1 p1, 5 lines, first line `ADC Input Modes`): **no file**
- block 172 (table 99 r67 c1 p1, 3 lines, first line `%xxxx_xxxx_xxx_xxxxSLLLLLLLL_xx_xxxxx_x`): **no file**
- block 175 (table 99 r109 c2 p1, 4 lines, first line `(pick one)`): **no file**
- block 176 (table 100 r2 c1 p1, 184 lines, first line `Immediate → LUT → Pins / DACs`): **no file**
- block 177 (table 100 r67 c1 p1, 60 lines, first line `DAC Channel Outputs`): **differs (similarity 0.72)** — ex-148.spin2 (block 60 lines, file 34 lines; first difference at line 1: block `DAC Channel Outputs`, file `%xxxx_DDDD_xxxx_xxxx << 16`)
- block 178 (table 107 r2 c1 p1, 1 lines, first line `pnut`): **no file**
- block 179 (table 107 r2 c8 p1, 2 lines, first line `okay`): **no file**
- block 181 (table 107 r4 c8 p1, 6 lines, first line `okay`): **differs (similarity 0.80)** — ex-153.spin2 (block 6 lines, file 4 lines; first difference at line 1: block `okay`, file `pnut filename -cd`)
- block 182 (table 107 r5 c8 p1, 6 lines, first line `okay`): **differs (similarity 0.80)** — ex-154.spin2 (block 6 lines, file 4 lines; first difference at line 1: block `okay`, file `pnut filename -cf`)
- block 183 (table 107 r6 c8 p1, 6 lines, first line `okay`): **differs (similarity 0.80)** — ex-155.spin2 (block 6 lines, file 4 lines; first difference at line 1: block `okay`, file `pnut filename -cb`)
- block 184 (table 107 r7 c8 p1, 6 lines, first line `okay`): **differs (similarity 0.80)** — ex-156.spin2 (block 6 lines, file 4 lines; first difference at line 1: block `okay`, file `pnut filename -ci`)
- block 185 (table 107 r8 c8 p1, 7 lines, first line `okay`): **differs (similarity 0.83)** — ex-157.spin2 (block 7 lines, file 5 lines; first difference at line 1: block `okay`, file `pnut filename -r`)
- block 186 (table 107 r9 c8 p2, 8 lines, first line `<filename_path>:<line_number>:error:<error_message>`): **differs (similarity 0.93)** — ex-158.spin2 (block 8 lines, file 7 lines; first difference at line 1: block `<filename_path>:<line_number>:error:<err`, file `serial_error`)
- block 187 (table 107 r10 c8 p1, 8 lines, first line `okay`): **differs (similarity 0.86)** — ex-159.spin2 (block 8 lines, file 6 lines; first difference at line 1: block `okay`, file `serial_error`)
- block 188 (table 107 r11 c8 p1, 9 lines, first line `okay`): **differs (similarity 0.88)** — ex-160.spin2 (block 9 lines, file 7 lines; first difference at line 1: block `okay`, file `serial_error`)
- block 189 (table 107 r12 c8 p1, 8 lines, first line `okay`): **differs (similarity 0.86)** — ex-161.spin2 (block 8 lines, file 6 lines; first difference at line 1: block `okay`, file `serial_error`)
- block 195 (table 110 r2 c2 p6, 6 lines, first line `	HUBSET  ##clkmode_ & !3    'start crystal/PLL, stay in RCFA`): **differs (similarity 0.67)** — ex-167.spin2 (block 6 lines, file 3 lines; first difference at line 4: block ``, file `(ends)`)
- file `ex-140.spin2`: **no block** of 3 or more lines in the DOCX is identical to it
- file `ex-141.spin2`: **no block** of 3 or more lines in the DOCX is identical to it
- file `ex-142.spin2`: **no block** of 3 or more lines in the DOCX is identical to it
- file `ex-143.spin2`: **no block** of 3 or more lines in the DOCX is identical to it
- file `ex-144.spin2`: **no block** of 3 or more lines in the DOCX is identical to it
- file `ex-145.spin2`: **no block** of 3 or more lines in the DOCX is identical to it
- file `ex-146.spin2`: **no block** of 3 or more lines in the DOCX is identical to it
- file `ex-147.spin2`: **no block** of 3 or more lines in the DOCX is identical to it
- file `ex-149.spin2`: **no block** of 3 or more lines in the DOCX is identical to it
- file `ex-150.spin2`: **no block** of 3 or more lines in the DOCX is identical to it
- file `ex-151.spin2`: **no block** of 3 or more lines in the DOCX is identical to it

### Cell-hosted blocks

| Block | Location | Lines | File | State |
|---:|---|---:|---|---|
| 1 | table 1 r32 c3 p14 | 7 | — | no file |
| 2 | table 1 r32 c3 p28 | 4 | ex-001.spin2 | identical |
| 3 | table 1 r32 c3 p35 | 7 | ex-002.spin2 | differs (similarity 0.92) |
| 4 | table 1 r34 c3 p10 | 3 | — | no file |
| 5 | table 1 r34 c3 p17 | 4 | — | no file |
| 6 | table 1 r34 c3 p25 | 6 | — | no file |
| 7 | table 1 r34 c3 p37 | 4 | — | no file |
| 8 | table 1 r36 c3 p3 | 6 | ex-003.spin2 | identical |
| 9 | table 1 r37 c3 p34 | 11 | ex-006.spin2 | differs (similarity 0.84) |
| 10 | table 2 (nested) r1 c1 p1 | 20 | ex-004.spin2 | identical |
| 11 | table 3 (nested) r1 c1 p1 | 8 | ex-005.spin2 | identical |
| 12 | table 4 (nested) r1 c1 p1 | 8 | ex-007.spin2 | identical |
| 13 | table 1 r38 c3 p5 | 5 | ex-008.spin2 | differs (similarity 0.75) |
| 14 | table 1 r38 c3 p13 | 7 | ex-009.spin2 | identical |
| 15 | table 1 r39 c3 p3 | 3 | ex-010.spin2 | identical |
| 16 | table 1 r39 c3 p9 | 9 | ex-011.spin2 | identical |
| 17 | table 1 r39 c3 p36 | 4 | — | no file |
| 18 | table 1 r40 c3 p3 | 3 | — | no file |
| 19 | table 1 r41 c3 p2 | 4 | ex-012.spin2 | identical |
| 20 | table 1 r41 c3 p8 | 6 | ex-013.spin2 | identical |
| 21 | table 1 r42 c3 p2 | 2 | — | no file |
| 22 | table 5 r3 c2 p1 | 11 | ex-014.spin2 | identical |
| 23 | table 5 r6 c2 p1 | 10 | ex-015.spin2 | identical |
| 24 | table 5 r8 c2 p1 | 7 | ex-016.spin2 | identical |
| 25 | table 5 r9 c2 p1 | 3 | ex-017.spin2 | identical |
| 26 | table 7 r1 c2 p1 | 5 | ex-018.spin2 | identical |
| 27 | table 7 r2 c2 p1 | 5 | ex-019.spin2 | identical |
| 28 | table 8 r1 c2 p1 | 44 | ex-020.spin2 | identical |
| 30 | table 9 r1 c2 p1 | 16 | ex-021.spin2 | identical |
| 31 | table 9 r2 c2 p1 | 17 | ex-022.spin2 | identical |
| 32 | table 9 r3 c2 p1 | 38 | ex-023.spin2 | identical |
| 33 | table 10 r1 c2 p1 | 7 | ex-024.spin2 | identical |
| 36 | table 11 r1 c2 p1 | 32 | ex-026.spin2 | identical |
| 37 | table 12 r2 c1 p1 | 36 | ex-027.spin2 | identical |
| 38 | table 13 r2 c1 p1 | 35 | ex-028.spin2 | identical |
| 39 | table 14 r2 c1 p1 | 11 | ex-029.spin2 | identical |
| 40 | table 15 r2 c1 p1 | 19 | ex-030.spin2 | identical |
| 41 | table 16 r2 c1 p1 | 10 | ex-031.spin2 | identical |
| 42 | table 17 r1 c2 p1 | 7 | ex-032.spin2 | identical |
| 43 | table 17 r2 c2 p1 | 5 | ex-033.spin2 | identical |
| 44 | table 18 r4 c2 p1 | 4 | ex-034.spin2 | identical |
| 45 | table 18 r5 c2 p1 | 4 | ex-035.spin2 | identical |
| 46 | table 18 r6 c2 p1 | 3 | ex-036.spin2 | identical |
| 47 | table 19 r2 c2 p1 | 3 | ex-037.spin2 | identical |
| 48 | table 19 r3 c2 p1 | 3 | ex-038.spin2 | identical |
| 49 | table 19 r4 c2 p1 | 3 | ex-039.spin2 | identical |
| 50 | table 19 r5 c2 p1 | 3 | ex-040.spin2 | identical |
| 51 | table 19 r6 c2 p1 | 5 | ex-041.spin2 | identical |
| 52 | table 20 r2 c2 p1 | 4 | ex-042.spin2 | identical |
| 53 | table 20 r4 c2 p1 | 54 | ex-043.spin2 | identical |
| 54 | table 21 r2 c2 p1 | 4 | ex-044.spin2 | identical |
| 55 | table 21 r3 c2 p1 | 4 | ex-045.spin2 | identical |
| 56 | table 21 r4 c2 p1 | 4 | ex-046.spin2 | identical |
| 57 | table 21 r5 c2 p1 | 4 | ex-047.spin2 | identical |
| 58 | table 22 r9 c1 p1 | 5 | — | no file |
| 59 | table 22 r11 c1 p1 | 6 | ex-048.spin2 | identical |
| 60 | table 23 r7 c1 p1 | 5 | — | no file |
| 61 | table 23 r9 c1 p1 | 6 | ex-049.spin2 | identical |
| 62 | table 25 r87 c1 p1 | 5 | ex-050.spin2 | identical |
| 63 | table 25 r89 c1 p1 | 4 | ex-051.spin2 | identical |
| 64 | table 25 r91 c1 p1 | 2 | — | no file |
| 65 | table 25 r92 c1 p1 | 2 | — | no file |
| 66 | table 25 r93 c1 p1 | 2 | — | no file |
| 82 | table 34 r1 c1 p1 | 11 | ex-063.spin2 | identical |
| 83 | table 35 r1 c1 p1 | 12 | ex-064.spin2 | identical |
| 84 | table 36 r1 c1 p1 | 17 | ex-065.spin2 | identical |
| 85 | table 37 r1 c1 p1 | 24 | ex-066.spin2 | identical |
| 86 | table 38 r1 c1 p1 | 35 | ex-067.spin2 | identical |
| 88 | table 39 r1 c1 p1 | 8 | ex-069.spin2 | identical |
| 89 | table 40 r1 c1 p1 | 9 | ex-070.spin2 | identical |
| 90 | table 41 r2 c1 p1 | 36 | ex-071.spin2 | identical |
| 92 | table 45 r2 c3 p1 | 3 | ex-073.spin2 | identical |
| 93 | table 45 r3 c3 p1 | 3 | ex-074.spin2 | identical |
| 94 | table 46 r2 c3 p1 | 3 | ex-075.spin2 | identical |
| 95 | table 46 r3 c3 p1 | 3 | ex-076.spin2 | identical |
| 96 | table 46 r4 c3 p1 | 3 | ex-077.spin2 | identical |
| 97 | table 46 r5 c3 p1 | 3 | ex-078.spin2 | identical |
| 98 | table 46 r6 c3 p1 | 3 | ex-079.spin2 | identical |
| 99 | table 46 r7 c3 p1 | 3 | ex-080.spin2 | identical |
| 100 | table 46 r8 c3 p1 | 3 | ex-081.spin2 | identical |
| 101 | table 46 r9 c3 p1 | 3 | — | no file |
| 102 | table 46 r11 c3 p1 | 3 | ex-082.spin2 | identical |
| 103 | table 46 r12 c3 p1 | 3 | ex-083.spin2 | identical |
| 104 | table 46 r13 c3 p1 | 3 | ex-084.spin2 | identical |
| 105 | table 46 r14 c3 p1 | 3 | ex-085.spin2 | identical |
| 106 | table 46 r15 c3 p1 | 3 | ex-086.spin2 | identical |
| 107 | table 46 r16 c3 p1 | 3 | ex-087.spin2 | identical |
| 108 | table 46 r17 c3 p1 | 3 | ex-088.spin2 | identical |
| 109 | table 46 r18 c3 p1 | 3 | — | no file |
| 110 | table 46 r20 c3 p1 | 3 | ex-089.spin2 | identical |
| 111 | table 46 r21 c3 p1 | 3 | ex-090.spin2 | identical |
| 112 | table 46 r22 c3 p1 | 3 | ex-091.spin2 | identical |
| 113 | table 46 r23 c3 p1 | 3 | ex-092.spin2 | identical |
| 114 | table 46 r24 c3 p1 | 3 | ex-093.spin2 | identical |
| 115 | table 46 r25 c3 p1 | 3 | ex-094.spin2 | identical |
| 116 | table 46 r26 c3 p1 | 3 | ex-095.spin2 | identical |
| 117 | table 46 r27 c3 p1 | 3 | — | no file |
| 118 | table 46 r29 c3 p1 | 3 | ex-096.spin2 | identical |
| 119 | table 46 r30 c3 p1 | 3 | ex-097.spin2 | identical |
| 120 | table 46 r31 c3 p1 | 3 | ex-098.spin2 | identical |
| 121 | table 46 r32 c3 p1 | 3 | ex-099.spin2 | identical |
| 122 | table 46 r33 c3 p1 | 3 | ex-100.spin2 | identical |
| 123 | table 46 r34 c3 p1 | 3 | ex-101.spin2 | identical |
| 124 | table 46 r35 c3 p1 | 3 | ex-102.spin2 | identical |
| 125 | table 46 r36 c3 p1 | 3 | — | no file |
| 126 | table 46 r38 c3 p1 | 3 | ex-103.spin2 | identical |
| 127 | table 46 r39 c3 p1 | 3 | ex-104.spin2 | identical |
| 128 | table 46 r40 c3 p1 | 3 | ex-105.spin2 | identical |
| 129 | table 46 r41 c3 p1 | 3 | ex-106.spin2 | identical |
| 130 | table 46 r42 c3 p1 | 3 | ex-107.spin2 | identical |
| 131 | table 46 r43 c3 p1 | 3 | ex-108.spin2 | identical |
| 132 | table 46 r44 c3 p1 | 3 | ex-109.spin2 | identical |
| 133 | table 46 r45 c3 p1 | 3 | — | no file |
| 134 | table 46 r47 c3 p1 | 3 | ex-110.spin2 | identical |
| 135 | table 46 r48 c3 p1 | 3 | ex-111.spin2 | identical |
| 136 | table 46 r49 c3 p1 | 3 | ex-112.spin2 | identical |
| 137 | table 46 r50 c3 p1 | 3 | ex-113.spin2 | identical |
| 138 | table 46 r51 c3 p1 | 3 | ex-114.spin2 | identical |
| 139 | table 46 r52 c3 p1 | 3 | ex-115.spin2 | identical |
| 140 | table 46 r53 c3 p1 | 3 | ex-116.spin2 | identical |
| 141 | table 47 r4 c2 p5 | 7 | ex-117.spin2 | identical |
| 142 | table 48 r19 c1 p1 | 5 | — | no file |
| 143 | table 49 r1 c1 p1 | 5 | ex-118.spin2 | identical |
| 144 | table 50 r1 c1 p1 | 12 | ex-119.spin2 | identical |
| 145 | table 51 r1 c1 p1 | 10 | ex-120.spin2 | identical |
| 146 | table 52 r1 c1 p1 | 11 | ex-121.spin2 | identical |
| 147 | table 53 r1 c1 p1 | 19 | ex-122.spin2 | identical |
| 148 | table 54 r1 c1 p1 | 24 | ex-123.spin2 | identical |
| 149 | table 59 (nested) r1 c1 p1 | 11 | ex-124.spin2 | identical |
| 150 | table 62 (nested) r1 c1 p1 | 11 | ex-125.spin2 | identical |
| 151 | table 65 (nested) r1 c1 p1 | 34 | ex-126.spin2 | identical |
| 152 | table 67 (nested) r1 c1 p1 | 14 | ex-127.spin2 | identical |
| 153 | table 70 (nested) r1 c1 p1 | 10 | ex-128.spin2 | identical |
| 154 | table 73 (nested) r1 c1 p1 | 7 | — | no file |
| 155 | table 74 (nested) r1 c1 p1 | 7 | ex-129.spin2 | differs (similarity 0.61) |
| 156 | table 76 (nested) r1 c1 p1 | 18 | ex-130.spin2 | identical |
| 157 | table 79 (nested) r1 c1 p1 | 17 | ex-131.spin2 | identical |
| 158 | table 82 (nested) r1 c1 p1 | 31 | ex-132.spin2 | identical |
| 159 | table 85 (nested) r1 c1 p1 | 9 | ex-133.spin2 | identical |
| 160 | table 88 (nested) r1 c1 p1 | 43 | ex-134.spin2 | identical |
| 161 | table 92 r1 c1 p1 | 37 | ex-135.spin2 | differs (similarity 0.76) |
| 162 | table 93 r1 c1 p1 | 20 | — | no file |
| 163 | table 95 (nested) r1 c1 p1 | 10 | ex-136.spin2 | identical |
| 164 | table 97 r1 c1 p1 | 22 | ex-137.spin2 | identical |
| 165 | table 99 r2 c1 p1 | 5 | — | no file |
| 166 | table 99 r5 c1 p1 | 5 | — | no file |
| 167 | table 99 r14 c1 p1 | 5 | — | no file |
| 168 | table 99 r17 c1 p1 | 5 | — | no file |
| 169 | table 99 r26 c1 p1 | 5 | — | no file |
| 170 | table 99 r36 c1 p1 | 5 | — | no file |
| 171 | table 99 r46 c1 p1 | 5 | — | no file |
| 172 | table 99 r67 c1 p1 | 3 | — | no file |
| 173 | table 99 r79 c1 p1 | 3 | ex-138.spin2 | identical |
| 174 | table 99 r80 c1 p1 | 3 | ex-139.spin2 | identical |
| 175 | table 99 r109 c2 p1 | 4 | — | no file |
| 176 | table 100 r2 c1 p1 | 184 | — | no file |
| 177 | table 100 r67 c1 p1 | 60 | ex-148.spin2 | differs (similarity 0.72) |
| 178 | table 107 r2 c1 p1 | 1 | — | no file |
| 179 | table 107 r2 c8 p1 | 2 | — | no file |
| 180 | table 107 r3 c8 p1 | 5 | ex-152.spin2 | identical |
| 181 | table 107 r4 c8 p1 | 6 | ex-153.spin2 | differs (similarity 0.80) |
| 182 | table 107 r5 c8 p1 | 6 | ex-154.spin2 | differs (similarity 0.80) |
| 183 | table 107 r6 c8 p1 | 6 | ex-155.spin2 | differs (similarity 0.80) |
| 184 | table 107 r7 c8 p1 | 6 | ex-156.spin2 | differs (similarity 0.80) |
| 185 | table 107 r8 c8 p1 | 7 | ex-157.spin2 | differs (similarity 0.83) |
| 186 | table 107 r9 c8 p2 | 8 | ex-158.spin2 | differs (similarity 0.93) |
| 187 | table 107 r10 c8 p1 | 8 | ex-159.spin2 | differs (similarity 0.86) |
| 188 | table 107 r11 c8 p1 | 9 | ex-160.spin2 | differs (similarity 0.88) |
| 189 | table 107 r12 c8 p1 | 8 | ex-161.spin2 | differs (similarity 0.86) |
| 190 | table 107 r13 c8 p1 | 8 | ex-162.spin2 | identical |
| 191 | table 107 r14 c8 p1 | 8 | ex-163.spin2 | identical |
| 192 | table 108 r2 c1 p1 | 14 | ex-164.spin2 | identical |
| 193 | table 109 r2 c3 p1 | 4 | ex-165.spin2 | identical |
| 194 | table 109 r3 c3 p1 | 4 | ex-166.spin2 | identical |
| 195 | table 110 r2 c2 p6 | 6 | ex-167.spin2 | differs (similarity 0.67) |
| 196 | table 111 r4 c2 p11 | 11 | ex-168.spin2 | identical |
| 197 | table 112 r2 c1 p1 | 42 | ex-169.spin2 | identical |

## Rows

| File | Lines | Class | -d | pnut-ts message | Reason |
|---|---:|---|---|---|---|
| `ex-001.spin2` | 4 | fragment | no | ex-001.spin2:4:error:Expected BYTE, WORD, LONG, or STRUCT name | judged fragment (rule gave fragment): pointer / child-object structure declaration forms naming types that are not declared in the text (`structname`, `Object.StructA`); the compiler also needs {Spin2_v45} |
| `ex-002.spin2` | 6 | fragment | no | ex-002.spin2:2:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): pointer-variable forms with the placeholder name `ptrvar`; syntax notation, not a program |
| `ex-003.spin2` | 6 | fragment | no | ex-003.spin2:1:error:"STRUCT" requires {Spin2_v45} or later | judged fragment (rule gave defect): pointer / child-object structure declaration forms naming types that are not declared in the text (`structname`, `Object.StructA`); the compiler also needs {Spin2_v45} |
| `ex-004.spin2` | 20 | fragment | no | ex-004.spin2:3:error:Unrecognized character | judged fragment (rule gave fragment): code with prose lines between it ("This code...", "Generates...", "...where...") in the same monospace block; the prose is in the block, so the block is not code |
| `ex-005.spin2` | 8 | compiles | yes |  | pnut-ts exit 0 |
| `ex-006.spin2` | 8 | fragment | no | ex-006.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): a table of escape sequences (`\a = 7, alarm bell`, `\x01 to \xFF = $01 to $FF`); not code |
| `ex-007.spin2` | 8 | fragment | yes | ex-007.spin2:1:error:Unrecognized character | judged fragment (rule gave fragment): code with prose lines between it ("This code...", "Generates...", "...where...") in the same monospace block; the prose is in the block, so the block is not code |
| `ex-008.spin2` | 3 | fragment | no | ex-008.spin2:3:error:Unrecognized character | judged fragment (rule gave fragment): syntax pattern with a placeholder (`PUB/PRI...`) |
| `ex-009.spin2` | 7 | fragment | no | ex-009.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-010.spin2` | 3 | fragment | no | ex-010.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-011.spin2` | 9 | fragment | no | ex-011.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-012.spin2` | 4 | fragment | no | ex-012.spin2:1:error:"STRUCT" requires {Spin2_v45} or later | judged fragment (rule gave defect): structure declaration plus bare member-access lines (`vMulti.A, vMulti.B`) that are not statements; illustrates use, not a program; the compiler also needs {Spin2_v45} |
| `ex-013.spin2` | 6 | fragment | no | ex-013.spin2:1:error:"STRUCT" requires {Spin2_v45} or later | judged fragment (rule gave defect): structure declaration plus bare member-access lines (`vMulti.A, vMulti.B`) that are not statements; illustrates use, not a program; the compiler also needs {Spin2_v45} |
| `ex-014.spin2` | 11 | fragment | no | ex-014.spin2:12:error:No PUB method or DAT block found | judged fragment (rule gave needs harness): a column of bare names (operators, methods, constants); the appended-method harness only reads them as enumerated constants, which says nothing about the content |
| `ex-015.spin2` | 10 | fragment | no | ex-015.spin2:11:error:No PUB method or DAT block found | judged fragment (rule gave needs harness): a column of bare names (operators, methods, constants); the appended-method harness only reads them as enumerated constants, which says nothing about the content |
| `ex-016.spin2` | 7 | fragment | no | ex-016.spin2:8:error:No PUB method or DAT block found | judged fragment (rule gave needs harness): a column of bare names (operators, methods, constants); the appended-method harness only reads them as enumerated constants, which says nothing about the content |
| `ex-017.spin2` | 3 | fragment | no | ex-017.spin2:4:error:No PUB method or DAT block found | judged fragment (rule gave needs harness): a column of bare names (operators, methods, constants); the appended-method harness only reads them as enumerated constants, which says nothing about the content |
| `ex-018.spin2` | 5 | compiles | no |  | pnut-ts exit 0 |
| `ex-019.spin2` | 5 | compiles | no |  | pnut-ts exit 0 |
| `ex-020.spin2` | 44 | needs harness | no | ex-020.spin2:3:error:Cannot find VGA_640x480_text_80x40.spin2 | judged needs harness (rule gave fragment): a complete program that needs the child object `VGA_640x480_text_80x40.spin2` and the text file it includes, which are not in the document; the compiler stops at the object and what follows it is not checked |
| `ex-021.spin2` | 16 | needs harness | no | ex-021.spin2:17:error:No PUB method or DAT block found | compiles with a method after it (`PUB main()` appended) |
| `ex-022.spin2` | 17 | needs harness | no | ex-022.spin2:18:error:No PUB method or DAT block found | compiles with a method after it (`PUB main()` appended) |
| `ex-023.spin2` | 38 | fragment | no | ex-023.spin2:3:error:"STRUCT" requires {Spin2_v45} or later | judged fragment (rule gave defect): structure declarations of which the last names a child object's structure that is not declared; with {Spin2_v55} and a method added, the first nine declarations compile (checked at scratchpad level) |
| `ex-024.spin2` | 7 | needs harness | no | ex-024.spin2:1:error:Cannot find VGA_Driver.spin2 | judged needs harness (rule gave fragment): OBJ declarations naming child objects (`VGA_Driver`, `USB_Mouse`, `PWM_Driver`, `VocalSynth`) that are not in the document |
| `ex-025.spin2` | 4 | fragment | no | ex-025.spin2:2:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): pointer-variable forms with the placeholder name `ptrvar`; syntax notation, not a program |
| `ex-026.spin2` | 32 | fragment | no | ex-026.spin2:3:error:Expected a unique variable name, STRUCT name, BYTE, WORD, LONG, "^", ALIGNW, or ALIGNL (m240) | judged fragment (rule gave fragment): VAR declarations naming structure types (`StructTypeA`, `StructTypeB`, `StructTypeC`) that are not declared in the text |
| `ex-027.spin2` | 36 | fragment | no | ex-027.spin2:9:error:Expected BYTE, WORD, LONG, or STRUCT name | judged fragment (rule gave fragment): the file merges the four monospace columns of one table (method headings, 0..3 indexes, sizes in longs); not code |
| `ex-028.spin2` | 35 | needs harness | no | ex-028.spin2:33:error:DAT file not found [Filename] (preload) | judged needs harness (rule gave fragment): a DAT listing that includes a file named `Filename`, which does not exist; the compiler stops at `FILE "Filename"` and what follows it is not checked |
| `ex-029.spin2` | 11 | compiles | no |  | pnut-ts exit 0 |
| `ex-030.spin2` | 19 | fragment | no | ex-030.spin2:14:error:Origin already exceeds target | judged fragment (rule gave defect): a seven-line cog program (compiles alone, checked at scratchpad level) followed by alternative ORG / ORGF / FIT / RES forms listed one after another; run in sequence the origin passes the ORGF target, so the listing does not assemble as one program and was not meant to |
| `ex-031.spin2` | 10 | fragment | no | ex-031.spin2:10:error:Hub address exceeds FIT limit | judged fragment (rule gave defect): a six-line hub-exec program (compiles alone, checked at scratchpad level) followed by alternative ORGH / FIT forms listed one after another; run in sequence the address passes the FIT limit |
| `ex-032.spin2` | 7 | fragment | no | ex-032.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): prose sentences and two ORGH lines in one monospace block |
| `ex-033.spin2` | 5 | fragment | no | ex-033.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): prose sentences and two ORGH lines in one monospace block |
| `ex-034.spin2` | 4 | fragment | no | ex-034.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): statements or a CASE excerpt that need an enclosing method and declared variables; comment-form and statement illustrations |
| `ex-035.spin2` | 4 | fragment | no | ex-035.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): statements or a CASE excerpt that need an enclosing method and declared variables; comment-form and statement illustrations |
| `ex-036.spin2` | 3 | fragment | no | ex-036.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): statements or a CASE excerpt that need an enclosing method and declared variables; comment-form and statement illustrations |
| `ex-037.spin2` | 3 | fragment | no | ex-037.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): value listings (number forms, float forms, register addresses, register names); not code |
| `ex-038.spin2` | 3 | fragment | no | ex-038.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): value listings (number forms, float forms, register addresses, register names); not code |
| `ex-039.spin2` | 3 | fragment | no | ex-039.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): value listings (number forms, float forms, register addresses, register names); not code |
| `ex-040.spin2` | 3 | fragment | no | ex-040.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): value listings (number forms, float forms, register addresses, register names); not code |
| `ex-041.spin2` | 5 | fragment | no | ex-041.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): value listings (number forms, float forms, register addresses, register names); not code |
| `ex-042.spin2` | 4 | fragment | no | ex-042.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): value listings (number forms, float forms, register addresses, register names); not code |
| `ex-043.spin2` | 54 | fragment | no | ex-043.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): value listings (number forms, float forms, register addresses, register names); not code |
| `ex-044.spin2` | 4 | fragment | no | ex-044.spin2:2:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-045.spin2` | 4 | fragment | no | ex-045.spin2:2:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-046.spin2` | 4 | fragment | no | ex-046.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-047.spin2` | 4 | fragment | no | ex-047.spin2:1:error:Expected "," or end of line | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-048.spin2` | 6 | fragment | no | ex-048.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): table cells showing notation (`.[BitfieldCon]`, `13..9`, `:=`, `symbol = x`); not code |
| `ex-049.spin2` | 6 | fragment | no | ex-049.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): table cells showing notation (`.[BitfieldCon]`, `13..9`, `:=`, `symbol = x`); not code |
| `ex-050.spin2` | 5 | fragment | no | ex-050.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): table cells showing notation (`.[BitfieldCon]`, `13..9`, `:=`, `symbol = x`); not code |
| `ex-051.spin2` | 4 | fragment | no | ex-051.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): table cells showing notation (`.[BitfieldCon]`, `13..9`, `:=`, `symbol = x`); not code |
| `ex-052.spin2` | 3 | fragment | no | ex-052.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): statements or a CASE excerpt that need an enclosing method and declared variables; comment-form and statement illustrations |
| `ex-053.spin2` | 6 | fragment | no | ex-053.spin2:3:error:Unrecognized character | judged fragment (rule gave fragment): code with prose lines between it ("This code...", "Generates...", "...where...") in the same monospace block; the prose is in the block, so the block is not code |
| `ex-054.spin2` | 3 | fragment | no | ex-054.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): statements or a CASE excerpt that need an enclosing method and declared variables; comment-form and statement illustrations |
| `ex-055.spin2` | 3 | fragment | no | ex-055.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): statements or a CASE excerpt that need an enclosing method and declared variables; comment-form and statement illustrations |
| `ex-056.spin2` | 11 | fragment | no | ex-056.spin2:12:error:No PUB method or DAT block found | judged fragment (rule gave defect): three PRI methods that reference `ErrorCode`, which is not declared, and no PUB; an ABORT illustration excerpted from a larger program |
| `ex-057.spin2` | 3 | fragment | no | ex-057.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-058.spin2` | 5 | fragment | no | ex-058.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-059.spin2` | 13 | compiles | no |  | pnut-ts exit 0 |
| `ex-060.spin2` | 10 | compiles | no |  | pnut-ts exit 0 |
| `ex-061.spin2` | 3 | fragment | no | ex-061.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): statements or a CASE excerpt that need an enclosing method and declared variables; comment-form and statement illustrations |
| `ex-062.spin2` | 22 | fragment | no | ex-062.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): statements or a CASE excerpt that need an enclosing method and declared variables; comment-form and statement illustrations |
| `ex-063.spin2` | 11 | compiles | no |  | pnut-ts exit 0 |
| `ex-064.spin2` | 12 | compiles | no |  | pnut-ts exit 0 |
| `ex-065.spin2` | 17 | compiles | no |  | pnut-ts exit 0 |
| `ex-066.spin2` | 24 | compiles | no |  | pnut-ts exit 0 |
| `ex-067.spin2` | 35 | compiles | yes |  | pnut-ts exit 0 |
| `ex-068.spin2` | 6 | fragment | no | ex-068.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-069.spin2` | 8 | compiles | yes |  | pnut-ts exit 0 |
| `ex-070.spin2` | 9 | compiles | yes |  | pnut-ts exit 0 |
| `ex-071.spin2` | 36 | fragment | no | ex-071.spin2:8:error:Constant exceeds 32 bits | judged fragment (rule gave fragment): the file merges the columns of a table of register and hub-variable forms with their bit encodings; not code |
| `ex-072.spin2` | 3 | fragment | no | ex-072.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): syntax forms with placeholders or undeclared names (operator, method, variable, structure and FIELD forms), or statements that need an enclosing method / REPEAT; notation, not a program |
| `ex-073.spin2` | 3 | fragment | no | ex-073.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-074.spin2` | 3 | fragment | no | ex-074.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-075.spin2` | 3 | fragment | no | ex-075.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-076.spin2` | 3 | fragment | no | ex-076.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-077.spin2` | 3 | fragment | no | ex-077.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-078.spin2` | 3 | fragment | no | ex-078.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-079.spin2` | 3 | fragment | no | ex-079.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-080.spin2` | 3 | fragment | no | ex-080.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-081.spin2` | 3 | fragment | no | ex-081.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-082.spin2` | 3 | fragment | no | ex-082.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-083.spin2` | 3 | fragment | no | ex-083.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-084.spin2` | 3 | fragment | no | ex-084.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-085.spin2` | 3 | fragment | no | ex-085.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-086.spin2` | 3 | fragment | no | ex-086.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-087.spin2` | 3 | fragment | no | ex-087.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-088.spin2` | 3 | fragment | no | ex-088.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-089.spin2` | 3 | fragment | no | ex-089.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-090.spin2` | 3 | fragment | no | ex-090.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-091.spin2` | 3 | fragment | no | ex-091.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-092.spin2` | 3 | fragment | no | ex-092.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-093.spin2` | 3 | fragment | no | ex-093.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-094.spin2` | 3 | fragment | no | ex-094.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-095.spin2` | 3 | fragment | no | ex-095.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-096.spin2` | 3 | fragment | no | ex-096.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-097.spin2` | 3 | fragment | no | ex-097.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-098.spin2` | 3 | fragment | no | ex-098.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-099.spin2` | 3 | fragment | no | ex-099.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-100.spin2` | 3 | fragment | no | ex-100.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-101.spin2` | 3 | fragment | no | ex-101.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-102.spin2` | 3 | fragment | no | ex-102.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-103.spin2` | 3 | fragment | no | ex-103.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-104.spin2` | 3 | fragment | no | ex-104.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-105.spin2` | 3 | fragment | no | ex-105.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-106.spin2` | 3 | fragment | no | ex-106.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-107.spin2` | 3 | fragment | no | ex-107.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-108.spin2` | 3 | fragment | no | ex-108.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-109.spin2` | 3 | fragment | no | ex-109.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-110.spin2` | 3 | fragment | no | ex-110.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-111.spin2` | 3 | fragment | no | ex-111.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-112.spin2` | 3 | fragment | no | ex-112.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-113.spin2` | 3 | fragment | no | ex-113.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-114.spin2` | 3 | fragment | no | ex-114.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-115.spin2` | 3 | fragment | no | ex-115.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-116.spin2` | 3 | fragment | no | ex-116.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): three-line table-cell cuts: each joins the minimum and maximum cells of one row of the DEBUG output-format tables with the method-name cell of the NEXT row (`ex-075` is `0`, `4_294_967_295`, `UDEC_BYTE(value)`, while the document's UDEC_BYTE row is `0` and `255`, `:3244`); the pairing is an artifact of the cut, not the document's, so the file must not be read as a per-method range; not code |
| `ex-117.spin2` | 7 | fragment | no | ex-117.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): LONG member listing with comments and no VAR / DAT header; the layout of a mouse record, not a program |
| `ex-118.spin2` | 5 | compiles | yes |  | pnut-ts exit 0 |
| `ex-119.spin2` | 12 | fragment | no | ex-119.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): a DEBUG terminal transcript (`Cog0  INIT ...`, `Cog0  i = 1`), program output, not code |
| `ex-120.spin2` | 10 | compiles | yes |  | pnut-ts exit 0 |
| `ex-121.spin2` | 11 | fragment | no | ex-121.spin2:1:error:Expected "=", "[" ",", or end of line | judged fragment (rule gave fragment): a DEBUG terminal transcript (`Cog0  INIT ...`, `Cog0  i = 1`), program output, not code |
| `ex-122.spin2` | 19 | compiles | no |  | pnut-ts exit 0 |
| `ex-123.spin2` | 24 | compiles | no |  | pnut-ts exit 0 |
| `ex-124.spin2` | 11 | compiles | yes |  | pnut-ts exit 0 |
| `ex-125.spin2` | 11 | compiles | yes |  | pnut-ts exit 0 |
| `ex-126.spin2` | 34 | compiles | yes |  | pnut-ts exit 0 |
| `ex-127.spin2` | 14 | compiles | yes |  | pnut-ts exit 0 |
| `ex-128.spin2` | 10 | compiles | yes |  | pnut-ts exit 0 |
| `ex-129.spin2` | 16 | needs harness | yes | ex-129.spin2:10:error:Expected a unique constant name, "#", or STRUCT (m210) | the block holds 2 programs; each compiles alone (part 1 compiles; part 2 compiles) |
| `ex-130.spin2` | 18 | compiles | yes |  | pnut-ts exit 0 |
| `ex-131.spin2` | 17 | compiles | yes |  | pnut-ts exit 0 |
| `ex-132.spin2` | 31 | compiles | yes |  | pnut-ts exit 0 |
| `ex-133.spin2` | 9 | compiles | yes |  | pnut-ts exit 0 |
| `ex-134.spin2` | 43 | compiles | yes |  | pnut-ts exit 0 |
| `ex-135.spin2` | 60 | needs harness | yes | ex-135.spin2:41:error:Expected a unique constant name, "#", or STRUCT (m210) \| split: part 1 fails (ex-135.spin2:33:error:DAT file not found [bird_lut1.bmp] (preload)); part 2 compiles | judged needs harness (rule gave fragment): two programs in one block: the second compiles alone; the first needs the five .bmp files its DAT includes, which are not in the document (the compiler stops at the first, `bird_lut1.bmp`; what follows is not checked) |
| `ex-136.spin2` | 10 | compiles | yes |  | pnut-ts exit 0 |
| `ex-137.spin2` | 22 | compiles | yes |  | pnut-ts exit 0 |
| `ex-138.spin2` | 3 | fragment | no | ex-138.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-139.spin2` | 3 | fragment | no | ex-139.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-140.spin2` | 12 | fragment | no | ex-140.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-141.spin2` | 36 | fragment | no | ex-141.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-142.spin2` | 12 | fragment | no | ex-142.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-143.spin2` | 36 | fragment | no | ex-143.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-144.spin2` | 15 | fragment | no | ex-144.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-145.spin2` | 36 | fragment | no | ex-145.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-146.spin2` | 15 | fragment | no | ex-146.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-147.spin2` | 6 | fragment | no | ex-147.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-148.spin2` | 34 | fragment | no | ex-148.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-149.spin2` | 6 | fragment | no | ex-149.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-150.spin2` | 6 | fragment | no | ex-150.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-151.spin2` | 6 | fragment | no | ex-151.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): tables of DEBUG streamer-mode constants and their bit patterns (`X_IMM_32X1_LUT`, `%0111_DDDD_EPPP_001A << 16`), and of smartpin pin-mode constants; constant listings, not code |
| `ex-152.spin2` | 5 | fragment | no | ex-152.spin2:5:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-153.spin2` | 4 | fragment | no | ex-153.spin2:2:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-154.spin2` | 4 | fragment | no | ex-154.spin2:3:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-155.spin2` | 4 | fragment | no | ex-155.spin2:2:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-156.spin2` | 4 | fragment | no | ex-156.spin2:4:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-157.spin2` | 5 | fragment | no | ex-157.spin2:4:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-158.spin2` | 7 | fragment | no | ex-158.spin2:3:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-159.spin2` | 6 | fragment | no | ex-159.spin2:4:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-160.spin2` | 7 | fragment | no | ex-160.spin2:3:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-161.spin2` | 6 | fragment | no | ex-161.spin2:6:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-162.spin2` | 8 | fragment | no | ex-162.spin2:7:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-163.spin2` | 8 | fragment | no | ex-163.spin2:8:error:Unrecognized character | judged fragment (rule gave fragment): command-line invocations (`pnut filename -c`) and check marks from a compatibility table; not Spin2 |
| `ex-164.spin2` | 14 | fragment | no | ex-164.spin2:9:error:Invalid double-binary number | judged fragment (rule gave fragment): a Windows batch script (`@echo off`, `pnut_v48 %1`); not Spin2 |
| `ex-165.spin2` | 4 | fragment | no | ex-165.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): the file merges table cells holding clock-mode bit values (`10_11`, `1x_11`, `01_11`) with CON clock settings; not a program |
| `ex-166.spin2` | 4 | fragment | no | ex-166.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): the file merges table cells holding clock-mode bit values (`10_11`, `1x_11`, `01_11`) with CON clock settings; not a program |
| `ex-167.spin2` | 3 | fragment | no | ex-167.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): PASM instruction lines with no DAT / ORG header, using `clkmode_` and `x` that the text does not declare |
| `ex-168.spin2` | 11 | fragment | no | ex-168.spin2:1:error:Expected a unique constant name, "#", or STRUCT (m211) | judged fragment (rule gave fragment): PASM instruction lines with no DAT / ORG header, using `clkmode_` and `x` that the text does not declare |
| `ex-169.spin2` | 42 | fragment | no | ex-169.spin2:5:error:Expected a unique constant name, "#", or STRUCT (m210) | judged fragment (rule gave fragment): the file merges table cells holding clock-mode bit values (`10_11`, `1x_11`, `01_11`) with CON clock settings; not a program |
