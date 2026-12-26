# Whole-set audit: BV-40 to BV-46

2026-12-26, by a fresh reader who wrote and reviewed none of them. Read-only, before the run. **READY: 0 must-fix, 6 optional.**
Nothing here ran on silicon.

All seven programs, their design records and reviews, the 17 rows, the manifest, the runner and the run sheet were read in
full. The per-program traces were not derived again; they rest on `BV-40.md` to `BV-46.md`. `BV-NN:n` is a line of that
program's source, `SD:n` a line of the Silicon Doc text.

## Findings

Must-fix: none. No finding changes what the run measures or a verdict it prints. Most serious first.

| # | Optional finding | Consequence | Smallest repair |
|---|---|---|---|
| 1 | `BV-42.md:293` ends **REPAIR FIRST (N1)**, and `BV-41.md:158` reads REPAIR FIRST for wording. README `:62` asks for a review to READY. All the repairs are in the code: BV-42 N1 at `:832-843` and `:149-153`, N2 at `:1435` and `:1516-1523`, N3 at `:530-532`; BV-41 N1 at `:1066-1071`. | None for the run. The record says that two programs ran unrepaired. BV-42's repaired build was read by this audit only. | A closing line in each: repairs applied, build 22,987 (BV-42) and 20,095 (BV-41) bytes. |
| 2 | `BV-44.md:129-130` passes a 21,847-byte build. The build that will run is 21,991 bytes: optional O4 went in afterwards (`BV-44:792-803`). | None for the run. That edit was read here and is right. The review does not name the build that runs. | One line in `BV-44.md`. |
| 3 | Outcome names that a program prints and neither its row nor its design record has: BV-42 `NOT-REPEATED` (`:1021`); BV-43 `INCONCLUSIVE` (`:777`, `:1060`, `:1338`, `:1487`) and arm P's `V` for a pair that varies; BV-45 `INCONCLUSIVE` (`:590`, `:778`, `:1333`). | Each means that runs differ, and each program's header defines it. A reader who has only the row and the design record would not find the name. | One sentence in `design/BV-42.md`, `BV-43.md` and `BV-45.md`, before the run. |
| 4 | `BV-41:28` states an earlier run's result that is not an EF entry (`RESULTS.md:217`, "one later"). Rule 15 allows no test results in comments. | It tells a reader of the log what to expect for VO-J-218. The program's judging does not use it. | Delete the line; the row holds it. The comment is not in the build, but BV-41's arm-table lines then move by one. Or leave it. |
| 5 | `BV-46:139` gives VIO "near 0.83"; its design record says 0.82, and EF-359 gives 0.821 for P4. | None: BRACKET gates on order only. | "near 0.82". |
| 6 | `RUN-SHEET.md:10` gives the folder from `hardware-verification/` down, not from the repository root. | None for this operator: the earlier run sheets use the same words. | Give the full path once. |

For whoever reads the logs: BV-40 and BV-43 could print about 1 MB if nearly every trial were abnormal, more than the
largest log held so far (625,853 bytes). The closing line count shows any loss.

## Coverage: the 17 rows

Each row is judged by exactly one program. Nothing that a row asks is left out. Departures are in the design record.

| VO-J | Judged in | Departures stated |
|---|---|---|
| 216 | BV-40 arms A, B | More `STALLI` windows; `SETINTx #0` with CT1 only; a class for "state not told" |
| 217 | BV-41 LEAVE, AHEAD, LATE, NAMED | The target is swept; a second CT1 range. CLEARED was added to the row before the run |
| 218 | BV-41 WON, WOFF, TRG | The verdict covers the positions inside the wait |
| 219 | BV-42 arm S | P4 to P7, not P8 to P15 (README `:27`); four captures; a verdict per rate; more classes |
| 220 | BV-40 arm C | None |
| 221 | BV-43 arm P | What "apart" counts; the start state; an extra leg |
| 222 | BV-44 arm R (part 1), B (part 2) | Five patterns; one more model; `CALL` and `RET` also alone; two orders that count as CONTINUES |
| 223 | BV-44 arm T | An extra form, `JMP # moved`; an early set |
| 224 | BV-43 arm I | None |
| 225 | BV-43 arm J | A CT1 interrupt is the way out, not a pass counter; extra legs |
| 226 | BV-43 arm A | What APPLIES looks like when the altered field is an immediate |
| 227 | BV-45 arm A | `-.` and eight fixed `NAN()` patterns added |
| 228 | BV-45 arm B | The - leg uses the bitwise code; `GETCRC` on unreversed bytes is printed only |
| 229 | BV-46 arm D | P7 with P6 as the odd pin and the OTHER source; TT `%00` with OUT high gates P4 only |
| 230 | BV-46 arm A | A verdict per period and kind; the input changes at two points; two named "other" classes |
| 231 | BV-45 arm C | AT-LIMIT, CROSSED and SEVERAL added; vectors with `$8000_0000` judged apart |
| 232 | BV-46 arm U | "One bit period" is read at 20 clocks; a fall counts from 15 of 30 |

## Does one program rest on what another asks?

No gate, way out or good-chip value rests on an open question of another program.

| Question | Every use in the seven engines |
|---|---|
| 217, G-069 return with the source set | Asked by BV-41 only. BV-40 moves CT1 ahead before `RETIx` (`:1498-1522`). BV-43 turns INT1 off before `RETI1` (`:1788`; EF-285). BV-44's ISRs do not return (`:1705`, `:1843`). BV-42, 45 and 46 use no interrupt |
| 216, 220 `NIXINTx`; `STALLI` on INT2, INT3 | BV-40 only. Its forced exit (`:1518-1522`) uses `STALLI`, but `SETINTx #0` follows and cog 0's time-out is behind it |
| 218 event during `WAITX` | BV-41 only. The way-out interrupts of BV-43 and BV-44 meet no gating `WAITX` |
| 219 LUT write against the streamer | BV-42 only. Its legs have no partner write, or sharing off |
| 221 two DIR changes in a row | BV-43 only. BV-42 and BV-46 never do it |
| 222 branch or skip in a `REP` | BV-44 only. No other `REP` body holds one |
| 223 branch target alignment | BV-44 only. BV-43's hub snippets are long-aligned |
| 224, 226 ALTx step; ALTx before `##` | BV-43 only. No other ALTx has a step or stands before a `##` |
| 225 `JMPREL` | BV-43 only |
| 229, 230 TT `%1x`; first SINC2 sampling report | BV-46 only. Its gates use TT `%0x`, late reports, and one TT `%10` reading with the smart mode off (EF-365) |
| 227, 228, 231 math | BV-45 only. The legs use EF-185, IEEE values and bitwise code |
| 232 USB lower-pin write | BV-46 only. The + leg writes both pins |

**Open gaps elsewhere.** G-045 (first accurate SINC2 filtering result: the Silicon Doc says the third, the Hardware Manual the
second) touches BV-46's + leg, which accepts either (`:92-94`). G-052 (CORDIC latency) does not touch BV-45: one command is in
the solver at a time and `GETQX` waits. G-055 (running past LUT `$3FF`): BV-43's LUT code sits at `$240`. G-067 (`_clkfreq`
alone on a module with an oscillator): all seven use it, as every earlier bench program did, and the run sheet asks for the
module's revision. G-002 and G-046 are not used by a gate. The other open gaps concern things that no engine uses.

**Open rows elsewhere.** Outside VO-J-216 to 232 no VO-J row is still to be run. The VO-X rows need instruments and the VO-P
rows concern flash and pin capture; no gate here rests on them.

## Contradictions

None. The seven agree on event 1 = CT1, the branch latency after CT1 (EF-154), `REP` holding a branch (EF-157), the CT1 flag
as a level (EF-155, EF-383) and the clock line. `GETBRK WCZ` bit 1 (`STALLI`, BV-40) and `GETBRK WC` bit 1 (CT1, BV-41; EF-280)
are two forms of the instruction, not a conflict. Every cited EF exists. The entries behind the verdict gates were opened, and
they say what the headers use them for.

## Board and pins

- **Driven pins:** only P4 to P7, by BV-42, BV-43 and BV-46. BV-46 arm D reads one pin through another's selector and never
  drives P5. No pin has two drivers. BV-40, 41, 44 and 45 use no pin.
- **P32 and above:** none, except P62 and P63 for DEBUG.
- **Wire:** none is needed or relied on.
- **Independence:** each load follows a reset, after which all cogs are disabled and the pins float (SD:240). Each program that
  drives pins also releases them.

## Runner and run sheet

- **End:** each program has one end path, which prints the line count and then `=== END ===` last: BV-40 `:276-286`,
  41 `:336-346`, 42 `:374-384`, 43 `:351-361`, 44 `:346-356`, 45 `:295-305`, 46 `:347-356`.
- **Manifest:** paths, order and lines 19 to 26 are right. Each timeout equals the hang limit in its header: 90, 60, 60, 90, 40,
  180 and 60 s, 580 s in all.
- **Lines and logs:** the longest line is 639 characters (BV-46, by its review); logs already hold lines of 700. The longest
  normal log is BV-45's, about 250 KB.
- **Run sheet:** plug, command, finish lines, resume step, sizes, pins and times agree with the runner, manifest and headers.
  The runner adds to `run-summary.md` and does not overwrite the earlier runs.

## Construction rules, sampled

| Rule | BV-40 | BV-41 | BV-42 | BV-43 | BV-44 | BV-45 | BV-46 |
|---|---|---|---|---|---|---|---|
| 1 clock, `DEBUG_COGS` | 169, 170 | 191, 192 | 218, 219 | 199, 200 | 214, 215 | 182, 183 | 185, 186 |
| 1 the one `debug()` | 1428 | 1322 | 1651 | 1702 | 1610 | 1591 | 1400 |
| 4, 5 gate table | 116-132 | 144-157 | 167-181 | 143-164 | 163-178 | 133-145 | 126-148 |
| 6 "none of these" | 81, 89 | 1224, 1228 | 40 | 45 | 42 | 50, 106 | 50, 87, 110 |
| 10 cogs | 145-148 | 168-173 | 192-198 | 178-181 | 192-197 | 157-163 | 162-167 |
| 13 last two lines | 281, 285 | 341, 345 | 379, 383 | 356, 360 | 351, 355 | 300, 304 | 351, 355 |

Rule 2: all are ASCII, at most 118 columns, with every header section; every line number in the seven arm tables is right. Rule 9:
twins are in BV-41 `:133-136`, BV-42 `:113-125` and BV-44 `:154-155`; BV-43 `:168` and BV-46 `:152` say why they need none. Rule
14: no outcome name carries an expected answer. Rule 15: no task id or review history; finding 4 is the one exception.

## Final builds (`pnut-ts -d` 1.55.13, on copies; each identical by `cmp` to the `.bin` in `tests/`)

| Program | `.bin` bytes | md5 |
|---|---|---|
| BV-40 | 23,959 | `9f6e9c53994fa67b364117d20ed3103c` |
| BV-41 | 20,095 | `9a9728fa1e451fa2e0d1b5ffa8552f27` |
| BV-42 | 22,987 | `ee585bae15853bf50e1bf7fd94903067` |
| BV-43 | 23,875 | `48748d6b791e1ef554964ffb5c140895` |
| BV-44 | 21,991 | `b7c394571a5ad5119c387e43ea7dbf93` |
| BV-45 | 23,211 | `b47f7d6f8d3dfeb7b577e357a7760c0c` |
| BV-46 | 20,023 | `2a85e0fce01f682722bf6edc9b3b621c` |

A build of any other size was not audited.

## Not checked

Silicon. The per-program clock traces and the emulations in the reviews. BV-45's off-chip tables and hashes. The run times and
worst-case log sizes, which are estimates. The bodies of EF-057 and EF-184: only their headings were read, and no gate rests on
them. The runner was read, not run. What the board's flash image does with the pins before each download.

## Closing note (2026-12-26, by the campaign's arbiter)

All six optional findings are done, before the run. 1 and 2: closing notes in `BV-41.md`, `BV-42.md` and `BV-44.md`. 3: the names
are in the three design records. 4: `BV-41:28` now only names the open question; no line moved. 5: 0.82. 6: the run sheet gives the
full folder. The source changes are comments: BV-41 and BV-46 were compiled again and are the builds in the table above. The
runner's stub suite was run: 183 passed, 0 failed.
