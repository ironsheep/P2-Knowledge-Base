# Source Errata — where our sources are wrong, and what we established instead

> Backing doc **#5** of the ingestion set (README dashboard · `AUTHORITATIVE-SOURCES` ·
> `DOCUMENT-LINEAGE` · `KNOWLEDGE-GAPS` · **this**). Standing register, created 2026-08-25.
>
> **Next erratum ID: `E-069`**

## What this register is for

**A source says something wrong. We research it. What we establish becomes a trusted fact —
citable, and the thing the KB and the manuals are built on.** All three stages live in one row, so
the chain from *"the guide is wrong"* to *"here is what is true, and here is why"* never sits in
someone's head or in a closed conversation.

**An erratum is not a complaint, it is the start of a fact.** The value is not in cataloguing
Parallax's mistakes — it is that each one forces a question to be settled, and a settled question
outlives the document that got it wrong.

Three registers, three questions. **The test: if Parallax fixed their document tomorrow, would this
entry disappear?** Yes → erratum. No → our correction, or a gap.

| Register | Answers | Disposition |
|---|---|---|
| `operations/P2KB-CORRECTION-FINDINGS.md` | what is wrong in **our** shipped KB | fix it here |
| `KNOWLEDGE-GAPS.md` | what **no source** tells us | fill it, or ask an expert |
| **this** | what a **source document** gets wrong | **research it; record what is true** |

## Every entry cites all sides, in each document's own terms

An entry is only useful if you can **open the actual document and point at the sentence**. So each
one carries a **competing-claims table**: every side, with

- the **document and edition**,
- **where it lives in that document** — the section heading, table, or page a reader can navigate
  to. This is the locator to quote when confirming with Parallax;
- the **verbatim sentence**;
- our **extraction locator** (`file:line`), which is *ours*, for re-verification only — never quote
  it outside this project.

Where a claim has no navigable locator (OCR text with no headings), that is said, so nobody
presents a guess as a citation.

## Lifecycle

```
OPEN  ──►  RESEARCHING  ──►  RESOLVED   the fact is established; cite E-NNN
                         └►  GAP        not settleable from what we hold; what would settle it is
                                        named, and it also lands in KNOWLEDGE-GAPS Part B
```

**`RESOLVED` carries OUR FINDING** — one statement of what is true, with the evidence behind it.
That statement is a trusted fact and may be cited in shipped YAML and manual prose as
`SOURCE-ERRATA.md E-NNN`, the way an empirical result is cited as `EF-NNN`.

**Where it sits in the authority order.** A resolved erratum is **adjudication, not a new primary
source.** It ranks by the evidence behind it, never above it:

- settled on the **bench** → it is an empirical finding. Record it in `P2-EMPIRICAL-FINDINGS.md` as
  `EF-NNN`; this row cites that rather than becoming a second home for the same fact.
- settled by **another Parallax document**, or by **the document contradicting itself** → cite the
  documentary source; this row records the adjudication and why the outlier loses.
- settled by **`pnut-ts`** → legality only, never semantics.

`E-NNN` is a **pointer with the reasoning attached**, and the reasoning is the part that exists
nowhere else. It is never licence to state a fact no evidence supports — that is a `GAP`.

## Rules

- **Never edit an ingested source to "fix" an erratum.** The capture is evidence; editing it
  rewrites the basis of every finding that cites it.
- **Distinguish OUR extraction defect from THEIR document defect.** Check the **original capture**,
  not the derived summary — E-006 was filed only after confirming the contradiction is verbatim in
  the 2020-edition text.
- **`Reached our KB?` is mandatory** — follows / diverges / never carried. That column is the map of
  where this project knowingly departs from Parallax.
- **A row closes on `RESOLVED`, not on "reported".** If a later edition fixes the document, note it;
  that triggers a re-ingestion check.
- **`OUR FINDING` is one statement, not a discussion.** If it needs hedging, it is not resolved.

---

## Index

| # | Document | In one line | Reached our KB? | State |
|---|---|---|---|---|
| E-001 | P2 Hardware Manual | `COGATN` constant lost its `%` and does not assemble | never carried | `RESOLVED` |
| E-002 | P2 Hardware Manual | `ROLBYTE y,x` — no such two-operand form | never carried | `RESOLVED` |
| E-003 | P2 Hardware Manual | VCO "kept within 350 MHz" contradicts its own PLL Example | follows the majority | `RESOLVED` |
| E-004 | #64013 RTC Add-on Guide | pull-up mislabel, prescribed in input mode where it cannot work | diverged; **KB fixed 2026-08-25** | `RESOLVED` |
| E-005 | #64000 Eval Board Rev C Guide | §18 reverses the SPI/SD pin directions | never carried | `RESOLVED` |
| E-006 | #64006 Eval Add-on Guide | button "active-high" *and* "driven low when asserted" — **a misreading of ours: the guide is self-consistent** (2026-11-13) | follows (the KB's "pressed = high" stands) | `RESOLVED` |
| E-007 | Hardware Manual vs Datasheet | clock limits — recommended-use vs absolute-limit framing | follows, unlabelled | `RESOLVED` |
| E-008 | #64010 Universal Motor Driver Guide | pin-definitions table duplicates channel X on offsets 9/8 and omits channel U | never carried | `RESOLVED` |
| E-009 | #64000 Eval Board Rev C Guide | board size printed as "3.55″ × 3.55″ (90 x 90 cm)" — the metric unit is wrong | never carried | `RESOLVED` |
| E-010 | P2 Edge Module (#P2-EC) v3.0 **and** P2-EC32MB Rev B v2.0 | "have I/O pin **pull-ups** activated" — the P2 has none; they are drive strengths, live only with DIR high | diverges (fixed 2026-08-26) | `RESOLVED` |
| E-017 | P2 Datasheet 2022/11/01 | `COGATN` operand width: its prose says **lower 8 bits / 8 strobes**, its own instruction table says **D[15:0]**, and the Silicon Doc says **16** | matches the datasheet prose | `CONFIRMED` |
| E-011 | Spin2 Documentation v55 | the LOGIC capture example says the streamer does an **RFBYTE** to save captured data; a capture mode does a **WFBYTE** | never carried | `RESOLVED` |
| E-012 | P2 Documentation v35 (Rev B/C) | the hub-address operand list omits **RDLUT/WRLUT**, which its own encoding table gives `S/#/PTRx` | never carried | `CONFIRMED` |
| E-013 | P2 Documentation v35 (Rev B/C) | *"in every mode, the three %ppp bits"* — its own four-pin input block uses **%pppp in D[22:19]** | see entry | `CONFIRMED` |
| E-014 | P2 Documentation v35 (Rev B/C) | the booter description omits **microSD boot**, which the Hardware Manual documents with a pin table | follows the better sources | `CONFIRMED` |
| E-015 | P2 Documentation v35 (Rev B/C) | **KNOWN SILICON BUGS** omits the RDFAST readiness hazards that EF-073 and EF-074 measure; the document's own review thread raises it, and the designer's reply there is a hint | the hazard is carried (the no-wait RDFAST errata); the thread itself is not cited (corrected 2026-11-13) | `CONFIRMED` |
| E-016 | PASM2 Manual 2022-11-01 | **ADDS** prose says C is *signed overflow*; its own table on the same page says *sign of (D + S)* — **sibling sweep done 2026-08-27**: same defect in `SUBS`, `ADDSX`, `SUBSX`; `SUM*` (4) and `CMPS`/`CMPSX` clean | diverges deliberately on ADDS/SUBS · **ADDSX + SUBSX copied the wrong sentence** → corrections register | `CONFIRMED` |
| E-018 | Spin2 Documentation v55 | the operator table's `//` row gives the term as **`x // 7`**; every other binary row uses `x <op> y` | never carried | `CONFIRMED` |
| E-019 | Spin2 Documentation v55 | NEXT/QUIT levels: the REPEAT section says **1..16, default 1 = the current level**; the version history says **1..15, `NEXT 1` = the 1st-outer level** | follows the history (and the compiler) | `CONFIRMED` |
| E-020 | Spin2 Documentation v55 | symbol names "up to **32** characters"; the compiler rejects **31** (CP-001) | followed the source in `identifier-rules.yaml`, `pasm-labels.yaml` (S-251); now teach 30 | `CONFIRMED` |
| E-021 | Spin2 Documentation v55 | the operator table lists `var\x` as an assign (statement) form; the compiler accepts it only as a term (CP-002) | never carried | `CONFIRMED` |
| E-022 | Spin2 Documentation v55 | unknown escapes in `@\"..."` "passed verbatim"; the compiler rejects them (CP-003) | followed the source in `escape-strings.yaml` (S-345); now teaches the rejection | `CONFIRMED` |
| E-023 | Spin2 Documentation v55 | PASM DEBUG() "can output … C/Z flags", `C_Z` "useful in PASM code"; the compiler rejects `C_Z` in PASM (CP-004) | never carried as code | `CONFIRMED` |
| E-024 | PASM2 Manual 2022-11-01 **and** P2 Documentation v35 (Rev B/C) | the POLLQMT clearing list names **WAITQMT**, which does not exist (the Silicon Doc's own text says so at one place and lists it at another); the manual's sentence also names the **pin-pattern-detected** flag where the QMT flag is meant | follows the Silicon Doc's "no WAITQMT"; notes the other wording | `CONFIRMED` |
| E-025 | P2 Documentation v35 (Rev B/C) | the PRNG-seeding example writes `SETB x,#31`; SETB is not a PASM2 instruction and the assembler refuses it (CP-039) | diverges: the KB example uses `BITH` | `CONFIRMED` |
| E-026 | P2 Documentation v35 (Rev B/C) | the encoding-key table's R legend says **0 = relative, 1 = absolute**; the same document's branch text, the instruction CSV and the assembler (CP-036) all say **R = 1 relative** | follows the CSV and the assembler | `CONFIRMED` |
| E-027 | P2 Documentation v35 (Rev B/C) | the LOCKREL encoding is printed `00L`; its own syntax (`{WC}`), its LOCKTRY row and the instruction CSV give `C0L` | follows the CSV (`lockrel.yaml`); `locks.yaml` copied `00L` and now reads `C0L` | `CONFIRMED` |
| E-028 | P2 Documentation v35 (Rev B/C) | ORG "Defaults to `$000,$200`"; Spin2 v55 and the assembler give the default cog limit **`$1F8`** | follows `$1F8` | `CONFIRMED` |
| E-029 | P2 Documentation v35 (Rev B/C) | the booter prose runs the SPI program at once on a **P60** pull-up, and the loader-preemption sentence names the same P60 pull-up; the document's own Table 36, the Hardware Manual and the ROM booter make fast boot a **P59 pull-down** | follows the table and the booter | `CONFIRMED` |
| E-030 | P2 Hardware Manual | the serial loader's line format says the signal "should be inverted … data bits are high for 0"; the Silicon Doc, the loader's receive configuration and its autobaud pattern are plain non-inverted 8-N-1 | diverges deliberately (`serial_loader.yaml` copied it until «#459») | `CONFIRMED` |
| E-031 | Spin2 Documentation v55 | the DAT Cog-exec example gives `ORG $100` a default cog limit of **`$1F8`**; the assembler gives `$200` (CP-045) | follows the assembler (`org.yaml`) | `CONFIRMED` |
| E-032 | P2 Documentation v35 (Rev B/C) | the XZERO paragraph gives the ~1/3 NCO fraction as **`%5555_5555`**; the same section's SETXFRQ table gives 1/3 as **`$2AAA_AAAA+1`** | follows the table (`xzero.yaml`) | `CONFIRMED` |
| E-033 | #64006 Eval Add-on Guide (v1.1 and v2.0) | the Rev B 5V shunt note sits in the **Serial Host** section; the v1.1 Revision History says it was added for the **Serial Device** board | follows the body (`addon-serial-host.yaml`) | `CONFIRMED` |
| E-034 | Propeller 2 Documentation v35 **against** P2 Datasheet and PASM2 Manual | COGINIT's S: *"This 32-bit value will be written into the target cog's PTRB register"* against *"S[19:0] sets hub startup address and PTRB of cog"* | serves one side in `cog_state.yaml`, "differ" in `cog.yaml` and `coginit.yaml` | `CONFIRMED` |
| E-035 | Propeller 2 Documentation v35 **against** Hardware Manual and P2 Datasheet | the first instruction after a branch takes **at least four** clocks against **at least five** | serves "at least four", names the five | `CONFIRMED` |
| E-036 | PASM2 Manual (CALLA / CALLB page) **against** its own and the Datasheet's table | the extra clock on CALLA/CALLB is for a target that **isn't long-aligned**, against *"+1 if crosses hub long"* | serves the table's rule, names the target-alignment one | `CONFIRMED` |
| E-037 | Propeller 2 Documentation v35 **against** P2 Hardware Manual | the USB receiver status word: bit [6] at **SE0 > 2** against **> 3** bit periods, and bits [3]–[0] defined as steady state / SE0 / K / J against SE1 / SE0 / K / J with different set times | serves the Silicon Doc's bits, names the manual's | `CONFIRMED` |
| E-038 | Propeller 2 Documentation v35 **against** P2 Hardware Manual | the `%TT` table's DAC-mode rows (`%00001`…`%00011`): *"OUT enables ADC in DAC_MODE"* against *"OUT enables DAC in DAC_MODE"* | follows the Silicon Doc's ADC wording; the served erratum E6 covers the DAC-noise mode only (F-696) | `CONFIRMED` |
| E-039 | Propeller 2 Documentation v35 **and** PASM2 Manual | GETXACC is described as capturing into holding registers and **clearing** | diverges: `getxacc.yaml` serves the measured behaviour; `cog_state.yaml:397` still says "clears X and Y" | `CONFIRMED` |
| E-040 | Propeller 2 Documentation v35 **and** P2 Hardware Manual **against** ROM Booter v33_01j | the boot-pattern tables mark P60 *ignored* on the flash rows; after a failed flash boot the ROM tests P60 and a pull-up starts the microSD boot | follows the tables in `boot-pattern-selection.yaml`'s rows, diverges in its own prose (F-721) | `CONFIRMED` |
| E-041 | PASM2 Manual **against** Propeller 2 Documentation v35 and the instruction CSV | JNCT3's opcode row repeats JNCT1's Dest `000010001`; the others give `000010011` | diverges: `jnct3.yaml` serves `000010011`, notes the variant | `CONFIRMED` |
| E-042 | PASM2 Manual **against** Propeller 2 Documentation v35 and the instruction CSV | DIRZ / DIRNZ printed with FX `CZI`; every other source and DIRx row gives `CZL` | diverges: `dirz.yaml` / `dirnz.yaml` serve `CZL`, note the variant | `CONFIRMED` |
| E-043 | PASM2 Manual (IN BRIEF) **against** its own ALTx pattern, the CSV and the Silicon Doc | ALTB's two-operand syntax printed twice, the one-operand `ALTB D` missing | never carried | `CONFIRMED` |
| E-044 | PASM2 Manual Conditions table **against** its own encodings and the CSV | `IF_NOT_00` (`%1110`) described as "C clear and Z clear"; `IF_NC_OR_NZ`'s parenthesis reads "C = 1" | never carried | `CONFIRMED` |
| E-045 | P2 Spec Sheet (10/13/2021) **against** P2 Datasheet (2022/11/01) | the DAC's 3 ns paired with 75 ohm against the Datasheet's 120-ohm (3ns); 75 Ω is the Datasheet's separate 2.0 V mode | never carried (KB serves the Datasheet's pairing) | `CONFIRMED` |
| E-046 | Propeller 2 Documentation v35 **against itself** | `ZCONT` for `XCONT` (events 10, 11) and `SETXFREQ` for `SETXFRQ` (the Goertzel note) | never carried | `CONFIRMED` |
| E-047 | Propeller 2 Documentation v35 **against itself** | eight CORDIC prose lines print `D/#,S,#`; its QMUL line and encoding table give `D/#,S/#` | never carried | `CONFIRMED` |
| E-048 | P2 Edge Mini Breakout (#64019) guide **against itself** | §6 says all 64 I/O pins reach an accessory header (and a figure shows a P48-P55 header); the guide's overview, features and drawings give 40 pins on five headers | follows the right statements (40 pins) | `CONFIRMED` |
| E-049 | Propeller 2 Documentation v35 and PASM2 Manual **against** EF-193/194 | the PAT event flag "set whenever" the condition holds; set on entry into it | follows the documents (F-685) | `CONFIRMED` |
| E-050 | Propeller 2 Documentation v35 and PASM2 Manual **against** EF-195/196 | the XMT flag "set whenever … ready" and "established by XINIT/…"; an idle empty streamer or a lone XINIT does not set it | follows the documents (F-686) | `CONFIRMED` |
| E-051 | Propeller 2 Documentation v35 **against** EF-202 | `$1F8..$1FF` "cannot be transferred … via SETQ+WRLONG/WMLONG"; values reach the hub for six | follows the document (F-689) | `CONFIRMED` |
| E-052 | Propeller 2 Documentation v35 **against itself**, with EF-157 | "Interrupts will be ignored during REP looping" against the pending-branch conditions | serves both (F-661) | `CONFIRMED` |
| E-053 | Propeller 2 Documentation v35 **against** P2 Hardware Manual, with EF-249/250 | the USB upper pin's IN after DIRH: wait-for-IN against write-first | serves the wait rule (F-715) | `CONFIRMED` |
| E-054 | Propeller 2 Documentation v35 **against itself** | `WXPN` for `WXPIN` in the USB baud example | never carried | `CONFIRMED` |
| E-055 | P2 Hardware Manual **against** Propeller 2 Documentation v35, with EF-093 | a live WRPIN between USB drive and sniffer without reset, against "configure only with DIR low" | follows the Hardware Manual, cites the bench | `CONFIRMED` |
| E-056 | instruction CSV, Datasheet, PASM2 Manual **against** Propeller 2 Documentation v35, with EF-112 | TRGINT1..3 "regardless of STALLI mode" read as the branch (see RD-6) | diverges (serves the held branch) | `CONFIRMED` |
| E-057 | Spin2 v55 **against** the v55 interpreter, with EF-120 | COGSPIN/COGINIT "-1 = no cog free"; returns `$8000_000F` | diverges | `CONFIRMED` |
| E-058 | instruction CSV, Datasheet, PASM2 Manual **against** Propeller 2 Documentation v35, with EF-122/166 | SKIPF in hub exec `ILLEGAL` against "reverts to SKIP behavior" | serves the measured behaviour | `CONFIRMED` |
| E-059 | PASM2 Manual, with EF-136 | `##Label` S-branch offset "added to PC as-is" in cog execution; the assembled backward form does not reach | partly (F-669) | `CONFIRMED` |
| E-060 | instruction CSV, Datasheet, PASM2 Manual, with EF-168 | XORO32 named "xoroshiro32+"; the chip computes "++" | follows the documents (F-651) | `CONFIRMED` |
| E-061 | Propeller 2 Documentation v35 **against itself**, with EF-197 | XZERO/XCONT "wait for the prior command's last clock cycle" against the command buffer | follows the document (F-687) | `CONFIRMED` |
| E-062 | Propeller 2 Documentation v35 **against** P2 Hardware Manual, with EF-238 | starting USB: one WRPIN for both pins against one per pin (both work as tested) | serves one, names the other (F-713) | `CONFIRMED` |
| E-063 | Spin2 v55 **against** Propeller 2 Documentation v35, with EF-085 | a condition on the DEBUG BRK "has no effect"; it gates the code | diverges | `CONFIRMED` |
| E-064 | Spin2 v55, with EF-025 (PNut) | TERM default pairs name GREEN; the default green is `$00FF00` | diverges | `CONFIRMED` |
| E-065 | Spin2 v55, with EF-027 (PNut) | LOGIC SAMPLES / SPACING / LINESIZE ranges and LINESIZE default | diverges | `CONFIRMED` |
| E-066 | Spin2 v55, with EF-030 (PNut) | SCOPE SIZE default printed `255, 256` | diverges | `CONFIRMED` |
| E-067 | Spin2 v55, with EF-031 (PNut) | PLOT TEXTSTYLE vertical justification reversed | diverges | `CONFIRMED` |
| E-068 | Spin2 v55, with EF-052 (PNut) | BITMAP Feeding `RATE -1` at run time freezes the display | diverges | `CONFIRMED` |

---

## E-001 — `COGATN` constant lost its `%` · `RESOLVED`

> **Corroborated across documents 2026-08-26 (pasm2-manual DOCX ingestion).** The **PASM2 Manual**
> prints the same example CORRECTLY — `COGATN   #%00100010   'Get attention of cogs 1 and 5`
> (`sources/pasm2-manual/pasm2-manual-text.txt:1854`), with the `%` present. Two Parallax documents,
> the same construct, one with the binary signifier and one without: that settles it as a **typo in
> the Hardware Manual**, not an alternative notation. (Reviewer comment [1] in the PASM2 DOCX,
> Wuerfel21 2022-11-09, is anchored to that very `%` — *"missing the binary literal signifier"* —
> suggesting the same defect was caught and fixed there.)

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Hardware Manual**, 2022-11-01 | §**Cog Attention** (Heading 2) | `COGATN   #00001100` — commented *"Get attention of cogs 2 and 3"* | `sources/p2-hardware-manual/p2-hardware-manual-text.txt:481` (section) |
| Against | **`pnut-ts` v1.55.3** | assembling the line as printed | *Constant must be from 0 to 511 (m130)* | — |

**OUR FINDING.** The intended constant is **`%00001100`** (bits 2 and 3 = 12), matching the code's
own comment. As printed, `#00001100` is **decimal 1,100** and out of range. **A `%` is missing.**

**Evidence tier:** `pnut-ts` legality. Confirmed verbatim in the DOCX `word/document.xml`, so it is
the document's defect and not an extraction artifact. · **Reached our KB?** Never carried.

## E-002 — `ROLBYTE y,x` has no legal form · `RESOLVED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Hardware Manual**, 2022-11-01 | §**SCOPE Data Pipe** (Heading 4) — 4 occurrences | `ROLBYTE y,x` | `p2-hardware-manual-text.txt:1460` (section) |
| Against | **P2 Instructions v35** | rows 94 / 95 | the only forms are `ROLBYTE D,{#}S,#N` and the `ALTGB`-alias `ROLBYTE D` | — |
| Against | **`pnut-ts` v1.55.3** | assembling the 2-operand form | *Expected ","* | — |

**OUR FINDING.** The intended form is **`ROLBYTE y,x,#0`** — fixed by the block's own comments
(*"rotate pinN byte into y"*, reading the `RDPIN` lower byte).

**Evidence tier:** `pnut-ts` legality + the instruction table. Verbatim in `word/document.xml`. ·
**Reached our KB?** Never carried.

## E-003 — the VCO note contradicts the manual's own PLL Example · `RESOLVED`

**This is the strongest kind to raise: the document disagrees with itself, and the other two
Parallax documents side against the outlier.**

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| **Outlier** | **P2 Hardware Manual**, 2022-11-01 | **Table 10**, the `%MMMMMMMMMM` row of the `HUBSET ##%0000_000E_DDDD_DDMM_MMMM_MMMM_PPPP_CCSS 'set clock mode` table | *"The VCO frequency should be kept within 100 MHz to **350 MHz**."* | `p2-hardware-manual-text.txt:574` |
| **Same manual** | **P2 Hardware Manual**, 2022-11-01 | §**PLL Example** (Heading 3) | *"The PLL's VCO is designed to run between 100 MHz and **200 MHz** and should be kept within that range."* | `:603` |
| Agrees | **P2 Datasheet** (P2X8C4M64P), 2022-11-01 | **p.18** | *"…frequency should be kept within 100 MHz to **200 MHz**."* | `p2-datasheet-text.txt:793` |
| Agrees | **P2 Datasheet**, 2022-11-01 | **p.19**, §PLL Example | *"…designed to run between 100 MHz and **200 MHz** and should be kept within that range."* | `:850` |
| Agrees | **Propeller 2 Documentation** v35 Rev B/C | §**PLL Example** | same sentence, **200 MHz** | `silicon-doc/p2-documentation.txt:6233` |
| Context | **Propeller 2 Documentation** v35 Rev B/C | the `%PPPP` row, immediately after | *"For fastest **overclocking**, the PLL can be pushed to 350 MHz using the 'VCO / 1' mode (%PPPP = 15)."* | — |

**OUR FINDING.** The recommended VCO range is **100–200 MHz**. **350 MHz is the VCO/1 overclock
ceiling, not a recommendation** — the manual's Table 10 note substituted the ceiling into the
recommendation sentence. (Spin2 v51's clock solver also carries 350 MHz as its *upper bound*, which
is a third context in which the number is legitimate.)

**Evidence tier:** self-contradiction — needs no external authority — corroborated by two other
Parallax documents, each stating it twice. · **Reached our KB?** Follows the 100–200 MHz majority.

## E-004 — the pull-up mislabel, in a Parallax guide, prescribed where it cannot work · `RESOLVED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **#64013 P2 RTC Add-on Board Guide**, v1.0 | §**Code Tip** (under *"The SCL, INT and CLKOUT functions share a single IO pin"*) | *"To use the I2C SCL function, set the I2C **output mode** to use **3.3 k-ohm pull-up**."* and *"…set the P2 Smartpin (or equivalent) **input mode** to **150 k-ohm pull-up**."* | `sources/P2-RTC-Add-on/P2-RTC-Add-on-text.txt:74-77` |
| Against | **Spin2 v55** built-in symbols table | the `P_HIGH_150K` row | *"Drive high 150kΩ"* — a **drive strength**, not a resistor | `sources/spin2-v55/spin2-v55-text.txt:1505` |
| Against | **P2 Datasheet**, 2022-11-01 | **p.24**, Pin Mode legend | *"DIR = direction bit; 0: input (float), 1: output (drive)"* | `p2-datasheet-text.txt:1144` |
| Against (mechanism, incidental) | **P2-EMPIRICAL-FINDINGS** | **EF-063 / EF-064** | *"P8..P31 held at a 15 kΩ low with `DIR` **high**"* — real silicon, so the drive-with-DIR-high mechanism demonstrably works. ⚠️ **These are NOT pull-up findings.** EF-063 certifies jumper continuity; EF-064 establishes streamer pin placement. The weak drive is their **rig apparatus**, not their subject, and the ledger holds **no** dedicated drive-strength finding. Corroboration, never the authority. | `external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md:827,840` |

**OUR FINDING.** Wrong twice. **(1) The P2 has no pull-up resistors** — `P_HIGH_150K` selects a
150 kΩ *drive strength*. **(2) Input mode means `DIR` low, and a drive selection is inactive while
the pin is an input**, so the second tip cannot work on its own terms. The working form is
`P_HIGH_150K` with **DIR high**.

**Evidence tier:** empirical (strongest), corroborated documentarily. · **Reached our KB?**
**Diverged; fixed 2026-08-25 by «#307».** `deliverables/ai/P2/hardware/addon-rtc.yaml`
`pin_mode_tip` no longer repeats the guide. It is now a map carrying (a) the board fact — SCL, INT
and CLKOUT share the single +0 pin, so only one can be in use at a time; (b) the working P2-side
mechanism — **`P_HIGH_150K` with `DIR` HIGH**, so the pin drives high through 150 kΩ, weak enough
for the RTC's open-drain output to pull low while `IN` still reports the pin state; and (c) an
explicit `do_not_copy_the_guides_wording` key quoting the guide's *"input mode to 150 k-ohm
pull-up"* and stating both errors, pointing here. The same block also records a **second, milder
mismatch this fix surfaced**: the Code Tip's companion *"3.3 k-ohm pull-up"* for SCL names a value
the P2 drive ladder does not carry at all — its drive-high rungs are FAST (30 mA), 1.5 kΩ, 15 kΩ,
150 kΩ, 1 mA, 100 µA, 10 µA and float (`sources/spin2-v55/spin2-v55-text.txt:1500-1509`) — and it
carries a GAP: the #64013 guide does not say whether the RTC board provides its own SDA/SCL
pull-ups, and no ingested source does either; the board schematic would settle it. Two prose
mentions of the driver library's "3.3K pull-up" setting elsewhere in the same file were relabelled
so they cannot be read as a P2 capability. Filed to the corrections register as part of **F-353**.

## E-005 — §18 reverses the SPI/SD pin directions · `RESOLVED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **#64000 P2 Eval Board Rev C Guide** | **§18** | states the P58/P59 directions the other way round | — |
| Against | **P2 boot ROM listing** v33_01j | the pin-equate block | `spi_di = 59 (also sd_di)` · `spi_do = 58 (also sd_do)` | `sources/rom-booter/rom_booter_v33_01j.lst:135-138` |
| Against | **Propeller 2 Documentation** v35 Rev B/C | the boot-pattern table | agrees on P58/P59, and shows both `CSn (input)` and `CLK (input)` roles per boot source | `silicon-doc/p2-documentation.txt:9281-9302` |

**OUR FINDING.** **P58 = MISO** (card DO → P2 input); **P59 = MOSI** (card DI ← P2 output).
**Never cite §18 for these directions.**

> 🔴 **And do not carry a companion error while fixing this one.** P58/P59 hold their roles across
> both boot sources, but **P60 and P61 SWAP** depending on which one you are booting:
> **Flash SPI — P61 = CSn, P60 = CLK. SD — P61 = CLK, P60 = CSn.** The ROM booter states both in one
> line each: `spi_cs = 61  'also sd_ck` and `spi_ck = 60  'also sd_cs`
> (`rom_booter_v33_01j.lst:135-136`). Our KB has this right at
> `deliverables/ai/P2/architecture/boot-rom/boot-pattern-selection.yaml:84`. **An earlier draft of
> this very entry stated "P61 = CLK, P60 = CSn" flatly — which is the SD case written as though it
> were universal.** Same trap as the DI/DO note below, one pin pair over.

> *An apparent conflict here dissolved once **DI/DO ≡ MOSI/MISO** was recognised — SD-card
> vocabulary and SPI vocabulary naming the same two wires from opposite ends. It had been filed as
> needing a schematic or the bench; it needed neither. **Look for the vocabulary key before
> escalating a two-source conflict.***

**Evidence tier:** the ROM booter is the authority that actually runs. · **Reached our KB?** Never
carried — the KB was already correct and stands unchanged.

## E-006 — "active-high" and "driven low when asserted", in one sentence · `RESOLVED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **#64006 P2 Eval Add-on Boards Guide**, 2020 ed. | the **Control accessory board** description (*"The Control accessory board includes four push-buttons and four blue LEDs"*). ⚠️ **No navigable heading in the capture — OCR text.** Cite by the paragraph text. | *"Each **active-high** push-button has a 470 Ω series resistor to allow the I/O pin to be **driven low** while the button is asserted."* | `sources/p2-eval-add-on-boards/p2-eval-add-on-boards-2020-edition-ocr-text.txt:45` |
| Same guide | **#64006 …Guide**, 2020 ed. | next paragraph | *"The LEDs are active-high…"* — so the guide does use the term precisely elsewhere | `:47` |
| Same guide | **#64006 …Guide**, 2020 ed. | the Control board's I/O-pin table, offsets 4–7 | *"Tactile push switch with 470 Q series resistor, active high."* (four rows) | `:56-59` |
| Our KB says | `hardware/addon-control-board.yaml` | — | *"the I/O pin **reads high** while the button is pressed"* | — |

> **History — the entry as filed 2026-08-25, state `RESEARCHING` (kept; superseded below).**
> **OUR FINDING — NOT YET ESTABLISHED.** The two halves cannot both be true, and **which one holds
> decides whether generated code tests for high or low.** Our KB resolved it opposite to the guide's
> mechanical description.
> **Evidence tier:** self-contradiction confirmed verbatim in the **original** capture — not
> introduced by our summarisation. Nothing yet settles which half is right. · **Reached our KB?**
> ⚠️ Diverges. · **See Part B.**

**Resolved 2026-11-13 as a misreading of ours.** The guide is self-consistent. *"active-high"*
(the button's own polarity, repeated at `:56-59`) and *"to allow the I/O pin to be **driven low**
while the button is asserted"* do not contradict: the second is a permission — the 470 Ω lets the P2
drive the pin low as an output while the button is held — and says nothing about the level the pin
reads. The apparent contradiction came from our own extraction, which paraphrased the sentence as
*"so the I/O pin **is driven low** while the button is asserted"*, turning the permission into a
statement of the level (`sources/p2-eval-add-on-boards/boards/addon-control-64006a.md` before its
re-extraction, corrections register F-344; the re-extraction of 2026-11-10 found the guide's sentence
word for word the same in both editions, and the extraction now quotes it verbatim). So the history
paragraph's *"the two halves cannot both be true"* is withdrawn.

**OUR FINDING.** There is no conflict in the guide. The KB's *"pressed = high"* follows the guide's
*"active-high"* and stands. **Not established, and not claimed:** the level the pin reads while the
button is *released* — no source states it (no pull-down, pull-up or float is named in either edition
and no schematic is held), so the weak-low drive recipe the KB served for it is unproven advice, not a
fact; its removal and the released-state gap are the evidence-trust sprint's Phase 2 work
(`engineering/planning/P2KB-EVIDENCE-TRUST-SPRINT-PLAN.md` open question 1 and 6).

**Evidence tier:** the guide's text, both editions, read in the original capture; **no bench** (the
Control-board run was dropped by Stephen's answer to question 6, 2026-11-10). The resolution is a
re-reading of the sentence, not a measurement. · **Reached our KB?** **Follows** — the KB's
polarity matches the guide; nothing to correct there. That the board reads high when pressed is
untested on hardware and rests on the guide's *"active-high"* (`:45`) and *"active high"* (`:56-59`).

## E-007 — clock limits: a framing difference, not an error · `RESOLVED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| Framing A | **P2 Hardware Manual**, 2022-11-01 | §**Specifications** (Heading 2) | *"10 – 20 MHz crystal (P2 Clock PLL enabled) or 0 to 180 MHz (nominal) clock oscillator"* | `p2-hardware-manual-text.txt:195` (section) |
| Framing B | **P2 Datasheet**, 2022-11-01 | **p.48**, §AC Characteristics | Crystal (XI–XO) **1 / 50 MHz**; Direct drive (into XI) **DC / 200 MHz**; PLL **3.33 / 320 MHz** | `p2-datasheet-text.txt:2188` |

**OUR FINDING.** **Not an error.** The manual states **recommended use**; the datasheet states
**absolute limits**. Both are correct, and a reader taking either as "the range" is misled. **The KB
must label which framing it quotes.** Both agree on **180 MHz @ 105 °C nominal system clock**, so
only the *input* limits need the label.

**Evidence tier:** both documents read directly; no contradiction once the framings are named. ·
**Reached our KB?** Follows — but unlabelled today.

## E-008 — the motor-driver pin table duplicates channel X and loses channel U · `RESOLVED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **#64010 Universal Motor Driver P2 Add-on Board Guide**, v2.0 (Rev B) | §**Pin Definitions for the P2 Dual Accessory Header Block 15–8** (p.10 table, last two rows) | pin **9** = `PWM_XH`, "PWM input for X channel High-side MOSFET driver"; pin **8** = `PWM_XL`, "…Low-side…" | `sources/p2-universal-motor-driver/p2-universal-motor-driver-text.txt:637-646` |
| Against (same document) | **#64010 …Guide**, v2.0 | §**1. Dual 2x6 way P2 Accessory Headers** (p.5 header pinout table) | the row reads `PWM_UH` &#124; 9 &#124; 8 &#124; `PWM_UL` | `sources/p2-universal-motor-driver/p2-universal-motor-driver-text.txt:238-244`; recovered table at `complete-p2-universal-motor-driver-content.md:143` |
| Against (same document) | **#64010 …Guide**, v2.0 | §**4. MOSFET Drivers** | *"One driver controls each of the 4 output channels labeled: U, V, W, X"* | `complete-p2-universal-motor-driver-content.md:164` |

**OUR FINDING.** **Offset +9 is `PWM_UH` and offset +8 is `PWM_UL`.** The board has four channels
and eight PWM pins; the p.10 table's last two rows repeat the X-channel labels from its first two
rows, which would leave channel **U** undocumented and channel X documented twice. The p.5 header
pinout is right.

> ⚠️ **This is the SOURCE's defect, not ours — and our own audit says otherwise.**
> `sources/p2-universal-motor-driver/p2-universal-motor-driver-complete-extraction-audit.md:45`
> records it as a *"docling table copy-error"*. It is not: the plain `pdftotext` text layer carries
> the same duplication (`…-text.txt:637-646`), so it is in the PDF. The audit reaches the right
> **answer** (use the U-channel values) for the wrong **reason**, and the reason matters — a
> docling artifact would be fixed by re-extracting, while a source defect never will be. The
> ingestion tree is evidence and was not edited; the ingestion head owns correcting that audit line.

**Evidence tier:** self-contradiction, confirmed in the original text layer as well as in the
recovered tables. · **Reached our KB?** Never carried — `hardware/addon-motor-driver.yaml`
`signal_map` was written from the p.5 pinout and records this erratum in a `pin_label_errata` key.

## E-009 — the eval board's own dimension line prints centimetres for millimetres · `RESOLVED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **#64000 Propeller 2 Eval Board Rev C Guide**, v2.0 (29/6/2020) | **p.2**, Key Specifications, *PCB dimensions* row | *"3.55″ × 3.55″ (90 x 90 cm)"* | `sources/p2-eval-board/complete-p2-eval-board-reference.md:62`, errata note at `:302-303` |
| Against (same document) | **#64000 …Guide**, v2.0 | **p.17**, PCB Dimensions drawing | overall width labelled **3.55 in**; the bottom-right chamfer is labelled **1.5748 in = 40.00 mm**, which fixes the drawing's unit scale | `sources/p2-eval-board/complete-p2-eval-board-reference.md:253-266` |

**OUR FINDING.** The board is **3.55 in × 3.55 in ≈ 90 mm × 90 mm**. The parenthetical unit on p.2
is wrong by a factor of ten; 90 cm would be a board nearly a metre across. **Quote the inch figure.**

**Evidence tier:** internal contradiction plus an in-document unit anchor (the 1.5748 in = 40.00 mm
label). · **Reached our KB?** Never carried — `hardware/p2-eval-board.yaml` `specifications.physical`
states the inch figure and carries a `dimensions_note` pointing here.

## E-010 — both Edge Module guides tell the reader to "activate I/O pin pull-ups" · `RESOLVED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Edge Module (#P2-EC) Product Guide**, v3.0 (2022-06-03) | §**7. LED Buffer** | *"In user code those pins could be driven high or low, or **have I/O pin pull-ups activated**, to control the LEDs without the high-impedance behavior."* | `sources/edge-standard-module/edge-standard-module-narrative.txt:266-267` |
| The claim (again) | **P2-EC32MB Edge Module Rev B Guide**, v2.0 (2022-05-23) | §**7. LED Buffer** | *"In user code those pins could be driven high or low, or **have I/O pin pull-ups activated**, to control the LEDs without the high-impedance behaviour."* | `sources/edge-32mb-module/edge-32mb-module-narrative.txt:313-314` |
| Against | **P2 Datasheet**, 2022-11-01 | **p.24**, (M) Pin Mode table + Pin Mode Legend | The whole field is enumerated — C, I, O, HHH, LLL — and **there is no bias-resistor selector among them**; `HHH`/`LLL` are drive strengths | `p2-datasheet-text.txt:1131-1147` |
| Against | **P2 Datasheet**, 2022-11-01 | **p.24**, Pin Mode Legend | *"DIR = direction bit; 0: input (float), 1: output (drive)"* — a drive selection is inactive while the pin is an input | `p2-datasheet-text.txt:1144` |
| Against | **Spin2 v55** built-in symbols table | the `P_HIGH_15K` row | *"Drive high 15kΩ"* — a **drive strength**, not a resistor | `sources/spin2-v55/spin2-v55-text.txt:1504` |

**OUR FINDING.** Same defect class as **E-004**, in two more Parallax guides. **The P2 has no
pull-up or pull-down resistors to activate.** What exists is a per-side **drive-strength** selector
— eight rungs from FAST through 1.5 kΩ / 15 kΩ / 150 kΩ / 1 mA / 100 µA / 10 µA to float, chosen
independently for the high side (`HHH`) and the low side (`LLL`) — and a selection is live **only
while the pin is driving**, i.e. `DIR` high. So the guide's phrasing offers a third option
("driven high or low, **or** pull-ups activated") where there are only two, and the alternative it
names is the first option under another name. The **substance** of the sentence is fine — you can
hold an Edge LED pin deterministically with a weak drive — and the working form is `P_HIGH_15K`
with `DIR` **high**, exactly the `weak_high` idiom at
`deliverables/ai/P2/architecture/pin-drive-configuration.yaml` `idioms.weak_high`.
(The line range recorded here on 2026-08-25, `:203-222`, had already drifted; that
block sits at `:210-230` today, which is why the key path replaces it.)

*Note the same guides get the neighbouring fact right:* they say the LED pins are *"not impacted by
the presence of the LEDs or **external** pull-up resistors"* — external ones, correctly. It is only
the P2-side capability that is misnamed.

**Evidence tier:** documentary, two agreeing Parallax sources against the guides. · **Reached our
KB?** **diverges (fixed 2026-08-26).**

*How it got in, and why nothing caught it.* Both
`deliverables/ai/P2/hardware/edge-standard-module.yaml` and
`deliverables/ai/P2/hardware/edge-32mb-module.yaml` ended their
`pin_mapping.led_pins.mechanism` with *"Drive the pins high or low (**or enable a pin
pull-up**) to control the LEDs deterministically."* — faithful ingestion of a wrong
sentence, and **re-written with the phrase intact** during the 2026-08-25 hardware
repair, which is how it survived a release that was looking for exactly this class.
It is **not** covered by F-321, whose applied sweep was scoped to `language/`; these
are `hardware/` files, and the phrase carries no `P_*` constant, so
`audit-constant-fidelity.py` cannot see it either. Routed to the corrections register
alongside **F-356**, which records the parallel manual-side survival of the same class.

**FIXED 2026-08-26.** The parenthetical is gone from both files — each
`led_pins.mechanism` now ends *"Drive the pins high or low to control the LEDs
deterministically."* — and each `led_pins` gained a
`do_not_copy_the_guides_wording:` key that quotes the guide's third option, states
that the P2 has no pull-up resistor to enable, and points at
`architecture/pin-drive-configuration.yaml` (`idioms.weak_high` / `idioms.weak_low`,
`drive_ladder.no_other_rungs`) rather than restating the ladder a second time. Same
shape as the E-004 repair in `hardware/addon-rtc.yaml`. Verify with
`grep -rn 'enable a pin pull-up' deliverables/ai/P2/` — it returned two hits before
the fix and returns none after.

## E-016 — the PASM2 Manual's ADDS prose says C is **signed overflow**; its own table on the same page says **sign of (D + S)** · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Assembly Language (PASM2) Manual**, 2022-11-01 | **ADDS**, Explanation paragraph | *"If the WC or WCZ effect is specified, the C flag is set (1) if the summation results in a **signed overflow (signed carry)**, or is cleared (0) if no overflow."* | `sources/pasm2-manual/pasm2-manual-text.txt:898` |
| Against (the same page) | same | **ADDS**, Table 8, `C Flag` column | **`sign of (D + S)`** | `sources/pasm2-manual/pasm2-manual-text.txt:893` |
| Raised by | reviewer comment **[0]**, Wuerfel21, 2022-11-15, anchored to that exact sentence | — | *"Incorrect, is WC is result sign bit"* | `word/comments.xml` id 0 |

**OUR FINDING.** **The reviewer is right and the manual contradicts itself within a dozen lines.**
The C flag on `ADDS` is the **true sign of the result** — the sign of `(D + S)` at full precision,
overflow-corrected — **not** a signed-overflow indicator. Those are different quantities: for
operands whose sum overflows the 32-bit signed range, the result's stored sign bit and the true sign
disagree, which is precisely why the distinction matters and precisely the case the prose gets
wrong. The manual's own `C Flag` column states the correct semantic.

**Evidence tier:** the document contradicts itself on the same page, and the table is the more
precise of the two statements. · **Reached our KB?** **DIVERGES — deliberately, and it was already
right before this ingestion.** `deliverables/ai/P2/language/pasm2/adds.yaml` states *"the C flag is
set to the true sign of the result — the sign of (D + S) at full precision (overflow-corrected)
(C=1 if negative, C=0 if non-negative). **C is NOT a signed-overflow indicator**"*, and its
`flags_affected.C` repeats the negation. **What was missing was not the fix but the record:** the
KB had quietly diverged from a Parallax document with nothing saying why, which is exactly the
divergence this register exists to map. Filed now so the next reader knows the difference is
intentional.

### Sibling sweep — **DONE 2026-08-27**. Seven instructions, three outcomes, and one of them is ours

The sweep this entry recorded as owed has run. Each instruction's **Explanation prose** was read
against **its own encoding table on the same page** in `sources/pasm2-manual/pasm2-manual-text.txt`,
and both against the shipped YAML.

**How the `SUM*` family was enumerated** — not from this entry's own list, which names no members.
Three independent enumerations, all agreeing on exactly **four**: the v35 instruction master table
(`sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:54-57` — the only
four rows whose mnemonic begins `SUM`), the Silicon Doc encoding table
(`sources/silicon-doc/silicon-doc-text.txt:5038-5041`), and the shipped set
(`deliverables/ai/P2/language/pasm2/sum{c,nc,z,nz}.yaml` — four files, no others). The manual gives
them **two combined entries**, `SUMC / SUMNC` and `SUMZ / SUMNZ`, so a per-mnemonic search finds
only an index listing; the entries are at `:4008` and `:4027`.

| Instruction | Manual prose (`pasm2-manual-text.txt`) | Its own table, same page | Shipped YAML | Verdict |
|---|---|---|---|---|
| **ADDS** | `:898` *"…set (1) if the summation results in a **signed overflow (signed carry)**"* | `:894` Table 8 — `sign of (D + S)` | `adds.yaml` — *"true sign … **NOT** a signed-overflow indicator"* | **manual wrong, KB right** — the entry above |
| **SUBS** | `:3969` *"…set (1) if the subtraction results in a **signed underflow (signed borrow)**"* | `:3965` Table 168 — `sign of (D - S)` | `subs.yaml:10-12` — *"the true sign of the result … at full precision (overflow-corrected) … it is **NOT** a signed-underflow or borrow indicator"* | **manual wrong, KB right** — identical shape to ADDS, and already rebutted in the same words |
| **ADDSX** | `:916` *"…set (1) if the result is negative (**Result[31] = 1**)"* | `:912` Table 9 — `sign of (D+S+C)` | `addsx.yaml:5` **carries the manual's sentence verbatim, `Result[31] = 1` and all**, while `:14`/`:24` of the same file say `sign of (D+S+C)` | **manual wrong, and the KB followed it** — routed to the corrections register |
| **SUBSX** | `:3987` *"…set (1) if the result is negative (**Result[31] = 1**)"* | `:3983` Table 169 — `sign of D-(S+C)` | `subsx.yaml:9` **carries the manual's sentence verbatim**, while `:26`/`:36` say `sign of D-(S+C)` | **manual wrong, and the KB followed it** — routed to the corrections register |
| **SUMC** | `:4025` *"…set (1) if the result is negative, or is cleared (0) if positive"* | `:4020` Table 171 — `sign of (D +/- S)` | `sumc.yaml:15` — `Set to true sign of result (D +/- S)` | **manual self-consistent** — prose and table name the same quantity |
| **SUMNC** | `:4025` (same combined entry) | `:4021` Table 171 — `sign of (D +/- S)` | `sumnc.yaml:21` — `Set to true sign of result (D +/- S)` | **manual self-consistent** |
| **SUMZ** | `:4044` *"…set (1) if the result is negative, or is cleared (0) if positive"* | `:4039` Table 172 — `sign of (D +/- S)` | `sumz.yaml:15` — `Set to true sign of result (D +/- S)` | **manual self-consistent** |
| **SUMNZ** | `:4044` (same combined entry) | `:4040` Table 172 — `sign of (D +/- S)` | `sumnz.yaml:21` — `Set to true sign of result (D +/- S)` | **manual self-consistent** |

**Why `Result[31]` is wrong and not a paraphrase — decided inside the same document.** The
manual's **TJV** page states it outright: *"TJV tests the value in Dest against C and jumps … if
Dest has overflowed (**Dest[31] != C**). This instruction requires that C be updated (**to the
correct sign**) by the previous ADDS / ADDSX / SUBS / SUBSX / CMPS / CMPSX / SUMx instruction."*
(`:4196`; restated at `:5168`). If C were `Result[31]`, `Dest[31] != C` could never be true and TJV
could never fire. The manual's own instruction-summary table agrees — `C = **correct** sign of
(D + S + C)` for ADDSX (`:4482`), `C = **correct** sign of (D - (S + C))` for SUBSX (`:4809`) — as
does the v35 master table (`p2-instructions-csv/…Sheet1.csv:37, :41`). So `ADDSX`/`SUBSX` have
**three** internal statements against the one wrong sentence, and the wrong sentence is the one our
YAML copied.

**Reached our KB? Split.** ADDS and SUBS were repaired in **v1.11.1** (*"PASM2 reference accuracy
(GETBRK, program counter, signed flags)"*, commit `87511c99`), which touched
`adds · cmps · cmpsx · subs · sumc · sumnc · sumnz · sumz` — **eight of the ten signed-flag files,
skipping exactly `addsx` and `subsx`**. That is why the two extended forms still carry the
manual's sentence today. The defect is **not** in their `flags_affected` or `encoding` blocks,
which are right; it is in `description`, and each file therefore contradicts itself — the same
shape as F-368 in `getbrk.yaml`. Routed to `operations/P2KB-CORRECTION-FINDINGS.md` (ID allocated
there, not here).

**`CMPS`/`CMPSX` checked too, though not on the owed list** — TJV names them in the same breath.
Both are **self-consistent**: prose *"set (1) if Dest is less than Src"* (`:1785`) against Table 50
`Signed (D < S)` (`:1781`); prose *"set (1) if Dest is less than Src + C"* (`:1820`) against Table 52
`Signed (D < S+C)` (`:1816`). Different prose pattern, no divergence.

---

## E-012 — the hub-address operand list omits **RDLUT** and **WRLUT**, which the document's own encoding table shows take `S/#/PTRx` · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C) | hub-address operand forms | *"In the case of the 'S/#/PTRx' operand used by **RDBYTE, RDWORD, RDLONG, WRBYTE, WRWORD, WRLONG, and WMLONG**, there are five ways to express a hub address"* | `sources/silicon-doc/silicon-doc-text.txt:3153` |
| Against (the same document) | same | instruction encoding master table | `EEEE 1010101 CZI DDDDDDDDD SSSSSSSSS  RDLUT  D,**S/#/PTRx** {WC/WZ/WCZ}` | `sources/silicon-doc/silicon-doc-text.txt:5140` |
| Against (the same document) | same | instruction encoding master table | `EEEE 1100001 1LI DDDDDDDDD SSSSSSSSS  WRLUT  D/#,**S/#/PTRx**` | `sources/silicon-doc/silicon-doc-text.txt:5209` |
| Raised by | reviewer comment **[21]**, Bart Grantham, 2024-10-01, anchored to that very list | — | *"This list should include RDLUT and WRLUT"* | `word/comments.xml` id 21 |

**OUR FINDING.** **The reviewer is right, and the document contradicts itself.** The prose list
names seven instructions; the encoding table two thousand lines later gives `RDLUT` and `WRLUT` the
same `S/#/PTRx` operand form. A reader who trusts the list will not know the PTRx expressions are
available on the LUT accessors. Note the list is about *hub* addresses and RDLUT/WRLUT address the
LUT — which is presumably why they were left out — but the operand *form* being described is
shared, and comment **[22]** (same reviewer, same day) proposes the precise repair: *"(or LUT
address for RDLUT/WRLUT)"*.

**Evidence tier:** the document's own encoding table, extracted DOCX-primary. No external source
needed. · **Reached our KB?** **Never carried** — `deliverables/ai/P2/` has no equivalent list, so
nothing shipped inherited the omission.

---

## E-013 — *"In every mode, the three %ppp bits"* is false; the document's own four-pin input block uses **%pppp in D[22:19]** · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C) | Streamer, pin-group selection | *"**In every mode**, the three %ppp bits in D[22:20] select the pin group, in 8-pin increments, which will be used as outputs or inputs, for up to 32-pin transfers. The selection wraps around"* | `sources/silicon-doc/silicon-doc-text.txt:1443` |
| Against (the same document) | same | the four-pin input block | *"The **four-pin** input block is selected by the **%pppp** bits in **D/#[22:19]**, where %pppp\*4 is the base pin."* | `sources/silicon-doc/silicon-doc-text.txt:1563` |
| Raised by | reviewer comment **[15]**, Christof Eberspaecher, 2022-10-28, anchored to the words *"every mode"* | — | *"This is at least highly misleading as for Goertzel there are 4-bit groups, which do not overlap or wrap around."* | `word/comments.xml` id 15 |

**OUR FINDING.** **"In every mode" is false by the document's own text**, and the exception is not
obscure — it is the four-pin ADC/Goertzel input block, which uses a *four*-bit selector in a
*different* bit range (`D[22:19]`, not `D[22:20]`) at *four*-pin granularity rather than eight. The
"wraps around" clause is asserted for the eight-pin form and is what the reviewer disputes for the
four-pin form. **This is the EF-065 hazard family** — a mis-stated pin-group selector silently
selects a different group, and nothing errors.

**Evidence tier:** the document's own text, two statements 120 lines apart. · **Reached our KB?**
**Needs checking by the YAML head** — `architecture/streamer/pin-selection.yaml` documents the pin
selector, and whether it inherited the over-general "every mode" phrasing was not determined in this
pass. Recorded rather than assumed.

---

## E-014 — the boot description omits **microSD boot** entirely, which the Hardware Manual documents with a pin-selection table · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C) | *"the booter program (ROM_Booter.spin2) performs the following steps"* | The steps describe **only** SPI (pull-up on P61, then P60) and serial (P63). **No microSD path appears anywhere in the sequence.** | `sources/silicon-doc/silicon-doc-text.txt:4799-4816` |
| Against | **P2 Hardware Manual** @ 2022-11-01 | Boot-source selection table, columns `P61 / P60 / P59` | a row reads *"Program from serial within 60 s window; **no flash or microSD card boot**"* — i.e. microSD boot is one of the selectable outcomes | `sources/p2-hardware-manual/p2-hardware-manual-text.txt:272-274` |
| Against | **ROM_Booter** listing | feature summary | *"SD card boot (FAT32 support)"*, *"SD card file system navigation"*, *"Boot source selection based on pin states"* | `sources/rom-booter/rom-booter-narrative.txt:23,29` |
| Raised by | reviewer comment **[25]**, Nicolas Benezan, 2021-08-04, anchored to the boot *"steps"* | — | *"The check for pulldown at P60 (SD card) is missing in this description. It would be also very helpful to add a note that booting from SD card is possi…"* | `word/comments.xml` id 25 |

**OUR FINDING.** **The reviewer is right about the omission.** The Silicon Doc's boot sequence is
incomplete: it documents the SPI and serial paths and never mentions microSD, while both the
Hardware Manual's boot-source table and the ROM booter itself treat microSD as a first-class boot
source. **The commenter's specific mechanism — a pull-DOWN on P60 — is NOT corroborated here and is
not adopted:** the Silicon Doc describes a pull-**up** on P60 (SPI_CK) selecting *run the SPI
program*, and the Hardware Manual expresses selection as a three-pin table rather than a single
pull-down. **What is established is the omission; the exact pin condition for microSD boot is
routed to `KNOWLEDGE-GAPS` (G-026), not asserted here.**

**Evidence tier:** two independent sources (Hardware Manual table, ROM booter listing) against the
Silicon Doc's silence. · **Reached our KB?** **Follows the better sources** — the boot-source table
in the KB derives from the Hardware Manual, not from this passage, so the omission did not
propagate. Worth stating because the reverse would have been easy.

---

## E-015 — **KNOWN SILICON BUGS** omits the RDFAST readiness hazards that bench results EF-073 and EF-074 measure; the document's own comment thread raises it (the designer's reply is a hint) · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C) | section **KNOWN SILICON BUGS** | the section does not list any RDFAST/FIFO corruption entry | `sources/silicon-doc/silicon-doc-text.txt`, KNOWN SILICON BUGS section |
| Lead (hint) | same document, comment thread anchored to that heading | comment **[1]**, **Chip Gracey**, 2024-12-11, replying to *"Should add the RDFAST corruption bug here"* | *"**Yes**, but I can't explain it well. Would you mind writing something here and I'll approve it when you're done?"* | `word/comments.xml` ids 0–4 |
| Lead (hint, mitigation) | same thread | comment **[3]**, **Chip Gracey**, 2025-01-02 | *"Or just allow enough clock cycles before using the FIFO, like the instruction mode requires."* | `word/comments.xml` id 3 |

**OUR FINDING.** **The section that exists to list known silicon bugs does not list the RDFAST
readiness hazards.** The omission is argued from the document's own text. The review thread (Wuerfel21
[0]/[2]/[4]; Chip Gracey [1], [3]) raises the bug; Chip's "Yes" and his mitigation are hints, not
sources (ruling 2026-11-25). What makes the omission an erratum is the accepted bench result **EF-074**
(`CONFIRMED`, `EF-INDEX.md:115`): a blocking `RDFAST`, which the document promises will wait, can skip
its wait and the next read returns zero. **EF-073** (`CONFIRMED`, `EF-INDEX.md:114`) measures the no-wait
boundary the document leaves without a number. (Re-grounded 2026-11-27; the entry was first filed on the
designer's reply.)

**What is NOT established:** the mechanism. Neither document nor bench result states it, and the
thread's participants say they cannot explain it. So this erratum records **that the section is
incomplete**; the conditions and the clock count are the bench's (EF-073, EF-074), and the residual
mechanism question is routed to `KNOWLEDGE-GAPS` **Q-009** (who to ask: Chip Gracey — a reply is a hint).

**Evidence tier:** the source document's own text, plus the accepted bench results EF-073 and EF-074;
the review-thread reply is a hint. ·
**Reached our KB?** *(as filed 2026-08-25, superseded below:)* **Never carried** —
`deliverables/ai/P2/` has no RDFAST hazard note, which is itself the gap, not a divergence.

**Corrected 2026-11-13: "never carried" is wrong for the hazard, and stays right for the thread.**
`deliverables/ai/P2/` now carries an RDFAST hazard note: `language/pasm2/rdfast.yaml`
`silicon_errata.no_wait_rdfast_releases_next_hub_op` (`:64-68`, "Use the waiting form (D[31]=0), or start
the next hub instruction at least 16 clocks after the no-wait RDFAST starts") and
`architecture/silicon_errata.yaml:119` ("After a No-Wait RDFAST, the Next Hub Instruction Can Complete
Early"), with its bench evidence in `P2-EMPIRICAL-FINDINGS.md` (`rdfast.yaml:20` names the entries). The
KB does **not** cite this erratum or the comment thread (a review thread is not a citable source; the
corrections archive records that decision), and **it is not established that the bug Chip confirmed in
the thread is that hazard**: his *"Yes"* is unexplained and his mitigation (*"allow enough clock cycles
before using the FIFO"*) is consistent with it, which makes it plausible, not settled. So the
mechanism question stays with **Q-009**, and the "section omits it" finding above stands as filed.
When the cell is read: **diverges in neither direction — the hazard is carried; the thread is not
cited.** Checked by reading the two served files on 2026-11-13; when the note arrived was not
checked.

---

## E-017 — `COGATN`'s operand width: the Datasheet's prose says **8 bits**, its own instruction table says **D[15:0]**, and the Silicon Doc says **16** · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Datasheet**, 2022/11/01 | Cog Attention (p.15-16) | *"One or more of the D operand's **lower 8 bits** may be set high (1) to signal the corresponding cog or cogs… the attention strobe outputs from all cogs are OR'd together to form a composite set of **8 strobes**"* | `sources/p2-datasheet/p2-datasheet-text.txt:682-692` |
| Against (the **same** document) | same | instruction summary table | `COGATN {#}D — Strobe "attention" of all cogs whose corresponding bits are high in **D[15:0]**.` | `sources/p2-datasheet/p2-datasheet-text.txt:1854` |
| Against (other document) | **Propeller 2 Documentation**, v35 (Rev B/C) | COG ATTENTION | *"The D/# operand supplies a **16-bit** value in which bits 0..15 represent cogs 0..15… a composite set of **16** strobes"*, with the example `COGATN #%0000_0000_1111_0000` | `sources/silicon-doc/silicon-doc-text.txt:2020` |
| Bounding fact | **P2 Datasheet**, 2022/11/01 | part summary line | *"Propeller 2 — **8 cogs** (processors), 4 Mbit Hub RAM (512 KB), 64 smart I/O pins"* | `sources/p2-datasheet/p2-datasheet-text.txt:31` |

**OUR FINDING.** **The Datasheet contradicts itself**, and that self-contradiction is the erratum:
one document, two widths, eleven hundred lines apart. The Silicon Doc is consistent with the
Datasheet's *table* and not with its *prose*.

The likeliest reading — and it is a reading, not something either document states — is that the
architectural operand is 16 bits wide while the **P2X8C4M64P carries 8 cogs**, so only D[7:0] can
strobe anything on this part. **Neither source says that.** Specifically, neither states what
happens to bits set in D[15:8] on an 8-cog part: ignored, aliased onto cogs 0..7, or undefined.
That is the open question, and it is **bench-testable without external hardware** — set a high bit,
poll ATN on every cog, print the result — so it belongs on the empirical ledger rather than in a
guess here.

**Evidence tier:** two Parallax documentary sources, one of which disagrees with itself; no
empirical result yet. · **Reached our KB?** **Yes, and matching the Datasheet prose** —
`deliverables/ai/P2/language/pasm2/cogatn.yaml:6` says *"Dest bit positions 7:0"* and
`architecture/cog_attention.yaml` records the 8-bit form with the conflict noted inline. That is
the right choice for the shipped part, so **no KB change is owed**; what is owed is that the KB
should not be the only place the conflict is written down. Filed 2026-08-26 during «#323»
verification, after re-deriving `cog_attention.yaml` from the Silicon Doc surfaced the mismatch.

---

## E-011 — the Spin2 v55 LOGIC example says the streamer does an **RFBYTE** to save captured pin data; a capture mode does a **WFBYTE** · `RESOLVED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Parallax Spin2 Documentation**, v55 | **LOGIC Display** section, the paragraph introducing the high-speed-capture example | *"Every time it gets four two-bit sample sets, it does an **RFBYTE** to save them to hub RAM, forming contiguous bytes, words, and longs."* | `sources/spin2-v55/spin2-v55-text.txt:1144` |
| Against (same paragraph's own code) | **Parallax Spin2 Documentation**, v55 | the example immediately below it | the program sets up the FIFO for **writing** — `wrfast #0,buffaddr` — and the mode word `$D0800000` is `X_2P_2DAC1_WFBYTE \| X_WRITE_ON` | `sources/spin2-v55/spin2-v55-text.txt:1144` (same line in our extraction) |
| Against (primary) | **Propeller 2 Documentation**, v35 | Streamer, **Pins ⇢ DACs/WRFAST** | *"If the %w bit in D[23] is high, **WFBYTE/WFWORD/WFLONG** operations will be done automatically to record the pin data. In the case of 1/2/4-pin modes, a **WFBYTE** will be done each time 8 bits of pin data accrue."* | `sources/silicon-doc/p2-documentation.txt:3961-3966` |
| Against (primary) | **Propeller 2 Documentation**, v35 | Streamer, the %e / %w field rule | *"For WRFAST modes, it is necessary to do a WRFAST sometime beforehand, to ensure that the hub RAM FIFO is ready to receive data."* — RF\* instructions read the FIFO; WF\* write it | `sources/silicon-doc/p2-documentation.txt:3604-3605`, `:3661` |

**OUR FINDING.** **A capture mode writes with `WFBYTE`.** `RFBYTE` reads the hub FIFO and belongs to
the RDFAST (output) direction; the sentence has the right mechanism and the wrong mnemonic, one
letter out. The rest of that paragraph is correct and is in fact the clearest statement Parallax
makes of the fact this project needed — that the streamer records *"the smart pin's IN signal and
its output state, as read from an adjacent pin"* — so the paragraph is worth quoting, with this one
word flagged.

**Evidence tier:** the source contradicts itself within the same example (prose says RFBYTE, code
says `wrfast`), and two primary Silicon Doc statements settle it. · **Reached our KB?** **No, and
deliberately not.** `deliverables/ai/P2/architecture/streamer/pin-capture.yaml` quotes the paragraph
in `parallax_worked_example` and carries a `known_source_defect_in_that_passage` key naming this
erratum, so the quote can be used without propagating the word. The accrual rule itself is stated in
`architecture/streamer/pin-selection.yaml` `enable_control.input_modes` from the Silicon Doc, not
from this paragraph.

---

## E-018 — the v55 operator table's `//` row reads **`x // 7`** where every other binary row reads `x <op> y` · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Parallax Spin2 Documentation**, v55 | Operators table, `//` row | `\| // \| x // 7 \| 7 \| var //= y \| 17 \| Signed divide, return remainder \|` | `sources/spin2-v55/spin2-v55-text.txt:459` |
| Against (the same row) | same | the row's own assign form | `var //= y` — the operand is `y` | same line |
| Against (the same table) | same | the neighbouring rows | `x / y`, `x +/ y`, `x +// y` (`:457-460`) | `sources/spin2-v55/spin2-v55-text.txt:457-460` |

**OUR FINDING.** A typo in the source: `7` for `y`. It is faithful in our extraction — the DOCX
run and the v51 PDF carry the same `x // 7` — so it is Parallax's, not an extraction defect (found by
the «#402» operator-ingestion audit, 2026-10-09).

**Evidence tier:** the row contradicts its own assign form and every sibling row. · **Reached our
KB?** **No** — no operator page carries `x // 7` (searched `deliverables/ai/P2/language/spin2/operators/`).

---

## E-019 — NEXT/QUIT nesting levels: the REPEAT section says **1..16, default 1 = current**; the version history says **1..15, `NEXT 1` = 1st-outer** · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Parallax Spin2 Documentation**, v55 | REPEAT section | *"NEXT and QUIT can each be followed by an integer value 1..16 to alter the nesting level at which they are to occur. If no integer value is expressed, the default value of 1 is used, which means the current …"* | `sources/spin2-v55/spin2-v55-text.txt:783` |
| Against (same document) | same | version history (v52) | *"NEXT and QUIT can now be followed by an integer 1..15 to indicate an alternate REPEAT level"*; `NEXT 1 'do the next iteration in the 1st-outer REPEAT block` | `sources/spin2-v55/spin2-v55-text.txt:92-100` (and `:116`, v52a "changed by one") |
| Against (compiler) | PNut-TS v1.55.8 | — | `quit 1` in two nested loops compiles differently from bare `quit`; `quit 2` there → "NEXT/QUIT is not sufficiently nested"; 16 and 17 → "NEXT/QUIT level must be from 1 to 15" | close-out study evidence `rows-S041-S110-specs.md` NF-17 |

**OUR FINDING.** The REPEAT-section paragraph predates the v52a renumbering; the history and the
compiler agree with each other. **Evidence tier:** the document against itself, decided by the compiler
(PNut-TS; PNut not run). · **Reached our KB?** **Follows the history** — `next.yaml`, `quit.yaml`,
`repeat.yaml:142-149` match the compiler. No KB change. Found 2026-10-09 by the close-out study («#407»).

---

## E-020 — symbol length: v55 says names can be **up to 32 characters**; the compiler rejects **31** · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Parallax Spin2 Documentation**, v55 | the introduction, the language overview list | *"Symbolic names can be up to 32 characters in length."* | `sources/spin2-v55/spin2-v55-text.txt:166` |
| Against (compiler) | PNut-TS v1.55.8 | — | 30-character CON, method, VAR, local and DAT-label names compile; the 31-character name of each kind, and a 32-character CON name, → `Symbol exceeds 30 characters` (exit status 1) | `external-sources/compiler-verification/COMPILE-PROOFS.md` **CP-001** |

**OUR FINDING.** A Spin2 symbol name may be at most **30** characters; 31 or more is a compile error.

**Evidence tier:** the document against the compiler — legality, decided by our compile (PNut-TS;
PNut not run, study Q9). · **Reached our KB?** It did: **followed the source** in
`language/fundamentals/identifier-rules.yaml` (`maximum_length: 32`; a "32-char" valid example) and
in `language/fundamentals/pasm-labels.yaml` ("32 chars max"); **followed the compiler** in
`language/spin2/constructs/method_definition.yaml`, `language/pasm2/concepts/labels.yaml`,
`guides/spin2-getting-started.yaml` and `language/spin2/conventions/spin2-naming-jonnymac.yaml`
(all "30"). The KB fix is study row S-251 (plan §6 item 3); the first two pages now teach 30
(«#420»). `language/spin2/preprocessor/define.yaml` and `preprocessor/external-symbols.yaml`
claimed 32 for **preprocessor** symbols, which CP-001 does not run; **CP-005** (2026-10-10) ran
them — `#DEFINE` names of 30 to 33 and 100 characters and a 100-character `-D` name compile and
are seen as defined — so the 32 claim was removed from both pages, not replaced by 30
(«#421»). Filed 2026-10-09 from the close-out study («#411»).

---

## E-021 — the operator table lists `var\x` as an **assign** (statement) form; the compiler accepts it only as a **term** · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Parallax Spin2 Documentation**, v55 | Operators table, Var-Postfix Operators, the `\` row: columns "Term (PUB/PRI only)" and "Assign (PUB/PRI only)" | `\| (post) \ \| var\x \| 1 \| var\x \| 1 \| Return var, p ost-assign x to var \|` ("p ost" is the extraction's split) | `sources/spin2-v55/spin2-v55-text.txt:418` (column heads `:413`) |
| Against (compiler) | PNut-TS v1.55.8 | — | `w := v\3` compiles; `v\3` alone → `Variable needs an operator` (exit status 1); control: `v++` alone, the Assign form of a sibling row, compiles | `external-sources/compiler-verification/COMPILE-PROOFS.md` **CP-002** |

**OUR FINDING.** `var\x` is a term only: its value must be used (`w := v\3`); written alone as a
statement it does not compile, so the row's Assign-column entry is wrong.

**Evidence tier:** the document against the compiler — legality, decided by our compile (PNut-TS;
PNut not run, study Q9). · **Reached our KB?** **Never carried** — no KB page carried `var\x`
when filed (searched `deliverables/ai/P2/language/spin2/` for a name followed by `\`); the only
mention of `\` was the level-1 list in `language/spin2/operators/precedence.yaml`. Study row S-280;
the term form is now taught in `language/spin2/concepts/operators.yaml` and
`language/spin2/operators/op_postassign.yaml`, with the statement-form rejection («#416», «#421»).
Filed 2026-10-09 from the close-out study («#411»).

---

## E-022 — v55 says unknown escape sequences in `@\"..."` are **passed verbatim**; the compiler **rejects** them · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Parallax Spin2 Documentation**, v55 | version history, v50, the `@\"string\n"` escape list | *"Unknown sequences are just passed verbatim (i.e. \d = "\d" )."* (the extraction renders the quotes as `&quot;`) | `sources/spin2-v55/spin2-v55-text.txt:59` |
| Against (compiler) | PNut-TS v1.55.8 | — | `p := @\"a\db"` → `Expected end of line (m281)` (exit status 1); the same shape with `\n`, `\\`, `\x01` and `\x00` compiles | `external-sources/compiler-verification/COMPILE-PROOFS.md` **CP-003** |

**OUR FINDING.** An unknown escape sequence in an `@\"..."` string is a compile error, not passed
through.

**Evidence tier:** the document against the compiler — legality, decided by our compile (PNut-TS;
PNut not run, study Q9). `\x00` compiling is outside the list's "\x01 to \xFF" (`:58`) but is not a
contradiction: the document is silent on it. · **Reached our KB?** It did: **followed the source** —
`language/spin2/constructs/escape-strings.yaml` `restrictions` and `notes` ("Passes through
literally"); the same page also said `\x00` is "Not allowed", which the compiler contradicts. Study
row S-345; the page now teaches the rejection and that `\x00` compiles, and no longer lists `\"`
(not proved, and not in v55's list) («#421»). Filed 2026-10-09 from the close-out study («#411»).

---

## E-023 — v55 says PASM DEBUG() can output the **C/Z flags** and `C_Z` is "useful in PASM code"; the compiler **rejects** `C_Z` in PASM · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Parallax Spin2 Documentation**, v55 | DEBUG section, the overview list | *"For PASM, DEBUG() statements can output register values/arrays, hub byte/word/long arrays, C/Z flags, and constants. PASM syntax is used: implied register or #immediate."* | `sources/spin2-v55/spin2-v55-text.txt:913` |
| The claim (same document) | same | DEBUG output commands, Miscellaneous table, `C_Z` row | `\| C_Z \| Output the C and Z flags as "C=? Z=?". Useful in PASM code.` (quotes rendered `&quot;` in the extraction) | `sources/spin2-v55/spin2-v55-text.txt:1006` |
| Against (compiler) | PNut-TS v1.55.8, `-d` | — | `debug(c_z)` in a DAT PASM block → `Expected "("` under `{Spin2_v46}` and `{Spin2_v55}`; in inline PASM (`ORG`..`END`) under `{Spin2_v55}`, the same (exit status 1); control: the same DAT site with `debug(uhex(entry))` compiles. In a Spin2 method `debug(c_z)` compiles under `{Spin2_v46}` and is rejected with none or `{Spin2_v45}` (`Expected an expression term (m172)`) | `external-sources/compiler-verification/COMPILE-PROOFS.md` **CP-004** |

**OUR FINDING.** `C_Z` is accepted only in a Spin2 DEBUG(), from `{Spin2_v46}`; in PASM DEBUG()
— DAT or inline — the compiler rejects it.

**Evidence tier:** the document against the compiler — legality, decided by our compile (PNut-TS;
PNut not run, study Q9). What `C_Z` prints is not decided here (study row S-157, Spin2 half, waits
for the bench). · **Reached our KB?** **Never carried as code** — no KB example puts `C_Z` inside
PASM: every `C_Z` example in `language/spin2/debug-commands/c-z.yaml` calls `DEBUG(C_Z)` from
Spin2 (four of the five after an `ORG`..`END` block), and `debug-commands/debug-formatters-complete.yaml` gives no
context. `c-z.yaml`'s prose framed it as a PASM debugging aid ("Essential for debugging PASM2
inline assembly"; use case "Debugging PASM2 inline assembly code"); its version gate
(`requires_version: "Spin2_v46"`) matches the compiler. The page now teaches where `C_Z` compiles
and that it is rejected in PASM, and the PASM-debugging prose and use cases are gone («#421»).
Filed 2026-10-09 from the close-out study («#411»).

---

## E-024 — the POLLQMT clearing list names **WAITQMT**, which does not exist, and the manual's sentence names the **wrong flag** · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Assembly Language (PASM2) Manual**, Nov 1, 2022 release | POLLQMT, Explanation, last paragraph | *"The pin-pattern-detected event flag is cleared upon cog start or execution of POLLQMT, WAITQMT, JQMT, or JNQMT instructions."* (WAITQMT appears nowhere else in the manual) | `sources/pasm2-manual/pasm2-manual-text.txt:3367` |
| Against (same paragraph) | same | POLLQMT, Explanation, the sentence before | *"The CORDIC-read-but-empty event flag is set whenever GETQX / GETQY executes without any CORDIC results available or in progress."* — the flag this paragraph is about is the CORDIC-read-but-empty flag, not the pin-pattern-detected flag (POLLPAT's) | `sources/pasm2-manual/pasm2-manual-text.txt:3367` (same line) |
| The claim (second document) | **Parallax Propeller 2 Documentation** v35 (Rev B/C silicon; the Silicon Doc) | EVENTS, "POLLQMT event flag" | *"Also cleared on POLLQMT/WAITQMT/JQMT/JNQMT."* | `sources/silicon-doc/silicon-doc-text.txt:2211` (`p2-documentation.txt:5402`) |
| Against (same document) | same | EVENTS, the WAITxxx list note | *"There's no 'WAITQMT' because the event could not happen while waiting."* | `sources/silicon-doc/silicon-doc-text.txt:2102` (`p2-documentation.txt:5242`) |

**OUR FINDING.** There is no WAITQMT instruction, because the event cannot occur while waiting;
the QMT flag (event 15, GETQX/GETQY executed with no CORDIC result available or in progress) is
cleared on cog start and by POLLQMT, JQMT and JNQMT only. The manual's sentence also puts the
pin-pattern-detected name on that flag.

**Evidence tier:** the documents against themselves — the Silicon Doc says both things (`:2102`
against `:2211`), and the manual's own paragraph names two different flags; no compile or bench
run decides it (no compile proof was filed for a `waitqmt` line). · **Reached our KB?**
**Follows the Silicon Doc's "no WAITQMT", and notes the other wording**: `architecture/event_system.yaml`
(the sixteen events note; the `event_clearing` QMT row) and `language/pasm2/pollqmt.yaml` state that
there is no WAITQMT and that Parallax's documents also name it in the clearing list. The
Assembly Language Reference master (`part-ii/instructions-p.md`) already omits WAITQMT from the list. Filed
2026-11-08 («#452»).

## E-025 — the PRNG-seeding example writes **SETB**, which is not a PASM2 instruction · `CONFIRMED`

| Side | Document @ edition | Where | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Parallax Propeller 2 Documentation** v35 (Rev B/C silicon; the Silicon Doc) | HUB, "Seeding the Xoroshiro128** PRNG", the example | *"SETB    x,#31   'set the MSB of x to make a PRNG seed command"* | `sources/silicon-doc/silicon-doc-text.txt:2856` |
| Against | **P2 Instructions v35 - Rev B/C Silicon** (the instruction CSV) | the whole instruction list | no SETB row; the bit-set instruction is BITH (*"Bits D[S[9:5]+S[4:0]:S[4:0]] = 1"*) | `sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv` (BITH row) |
| Against | **pnut-ts** v1.55.10 | assembling the example | `setb x,#31` refused: *"Expected a unique name, BYTE, WORD, LONG, or assembly instruction"*; the same sequence with `bith x,#31` assembles | `external-sources/compiler-verification/COMPILE-PROOFS.md` CP-039 |

**OUR FINDING.** SETB is not a PASM2 instruction; the seed command sets bit 31 of D with BITH (or
any instruction that sets D[31]) and then executes HUBSET D. The rest of the paragraph (HUBSET with
the MSB of D set writes {1'b1, D[30:0]} into 32 of the 128 state bits) stands.

**Evidence tier:** compile proof (CP-039) against the document's example; the instruction CSV has
no SETB. · **Reached our KB?** **Diverges**: `language/pasm2/hubset.yaml` `examples.seed_prng`
uses `BITH seedval,#31`, with the document's SETB recorded in its source field. Filed 2026-11-08 («#452»).

---

## E-026 — the Silicon Doc's encoding-key table gives the **R** bit as **0 = relative, 1 = absolute**; the same document, the instruction CSV and the assembler have it the other way · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon; the Silicon Doc) | COGS, the key table that follows *"When reading the "Encoding" column, the following table may help"* (extraction "Table 6"), row **R** | *"0: 20-bit Address field is relative to current PC."* / *"1: 20-bit Address field is absolute."* | `sources/silicon-doc/silicon-doc-text.txt:314-315` |
| Against (same document) | same | the branch-instruction section, the sentence above the JMP / CALL / CALLA / CALLB / CALLD / LOC encodings | *"Their addresses can be either relative to the program counter (R=1) or absolute (R=0):"* | `sources/silicon-doc/silicon-doc-text.txt:711` |
| Against (other document) | **P2 Instructions v35 - Rev B/C Silicon** (the instruction CSV) | JMP, CALL, CALLA, CALLB and CALLD rows, Description column; the LOC row | *"If R = 1 then PC += A, else PC = A. "\" forces R = 0."*; LOC: *"If R = 1, address = PC + A, else address = A. "\" forces R = 0."* | `sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:426-431` |
| Against (assembler) | **pnut-ts** v1.55.10 | the assembled words | `call #sub1` is `FDB00058` with bit 20 = 1; `call #\sub1` is `FDA00017` with bit 20 = 0; `loc pa,#sub1` has R = 1 | `external-sources/compiler-verification/COMPILE-PROOFS.md` **CP-036** |
| Against (assembler) | **pnut-ts** | the relative `CALLD` prototype of the plan (`callddemo.spin2`) | word `FE1FFC12`: bit 20 = 1 (R), A = -1006 | `engineering/history/sprints/P2KB-CONTRACT-GAPS-SPRINT-PLAN.md:337` |

**OUR FINDING.** R is bit 20 of the branch word: **R = 1 is relative (PC += A); R = 0 is absolute
(PC = A)**, and a `\` before the address forces R = 0. The key table has the two lines swapped; the
document's own branch text at `:711` already has them right.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — swapping the two legend lines
removes it. Erratum.

**Evidence tier:** the document against itself, the instruction CSV, and the assembled words
(CP-036, a layout proof: legality of the field position, not behaviour). · **Reached our KB?**
**Follows the CSV and the assembler, not the legend** — `language/pasm2/call.yaml:63` ("relative
(R=1, PC += A) or absolute (R=0, PC = A) address; a backslash forces R=0"),
`language/pasm2/loc.yaml:13-14` ("If the R bit is 1 … address = PC + A"),
`guides/pasm2-getting-started.yaml:298` ("If R = 1 then PC += A, else PC = A"), all grepped
2026-11-09. No KB change is owed; the entry exists so that no later pass "corrects" the KB from the
Silicon Doc's legend. Filed 2026-11-09 («#460»), from the carriage walk (range 1).

---

## E-027 — the Silicon Doc prints the **LOCKREL** encoding as `00L`; its own syntax line, its LOCKTRY row and the instruction CSV give `C0L` · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon; the Silicon Doc) | the encoding list under *instructions*, the Hub Control rows | `EEEE 1101011 00L DDDDDDDDD 000000111 LOCKREL D/# {WC}` | `sources/silicon-doc/silicon-doc-text.txt:5239` |
| Against (same document) | same | LOCKS, *"The LOCK instructions are:"* | `LOCKREL {#}D {WC}` | `sources/silicon-doc/silicon-doc-text.txt:3680` |
| Against (same document) | same | LOCKS, Using Locks | *"When LOCKREL is executed with WC, the C flag will indicate whether the lock is currently taken."* | `sources/silicon-doc/silicon-doc-text.txt:3700` |
| Against (same document) | same | the encoding list, the sibling row | `EEEE 1101011 C0L DDDDDDDDD 000000110 LOCKTRY D/# {WC}` (and `00L` is the form of LOCKRET, which has no `{WC}`: `:5237`) | `sources/silicon-doc/silicon-doc-text.txt:5238` |
| Against (other document) | **P2 Instructions v35 - Rev B/C Silicon** (the instruction CSV) | Hub Control - Locks, the LOCKREL row | `LOCKREL {#}D            {WC}` … `EEEE 1101011 C0L DDDDDDDDD 000000111` | `sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:271` |

**OUR FINDING.** LOCKREL encodes as `EEEE 1101011 C0L DDDDDDDDD 000000111`: the C bit (bit 20) is the
one that `WC` sets, as for LOCKTRY. `00L` is the pattern of an instruction that takes no `WC`.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — correcting one character at
`:5239` removes it. Erratum.

**Evidence tier:** the document against its own syntax line and its own LOCKTRY row, and against the
instruction CSV; no compile or bench result was run for this bit. · **Reached our KB?** **Follows
the CSV in the instruction page, and followed the Silicon Doc's slip in the architecture page until
«#456» fixed it.** `language/pasm2/lockrel.yaml:4` reads `C0L`; `architecture/locks.yaml:119` and
`:170` read `EEEE 1101011 C0L DDDDDDDDD 000000111` (grepped 2026-11-09; they read `00L` before
«#456»). `locks.yaml:156` reads `00L` for LOCKRET, which is correct. No KB change is owed now. Filed
2026-11-09 («#460»), from the carriage walk (ranges 5 and 8).

---

## E-028 — the Silicon Doc says ORG "Defaults to `$000,$200`"; Spin2 v55 and the assembler have the default cog limit at **`$1F8`** · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon; the Silicon Doc) | notes, *"The following assembler directives exist:"*, the `ORG {cog_address {,cog_address_limit}}` entry | *"Set cog mode with optional cog address and limit. Defaults to $000,$200."* | `sources/silicon-doc/silicon-doc-text.txt:5587` |
| Against (other document) | **Parallax Spin2 Documentation**, v55 | the DAT section, *DAT Cog-exec*, the ORG examples | *"ORG 'set cog-exec mode, cog address = $000, cog limit = $1F8 (reg, both defaults)"* | `sources/spin2-v55/spin2-v55-text.txt:313` |
| Against (assembler) | **pnut-ts** v1.55.10 | a `DAT` block of a bare `ORG` followed by `long 0[504]` and, separately, `long 0[505]` | the 504-long file compiles (exit 0, 2,016-byte image); the 505-long file → `Cog address exceeds limit (m113)` (exit 1) | re-run 2026-11-09 in a scratch directory; **no CP record** covers it (`COMPILE-PROOFS.md` has no `m113` or `1F8`) |

**OUR FINDING.** A bare `ORG` sets cog address `$000` and cog limit `$1F8` (504 longs of code), not
`$200`.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — changing `$200` to `$1F8` in
that sentence removes it. Erratum. It covers the bare `ORG` default only, and that statement stands:
the `ORG <address>` form is separate and is E-031. (For `ORG $100` with no limit the limit is `$200`,
so the Silicon Doc's `$200` is right for that form and wrong for the bare one.)

**Evidence tier:** two Parallax documents against each other, decided by the assembler's legality
(pnut-ts; PNut not run). · **Reached our KB?** **Follows `$1F8`** —
`language/pasm2/org.yaml:17` ("bare ORG defaults to address 0 with limit $1F8"), `:42` and `:49`
(grepped 2026-11-09). No KB change is owed. Filed 2026-11-09 («#460»), from the carriage walk
(range 8).

---

## E-029 — the Silicon Doc's booter prose runs the SPI program at once on a **P60** pull-up; its own Table 36, the Hardware Manual and the ROM booter make fast boot a **P59 pull-down** · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon; the Silicon Doc) | BOOT PROCESS *(needs more editing)*, the booter steps after *"The booter program (ROM_Booter.spin2) performs the following steps:"* | *"If an external pull-up resistor is sensed on P60 (SPI_CK):"* then *"Execute 'JMP #$000' to run the SPI program. Done."* | `sources/silicon-doc/silicon-doc-text.txt:4805-4806` (heading `:4741`) |
| The claim (second sentence, same document) | same | SERIAL LOADING PROTOCOL, the paragraph after the response-message paragraph | *"Unless preempted by a program in a SPI memory chip with a pull-up resistor on P60 (SPI_CK), the serial loader becomes active within 15ms of reset being released."* | `sources/silicon-doc/silicon-doc-text.txt:4827` |
| Against (other document) | **Propeller 2 Hardware Manual**, Nov 1, 2022 release | HOST COMMUNICATION, *Download Propeller Application* (contents page 61), the same paragraph | *"Unless forbidden by the Boot Pattern or preempted by a program in an SPI memory chip, the serial loader becomes active within 15ms of reset being released."* (no P60) | `sources/p2-hardware-manual/p2-hardware-manual-text.txt:1595` |
| Against (same document) | same | BOOT PROCESS, Table 36 *Boot Pattern Set By Resistors*, row *SPI flash only (fast boot), no serial window* | P61 pull-up, P60 ignored, P59 pull-down; *"If SPI flash fails then shutdown."* | `sources/silicon-doc/silicon-doc-text.txt:4763-4768` |
| Against (other document) | **Propeller 2 Hardware Manual**, Nov 1, 2022 release | Operation, Boot Up, the Boot Pattern table (columns P61, P60, P59) | `⇧ \| ⨯ \| ⇩ \| Fast boot from flash; no serial.  If it fails, shutdown.` | `sources/p2-hardware-manual/p2-hardware-manual-text.txt:276` |
| Against (the code that runs) | **Parallax Propeller 2 ROM Booter** v33_01j | the pin checks before `try_spi` | *"If pull-up on spi_di then try serial"* → `jmp #reset_serial`; *"If pull-up on spi_cs then try to load from SPI memory"* → `jmp #try_spi`; *"If pull-up on spi_ck (also sd_cs) then try to load from SD card"*; *"If no pull-down on spi_di then try serial"* (`spi_cs` = P61, `spi_ck` = P60, `spi_di` = P59) | `sources/rom-booter/rom_booter_v33_01j.lst:218-238`, pins `:135-137` |
| Against (the code that runs) | same | `try_serial` | *"Try serial if no pull-down on spi_di / else, run SPI program if valid or float SPI pins and shut down"*; `drvh #spi_di` then `callpa #spi_di,#check_pulldn`; *"if pull-down on spi_di, boot if SPI okay (z=1) or shut down"* → `serial_done`, which runs `jmp #0` when z = 1 | `sources/rom-booter/rom_booter_v33_01j.lst:318-334`, `:758-760` |
| Against (the code that runs) | same | after the SPI load | *"If SPI failed, check for pull-up on spi_ck (also sd_cs)"* → `if_nz_and_c jmp #@_start_sdcard`, else `jmp #try_serial`; the serial wait: `timeout_per long rc_max/10` *"100ms timeout for serial receive"* | `sources/rom-booter/rom_booter_v33_01j.lst:286-291`, `:434`, `:750-752` |

**OUR FINDING.** Fast boot (SPI program, no serial window) is selected by **a pull-up on P61 with a
pull-down on P59**; P60 is not consulted on that path. In the booter the P60 pull-up is read in only
two places, both of which start the **SD card** boot: when P59 and P61 show no pull-up (`:230-233`),
and after an SPI attempt that found no SPI memory or failed its checksum (`:263`, `:286-289`). With P61 pulled up and P59 floating, a
verified SPI program runs only after the 100 ms serial window; with P59 pulled up the booter goes to
serial without loading SPI. The prose line at `:4805-4806` is wrong; Table 36 and the Hardware
Manual are right, and this finding rests on the booter listing, which is the code that runs. **The
P60 pull-up condition in `:4827` is the same defect**: the booter never reads P60 to decide whether
an SPI program preempts the serial loader, and the Hardware Manual's version of that sentence has
no P60 clause.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — the prose sits under a heading
that reads *(needs more editing)*; rewriting it to match Table 36 removes the conflict. Erratum.

**Evidence tier:** the ROM booter listing (Parallax's running code), with the document's own
Table 36 and the Hardware Manual agreeing; no bench run cited here. · **Reached our KB?**
**Follows the table and the booter** — `architecture/boot-rom/boot-pattern-selection.yaml:47-51`
(`p61: up`, `p60: any`, `p59: down`, "Fast boot from flash; no serial window", "If flash fails:
shutdown"), grepped 2026-11-09. `architecture/serial_loader.yaml` `timing.loader_active` (line 31)
carried the P60 condition from `:4827` until this pass; it now reads the Hardware Manual's wording,
"…preempted by a program in an SPI memory chip, the serial loader becomes active within 15ms…", with
the Hardware Manual cited in the block's source field (grepped 2026-11-09). Filed 2026-11-09
(«#460»), from the carriage walk (range 7); the `:4827` row was added the same day.

---

## E-030 — the Hardware Manual says the serial loader's signal "should be **inverted** … data bits are high for 0"; the loader takes plain 8-N-1 · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Hardware Manual**, Nov 1, 2022 release | HOST COMMUNICATION, *Download Propeller Application* (Heading 2; contents page 61), first paragraph | *"The signal should be inverted; start bit is low, stop bit is high, and data bits are high for 0 and low for 1."* | `sources/p2-hardware-manual/p2-hardware-manual-text.txt:1592` (heading `:1591`) |
| Against (other document) | **Propeller 2 Documentation**, v35 (Rev B/C silicon; the Silicon Doc) | SERIAL LOADING PROTOCOL, first paragraph | *"…loaded via 8-N-1 asynchronous serial into P63, where START=low and STOP=high…"* (it states no data inversion) | `sources/silicon-doc/silicon-doc-text.txt:4821` |
| Against (other document) | same | SERIAL LOADING PROTOCOL, the closing paragraph | *"To try out the serial loader, just open a terminal program on your PC with the Propeller 2 connected and type…"*; *"A simple Propeller 2 development tool needs no special serial signalling"* — an ordinary PC terminal sends non-inverted data | `sources/silicon-doc/silicon-doc-text.txt:4968` |
| Against (the code that runs) | **Parallax Propeller 2 ROM Booter** v33_01j | `reset_serial` | `wrpin #%00_11111_0,#rx_pin` *"configure rx_pin for asynchronous receive, always input"*. WRPIN's D layout is `%AAAA_BBBB_FFF_MMMMMMMMMMMMM_TT_SSSSS_0` with `1xxx` in `%AAAA` meaning *inverted* (Silicon Doc, `:3731-3735`); the booter's `%AAAA` is `0000`, so the A input is true | `sources/rom-booter/rom_booter_v33_01j.lst:512` (and `:4545`); layout `sources/silicon-doc/silicon-doc-text.txt:3731-3735` |
| Against (the code that runs) | same | the autobaud ISR header, the line pattern the loader expects for `>` ($3E) | `$3E --> ..10011111001..` — idle high, low start bit, then the eight data bits LSB first (`0 1 1 1 1 1 0 0`), high stop bit: data bits are **high for 1** | `sources/rom-booter/rom_booter_v33_01j.lst:374-375` |

**OUR FINDING.** P63 takes ordinary non-inverted 8-N-1 asynchronous serial: line idle high, start bit
low, data bits LSB first with high = 1, stop bit high. The Hardware Manual's "should be inverted" and
"high for 0 and low for 1" are wrong: in the booter's frame data bits are high for 1.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — deleting the inversion clause
from that sentence removes it. Erratum.

**Evidence tier:** the ROM booter's receive configuration and its autobaud pattern (Parallax's
running code), with the Silicon Doc's frame and terminal instruction agreeing; no bench result is
cited here. · **Reached our KB?** **Diverges, deliberately.** `architecture/serial_loader.yaml:27`
copied the Hardware Manual sentence verbatim until «#459»; it now reads "…asynchronous serial into
P63. The start bit is low and the stop bit is high." (grepped 2026-11-09). No other page under
`deliverables/ai/P2/` carries the inverted-data wording (grep for `high for 0` and `should be
inverted`, no hits); the manuals were not searched here. Filed 2026-11-09 («#460»), from the
carriage walk (range 8, Finding 2).

---

## E-031 — Spin2 v55 gives `ORG $100` a default cog limit of **`$1F8`**; the assembler's default there is **`$200`** · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Parallax Spin2 Documentation**, v55 | the DAT section, *DAT Cog-exec*, the ORG examples | *"ORG $100 'set cog-exec mode, cog address = $100, cog limit = $1F8 (reg, default limit)"* | `sources/spin2-v55/spin2-v55-text.txt:313` |
| Against (assembler) | **pnut-ts** v1.55.10 | `ORG $100` with no limit, then 256 longs, and separately 257 longs | the 256-long file assembles (exit 0, 1,024-byte image); the 257-long file → `Cog address exceeds limit (m113)` (exit 1). From `$100`, 256 longs end at `$1FF`; a limit of `$1F8` would have refused the 249th | `external-sources/compiler-verification/COMPILE-PROOFS.md` **CP-045** |
| For comparison (other document) | **Propeller 2 Documentation**, v35 (Rev B/C silicon; the Silicon Doc) | assembler directives, ORG | *"Defaults to $000,$200."* — which fits the `ORG $100` result and not the bare `ORG` one (E-028) | `sources/silicon-doc/silicon-doc-text.txt:5587` |

**OUR FINDING.** `ORG $100` with no limit takes a default cog limit of `$200`, not `$1F8`. The bare
`ORG` default of `$1F8` (E-028) is a separate fact and is unchanged. The proof used one start address,
`$100`, and no limit operand; other start addresses below `$200` are not proved.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — changing `$1F8` to `$200` on
that example's `ORG $100` line removes it. Erratum. Where the Spin2 document and the compiler
disagree on legality, the KB teaches what compiles.

**Evidence tier:** the document against the assembler's legality (pnut-ts; PNut not run). ·
**Reached our KB?** **Follows the assembler** — `language/pasm2/org.yaml:43` ("ORG $100 with no
limit has cog limit $200; 256 longs assemble from $100 and the 257th is refused"), grepped
2026-11-09. Filed 2026-11-09 («#460»), from the carriage walk (range 8, the unexplained note at its
lines 182-184).

---

## E-032 — the XZERO paragraph gives ~1/3 as **`%5555_5555`**; the SETXFRQ table gives **`$2AAA_AAAA+1`** · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon; the Silicon Doc) | STREAMER, the XZERO paragraph | *"due to imperfect fractions like %5555_5555 = ~1/3"* | `sources/silicon-doc/silicon-doc-text.txt:1409` |
| Against (same document) | the same, STREAMER, SETXFRQ | the scale and the table row | *"D/# expresses a fractional 0-to-1 multiplier for the system clock, which value must be multiplied by $8000_0000"*; table row *"1 / 3 $2AAA_AAAA+1 *"*; NCO *"phase = (phase & $7FFF_FFFF) + frequency"* | `silicon-doc-text.txt:1294`, `:1298`, `:1290` |

**OUR FINDING.** On the SETXFRQ scale ~1/3 is `$2AAA_AAAA+1`. `$5555_5555` is ~2/3 on that scale, and
~1/3 only as a fraction of 2^32 (the QFRAC scale). The `%` prefix marks a binary literal, which
`5555_5555` cannot be.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — writing `$2AAA_AAAA+1` in the
XZERO paragraph removes it. Erratum.

**Evidence tier:** the document against its own table; no bench. · **Reached our KB?** It did, in
`language/pasm2/xzero.yaml` fractional_frequency_glitch; the file now follows the table and names the
document's other value (v1.26.0 change-set audit fix pass, 2026-11-09, «#467»). The Assembly
Language Reference master `part-i/chapter-05-hardware.md:325` still carries `%5555_5555` (manual
reach row).

## E-033 — the Rev B 5V shunt note: placed under Serial Host, recorded as added for Serial Device · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **#64006 P2 Eval Add-on Boards Guide**, v2.0 (and the older #64006-ES edition, same text) | the **Serial Host** board section | *"Note that the Serial Host accessory board requires 5V to function. When used with the P2-ES Eval Board Rev B, the shunt jumper must connect that board's ACC HDR and 5V pins to supply 5V to its I/O Pin Breakout Edge Headers."* | `sources/p2-eval-add-on-boards/p2-eval-add-on-boards-text.txt:113-115`; older edition `…-2020-edition-ocr-text.txt:70` |
| Against (same document) | the same, **Revision History** | Version 1.1 | *"Updated for Propeller 2 ES Eval Board Rev B note regarding the need to connect the ACC HDR/5V pins with a shunt jumper to supply 5V power to the **Serial Device** board via the I/O Pin Breakout Edge Headers."* | `…-text.txt:405-407`; older edition `…-ocr-text.txt:226` |

**OUR FINDING.** The document disagrees with itself about which board the note is for. The body
places it under Serial Host only; the Serial Device section (`…-text.txt:258-284`) carries no 5V
note. Which board needs the shunt is **not established** — a gap, not a fact; the board's own
schematic or Parallax would settle it.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — one consistent board name in
both places. Erratum.

**Evidence tier:** the document against its own revision history, both editions read; no schematic
held, no bench. · **Reached our KB?** Follows the body: `hardware/addon-serial-host.yaml:70-77`
carries the note; `hardware/addon-serial-device.yaml` carries none. Our derived extract
`boards/addon-serial-device-64006f.md` had merged the two into "applies to the Serial boards"; it
now records both placements (2026-11-10).

## E-034 — COGINIT's S operand: the Silicon Doc says all 32 bits go to PTRB; the Datasheet and the PASM2 Manual say `S[19:0]` · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon; the Silicon Doc) | §**STARTING AND STOPPING COGS**, the COGINIT `S/#` operand (the `S/# = address` entry) | *"This value is either the hub address from which the target cog will load from, or it is the cog/hub address from which the target cog will begin executing at, depending on D[5]. This 32-bit value will be written into the target cog's PTRB register."* | `sources/silicon-doc/silicon-doc-text.txt:395-398` |
| Against | **P2 Datasheet**, 2022/11/01 | **p.41**, the Hub Control & Cog instruction table, COGINIT row | *"Start cog selected by D. S[19:0] sets hub startup address and PTRB of cog. Prior SETQ sets PTRA of cog."* | `sources/p2-datasheet/p2-datasheet-text.txt:1789` |
| Against | **PASM2 Manual**, 2022-11-01 | the instruction-summary table, COGINIT row (extraction table t198, row 5; the printed page was not read off the PDF) | the same sentence as the Datasheet's | `sources/pasm2-manual/pasm2-manual-text.txt:5191` |

**OUR FINDING.** The documents disagree about what COGINIT writes into the new cog's PTRB: one says the
whole 32-bit S, the other two say `S[19:0]` in a sentence that can also be read as only naming the
start address. **What the chip does is settled on the bench and lives in `EF-126`** (the load form and
the hub-exec form), not here; the neighbouring SETQ-to-PTRA statement, on which the documents agree, is
`EF-127`. Parallax's side of the fix is to state the PTRB width the same way in all three places.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — one width, stated once and
repeated. Erratum.

**Evidence tier:** the three documents read directly, plus the accepted bench entry `EF-126`
(`engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md`; its
*Coverage* names what was and was not tested). · **Reached our KB?** It serves both sides unevenly:
`architecture/cog_state.yaml:295-296` gives S, all 32 bits, with "Parallax's documents also give
S[19:0]", while `architecture/cog.yaml:182` and `language/pasm2/coginit.yaml:13` say the documents
differ; grepped 2026-11-13. The wording is settled in the evidence-trust sprint's Phase 2. Found by
the evidence-trust study (`engineering/analysis/2026-11-09-evidence-trust-audit-study.md` row 35);
filed 2026-11-13 («#479»).

## E-035 — the first instruction after a branch takes "at least four" clocks (Silicon Doc) or "at least five" (Hardware Manual, Datasheet) · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**COGS**, the pipeline paragraph | *"Branch instructions cause the pipeline to be flushed, so the first instruction following the branch will take at least four clock cycles."* | `sources/silicon-doc/silicon-doc-text.txt:286` |
| Against | **P2 Hardware Manual**, 2022-11-01 | §**Instruction Pipeline** (Heading 2) | *"Branch instructions cause the pipeline to be flushed; the first instruction following the branch will take at least five clock cycles (13 or 14 if branching to a hub address) since the pipeline is refilling"* | `sources/p2-hardware-manual/p2-hardware-manual-text.txt:394` |
| Against (same manual) | **P2 Hardware Manual**, 2022-11-01 | §**Branch (Pipeline Flush)** (Heading 3) | *"Due to the pipeline flush and the need to refill it, the instruction following an executed branch will take at least five clock cycles to execute (13 or 14 if branching to a hub address)."* | `:438` |
| Against | **P2 Datasheet**, 2022/11/01 | **p.14**, §Execution | *"Branch instructions cause the pipeline to be flushed, so the first instruction following the branch will take at least five clock cycles."* | `sources/p2-datasheet/p2-datasheet-text.txt:622` |

**OUR FINDING.** The documents disagree by one clock on the minimum cost of the first instruction after
a taken branch. **The chip's side is a bench result and lives in `EF-128`** (cog execution, five branch
forms; its *Relation to the documents* line sets the figure against these sentences, and its *Coverage*
names what was not tested, including the split of a branch and its next instruction); this row does
not restate it.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — one number in the three
sentences. Erratum.

**Evidence tier:** the three documents read directly, plus the accepted bench entry `EF-128`. ·
**Reached our KB?** Serves "at least four" and names the five: `architecture/cog.yaml:15,18,167`,
`language/pasm2/concepts/cog_hub_execution.yaml:62`, `language/pasm2/concepts/skipf_branching.yaml:92,114`,
`language/spin2/integration/spin2-pasm2-integration.yaml:414`; grepped 2026-11-13, Phase 2 settles
the wording. Found by the evidence-trust study (row 35); filed 2026-11-13 («#479»).

## E-036 — CALLA and CALLB: the extra clock is for a target that "isn't long-aligned" (the PASM2 page) or "if crosses hub long" (the tables) · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | §**CALLA / CALLB**, the page's timing footnote (the manual's p.57) | *"+1 clock cycle if target address isn't long-aligned in Hub RAM."* | `sources/pasm2-manual/pasm2-manual-text.txt:1671` |
| Against | **P2 Datasheet**, 2022/11/01 | **p.40–41**, the instruction table: CALLA rows' clocks cell, and its footnote | `5...12 1 / 14...32 1`; footnote *"+1 if crosses hub long"* | `sources/p2-datasheet/p2-datasheet-text.txt:1728`, `:1730`, `:1780` |
| Against | **PASM2 Manual**, 2022-11-01 | the instruction-summary table, same footnote | *"+1 if crosses hub long"* | `pasm2-manual-text.txt:5174` |
| Context (the general rule) | **Propeller 2 Documentation** v35; **P2 Hardware Manual**; **P2 Datasheet** p.15 | the hub-branch paragraphs | *"If the instruction being branched to is not long-aligned, one additional clock cycle is required."* | `silicon-doc-text.txt:351`; `p2-hardware-manual-text.txt:458`; `p2-datasheet-text.txt:656-657` |

**OUR FINDING.** The documents give two different conditions for the extra clock on CALLA and CALLB:
the **target address** not being long-aligned (the instruction's own page, and the general hub-branch
rule), and the access **crossing a hub long** (the tables' footnote, which does not say whether the long
is the target or the return-address write at PTRA/PTRB). They are not the same condition. **What the
chip does for each is a bench result:** `EF-130` (cog execution, PTRA/PTRB alignment) and `EF-198`
(hub execution, target alignment); each entry's *Coverage* names what was not tested. This row does not
restate them. `EF-198` is `NOT-OBSERVED` (`EF-INDEX.md:239`): in the hub cases tested the extra clock was
not observed, which is not a finding that the documents are wrong; the general rule in the Context row
is the passage it sets its result against, linked here and not filed again (2026-11-27).

**Would it disappear if Parallax fixed the document tomorrow?** Yes — one condition, named once, on the
page and in the tables. Erratum.

**Evidence tier:** the documents read directly, plus the accepted bench entries `EF-130` and `EF-198`. ·
**Reached our KB?** `language/pasm2/calla.yaml:22` and `callb.yaml:24` serve "Each count is 1 clock
more if it crosses a hub long" and name the target-alignment sentence ("Parallax's documents also give
+1 clock if the target address isn't long-aligned in Hub RAM"); grepped 2026-11-13. Found by the
evidence-trust study (row 35); filed 2026-11-13 («#479»).

## E-037 — the USB receiver status word: bit [6]'s SE0 length and bits [3]–[0] are defined differently by the Silicon Doc and the Hardware Manual · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**SMART PINS**, USB Host/Device (%11011), the receiver's status bits | *"[6] error - cleared on SOP, set on bit-unstuff error or EOP SE0 > 2 bit periods or SE1"* · *"[3] steady state - cleared on DP/DM state change, set on 7 bit periods of no change"* · *"[2] SE0 in - high when DP/DM state is SE0"* · *"[1] K in - high when DP/DM state is K"* · *"[0] J in - high when DP/DM state is J"* | `sources/silicon-doc/silicon-doc-text.txt:4623`, `:4626-4629` |
| Against | **P2 Hardware Manual**, 2022-11-01 | §**USB Host/Device (%11011)** (Heading 3), the status-bit list | *"[6] error - cleared on SOP, set on bit-unstuff error, EOP SE0 > 3 bits, or SE1"* · *"[3] SE1 in (illegal) - cleared on !SE1, set on 1+ bits of SE1"* · *"[2] SE0 in (RESET) - cleared on !SE0, set on 1+ bits of SE0"* · *"[1] K in (RESUME) - cleared on !K, set on 7+ bits of K"* · *"[0] J in (IDLE) - cleared on !J, set on 7+ bits of J"* | `sources/p2-hardware-manual/p2-hardware-manual-text.txt:1507`, `:1510-1513` |

**OUR FINDING.** The two documents define five of the status word's bits differently: [6] sets at
a different SE0 length (more than 2 against more than 3 bit periods); [3] is a steady-state bit in one
and an SE1 flag in the other; [2], [1] and [0] are level flags in one and are set after 1+, 7+ and 7+
bit periods in the other. **What the chip does is a bench result:** `EF-236` for bit [6] and `EF-237`
for bits [3]–[0] on a host pair's own receiver; their *Coverage* lines name what was not tested (for
[3], the SE1 clause is untested there). This row does not restate them. Bits [5] and [4] differ in
wording only.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — one definition per bit.
Erratum.

**Evidence tier:** the two documents read directly, plus the accepted bench entries `EF-236` and
`EF-237`. · **Reached our KB?** `architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:77`
and `:80-83` serve the Silicon Doc's bits and `status_word_variant` (`:84`) gives the manual's as
"Parallax's documents also give"; grepped 2026-11-13. Found by the evidence-trust study (row 35); filed
2026-11-13 («#479»). The same pages' one-WRPIN-or-two conflict (Silicon Doc `:4579`, `:4593` against
Hardware Manual `:1488`, `:1493`) has its bench entry `EF-238`, and is filed as **E-062** (2026-11-27).

## E-038 — the `%TT` table's DAC-mode rows: "OUT enables ADC" (Silicon Doc) against "OUT enables DAC" (Hardware Manual), for the three DAC smart-pin modes · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**SMART PINS**, WRPIN `%TT` (*pin DIR/OUT control*) | *"for DAC smart pin modes (%SSSSS = %00001..%00011): 0x = OUT enables ADC in DAC_MODE, M.[7..0] overridden; 1x = OTHER enables ADC in DAC_MODE, M.[7..0] overridden"* | `sources/silicon-doc/silicon-doc-text.txt:3799-3801` |
| Against | **P2 Hardware Manual**, 2022-11-01 | §**Pin Modes** (Heading 2), the *Pin DIR/OUT Control* table | *"for DAC smart pin modes (%SSSSS = %00001..%00011) \| 0x \| OUT enables DAC in DAC_MODE, M[7:0] overridden \| 1x \| OTHER enables DAC in DAC_MODE, M[7:0] overridden"* | `sources/p2-hardware-manual/p2-hardware-manual-text.txt:904-906` |
| Same documents, the mode sections | Silicon Doc §SMART PINS, `%00010` and `%00011`; Hardware Manual, the same two modes | the OUT-high sentence in each | *"If OUT is high, the ADC will be enabled and RDPIN/RQPIN can be used to retrieve the 16-bit ADC accumulation from the last sample period."* (no `TT` condition stated) | `silicon-doc-text.txt:3944`, `:3961`; `p2-hardware-manual-text.txt:1086`, `:1096` |

**OUR FINDING.** The two documents disagree on what OUT enables in the DAC smart-pin modes (the ADC or
the DAC), and the mode sections' sentence that OUT-high enables the ADC names no `TT` setting at all.
Per Stephen's ruling of 2026-11-13 (corrections register F-696), this is **one erratum across the
three DAC smart-pin modes `%00001`, `%00010` and `%00011`**, not one per mode; the served erratum E6
(`architecture/silicon_errata.yaml:103-116`, the P2 Errata manual's E6) is its silicon side and its
title and scope follow that ruling. **What the chip does at `TT` = `%00` and `%01` is a bench result:**
`EF-071` (DAC-noise mode), `EF-219` (`%00010` and `%00011`, two pin groups) and `EF-220` (`%00001` on a
second pair), with `EF-221` for what `RQPIN` and the pin's IN do; their *Coverage* and *not tested*
lines bound it (the ADC half only is measured; the DAC half of the Hardware Manual's wording is not).
**Not established, and not claimed here:** that the DAC drives the pin while the ADC runs (F-699). This
row does not restate the bench results.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — one word (ADC or DAC) in the two
tables, and the `TT` condition stated in the mode sections. Erratum.

**Evidence tier:** the two documents read directly, plus the accepted bench entries `EF-071`, `EF-219`,
`EF-220` and `EF-221`. · **Reached our KB?** Follows the Silicon Doc's ADC wording for the table;
the erratum's title and key still name the DAC-noise mode only (`silicon_errata.yaml:104`,
`architecture/smart_pins.yaml:26,415`, `language/spin2/methods/wrpin.yaml:147`; grepped 2026-11-13);
widening them is F-696 and F-697, a Phase 2 change. Found by the evidence-trust study (row 10); filed
2026-11-13 («#479»).

## E-039 — GETXACC is described as capturing the Goertzel accumulators and clearing them · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**STREAMER**, the DDS/Goertzel mode paragraph | *"After some number of complete NCO cycles, both accumulators can be simultaneously captured into holding registers and cleared using the GETXACC instruction. … Subsequent GETXACC instructions will return the same values until a new streamer command executes."* | `sources/silicon-doc/silicon-doc-text.txt:1604` |
| Also | same document | the instruction list; the mode table header | *"GETXACC D - Get Goertzel X into D and Y into next S, clear X and Y"*; *"(SIN_ACC/COS_ACC are read and cleared by GETXACC)"* | `:1285`, `:1608` |
| Also | **PASM2 Manual**, 2022-11-01 | the instruction list | *"GETXACC Get the streamer's Goertzel accumulator results and clear the accumulators"* | `sources/pasm2-manual/pasm2-manual-text.txt:397` (current capture `pasm2-manual-text-2026-11-27.txt:398`) |
| Also | **P2 Instructions v35 – Rev B/C Silicon** (the instruction CSV) | GETXACC D | *"Get the streamer's Goertzel X accumulator into D and the Y accumulator into the next instruction's S, clear accumulators."* | `sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:289` (added 2026-11-27) |

**OUR FINDING.** The documents state GETXACC as a capture-and-clear that holds its values until the
next streamer command, without saying that the clear depends on the streamer's state or that the
accumulators keep running. **What the chip does is a bench result:** `EF-069` (idle, other-mode and
mid-burst reads), `EF-190` (the seven non-Goertzel command classes) and `EF-192` (a read inside a
SINC2 burst), and — added 2026-11-27, by the same passage `:1604` and CSV:289 — `EF-148` (`CONFIRMED`,
`EF-INDEX.md:189`) and `EF-215` (`CONFIRMED`, `EF-INDEX.md:256`), the accumulators across a `COGINIT`
restart with D[5] = 1 and D[5] = 0; their *Relation to the documents* lines say how each stands against these sentences and
their *Coverage* names what was not tested. This row does not restate them.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — the sentences would describe
what the instruction does. Erratum.

**Evidence tier:** the documents read directly, plus the accepted bench entries `EF-069`, `EF-190`,
`EF-192`, `EF-148` and `EF-215`. · **Reached our KB?** `language/pasm2/getxacc.yaml:14-17,25-27` serves the measured behaviour and names the document's
statement; `architecture/cog_state.yaml:397` (`ended_by`) still says "GETXACC clears X and Y" (the
evidence-trust plan's S-41, a Phase 2 change); grepped 2026-11-13. Found by the evidence-trust study
(rows 9 and 41); filed 2026-11-13 («#479»).

---

## E-040 — the boot-pattern tables mark P60 "ignored" on the flash rows; when the flash boot fails, the ROM reads P60 and boots the microSD card · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Hardware Manual**, Nov 1, 2022 release | Operation, Boot Up, the Boot Pattern table (columns P61, P60, P59), rows 3 and 4 | `⇧ \| ⨯ \| ƒ \| Program from serial within 100 ms or boot from flash.  If fails, program from serial within 60 s window.` and `⇧ \| ⨯ \| ⇩ \| Fast boot from flash; no serial.  If it fails, shutdown.` | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:276-277` |
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | BOOT PROCESS, Table 36 *Boot Pattern Set By Resistors*, rows 4 and 5 | P61 *pull-up*, P60 *ignored*, P59 *none* — *"Serial window of 100ms, then SPI flash. If SPI flash fails then serial window of 60s."*; P61 *pull-up*, P60 *ignored*, P59 *pull-down* — *"SPI flash only (fast boot), no serial window. If SPI flash fails then shutdown."* | `sources/silicon-doc/silicon-doc-text.txt:4757-4768` |
| Against (the code that runs) | **Parallax Propeller 2 ROM Booter** v33_01j | the pin checks; after the SPI load | *"If pull-up on spi_cs then try to load from SPI memory"* → `jmp #try_spi`; after the load, *"If SPI failed, check for pull-up on spi_ck (also sd_cs)"* → `if_nz_and_c jmp #@_start_sdcard`, else `jmp #try_serial` (`spi_cs` = P61, `spi_ck` = P60, `spi_di` = P59) | `sources/rom-booter/rom_booter_v33_01j.lst:224-226`, `:286-291`, pins `:135-137` |
| Against (the code that runs) | same | `try_serial`, where the P59 test decides serial or shutdown | *"Try serial if no pull-down on spi_di / else, run SPI program if valid or float SPI pins and shut down"* | `sources/rom-booter/rom_booter_v33_01j.lst:318-334` |

**OUR FINDING.** On both flash rows the tables say P60 does not matter. In the ROM it matters when the
flash boot fails: with P61 pulled up, a failed SPI load (no SPI memory, or a bad checksum) is followed
by the P60 pull-up test, and a pull-up there starts the microSD boot before `try_serial` is reached.
So with a pull-up on P60 the "if it fails" outcome of each flash row is not what the table states
(serial window, or shutdown) but a microSD boot attempt first. E-029 (`CONFIRMED`, `SOURCE-ERRATA.md:877`)
records the same listing lines against the Silicon Doc's booter prose and judges the two tables right
on how fast boot is *selected*; this row is about the *failure* outcome those cells state, which E-029
does not file.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — a note on the flash rows (or a
P60 column value for the failure path) removes it. Erratum.

**Evidence tier:** the ROM booter listing (Parallax's running code); no bench run cited. · **Reached
our KB?** **Follows the documents in the table and diverges in the prose of the same page:**
`architecture/boot-rom/boot-pattern-selection.yaml:41-51` serves both flash rows with `p60: any` and
"If flash fails: serial 60 s" / "If flash fails: shutdown", while its `without_a_p59_pullup` text
(`:69`) says *"If the probe finds no program, the ROM then checks P60. A pull-up found on P60 starts
the microSD card boot."* The served conflict is F-721 (`P2KB-CORRECTION-FINDINGS.md`). Grepped
2026-11-27. Found by the ROM booter audit of record
(`sources/rom-booter/rom-booter-complete-extraction-audit.md`, claim B14); filed 2026-11-27.

---

## E-041 — the PASM2 Manual's JNCT3 opcode row repeats JNCT1's Dest field, `000010001`; the Silicon Doc and the instruction CSV give `000010011` · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | JCT1/2/3 · JNCT1/2/3, opcode table (Table 92), the sixth row (syntax 6, `JNCT3 {#}Src`) | `EEEE \| 1011110 \| 01I \| 000010001 \| SSSSSSSSS \| PC^{1} \| — \| — \| 2 or 4 / 2 or 13–20` | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:2670` |
| Against (same table) | same | the fourth row (JNCT1) | the same `000010001` | `:2668` |
| Against | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | the instruction encoding list | `EEEE 1011110 01I 000010011 SSSSSSSSS JNCT3 S/#rel9` | `sources/silicon-doc/silicon-doc-text.txt:5187` |
| Against | **P2 Instructions v35 - Rev B/C Silicon** (the instruction CSV) | the JNCT3 row | `EEEE 1011110 01I 000010011 SSSSSSSSS` | `sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:224` |

**OUR FINDING.** JNCT3's Dest field is `000010011`: the Silicon Doc and the CSV agree, and the
table's own sequence (`…001`, `…010`, `…011` for JCT1-3; `…10001`, `…10010` for JNCT1-2) runs on to
`…10011`. The sixth row prints JNCT1's value.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** three Parallax documents, two against one; no bench run. · **Reached our KB?**
**Diverges** — `language/pasm2/jnct3.yaml:35` serves `000010011` and records the manual's variant as a
note (`:42`, `:60`). No KB change owed. Found by the instruction-CSV reconciliation
(`sources/p2-instructions-csv/p2-instructions-csv-complete-extraction-audit.md`); filed 2026-11-27.

---

## E-042 — the PASM2 Manual prints DIRZ and DIRNZ with FX `CZI`; every other DIRx row, the Silicon Doc and the CSV give `CZL` · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | DIRZ / DIRNZ, opcode table | `EEEE \| 1101011 \| CZI \| DDDDDDDDD \| 001000100 \| DIRx \| …` and `… \| CZI \| DDDDDDDDD \| 001000101 \| …` | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:2168-2169` |
| Against (same manual) | same | the DIRC / DIRNC, DIRH / DIRL and DIRRND opcode rows (the same Dest-immediate operand) | `CZL` | `:2088`, `:2089`, `:2109`, `:2110`, `:2148` |
| Against | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | the instruction encoding list | `EEEE 1101011 CZL DDDDDDDDD 001000100 DIRZ D/# {WCZ}`; `… 001000101 DIRNZ D/# {WCZ}` | `sources/silicon-doc/silicon-doc-text.txt:5366-5367` |
| Against | **P2 Instructions v35** (the CSV) | the DIRZ and DIRNZ rows | `EEEE 1101011 CZL DDDDDDDDD 001000100` / `001000101` | `…Sheet1.csv:377-378` |

**OUR FINDING.** The third FX bit is L (the Dest operand may be immediate), as in every other DIRx row;
`CZI` would mark a Src immediate, and these instructions' Src field is fixed.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** three Parallax documents; no bench run. · **Reached our KB?** **Diverges** —
`language/pasm2/dirz.yaml:4` and `dirnz.yaml` serve `CZL` and record the manual's `CZI` in
`encoding_notes` (`dirz.yaml:43`, `:50`; `dirnz.yaml:42`, `:57`). No KB change owed. Found by the
instruction-CSV reconciliation; filed 2026-11-27.

---

## E-043 — the PASM2 Manual's IN BRIEF lists ALTB's two-operand form twice and its one-operand form not at all · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | IN BRIEF, Register Indirection, the first ALTB row | syntax `ALTB D,{#}S`, description *"Alter D field of next instruction to D[13:5]."* | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:5574-5575` |
| Against (same table) | same | the second ALTB row; the other ALTx pairs | `ALTB D,{#}S` with *"… to (D[13:5] + S) & $1FF …"*; `ALTD D` then `ALTD D,{#}S` | `:5577-5578`, `:5580`, `:5583` |
| Against | **P2 Instructions v35** (the CSV) | the two ALTB rows (the second marked alias) | `ALTB D,{#}S` and `ALTB D` | `…Sheet1.csv:144-145` |
| Against | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | the alias list | `ALTB register = ALTB register,#0` | `sources/silicon-doc/silicon-doc-text.txt:5469` |
| The same slip (another document) | **P2X8C4M64P Datasheet**, 2022/11/01 | p.44, Register Indirection instruction table, the first ALTB row; its own ALTD…ALTSW pairs give the one-operand form first | `ALTB D,{#}S   Alter D field of next instruction to D[13:5].` then `ALTB D,{#}S   … (D[13:5] + S) & $1FF …` | `sources/p2-datasheet/p2-datasheet-text.txt:1969-1970` (added 2026-11-27, the Datasheet residual pass) |

**OUR FINDING.** The first row's description is the one-operand form's, so its syntax cell should read
`ALTB D`; as printed, the table gives the two-operand syntax twice. The Datasheet's instruction table
carries the same row.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** three Parallax documents; no bench run. · **Reached our KB?** **Never carried** —
`language/pasm2/altb.yaml:14-15` lists both forms. Found by the instruction-CSV reconciliation;
filed 2026-11-27.

---

## E-044 — the PASM2 Manual's Conditions table describes `IF_NOT_00` (`%1110`) as "C clear and Z clear" and `IF_NC_OR_NZ` (`%0111`) as "(C = 1 or Z = 0)" · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | Conditions table; the same two wordings in the opening list | `IF_NOT_00 \| %1110 \| if C clear and Z clear (C = 0 and Z = 0)`; `IF_NC_OR_NZ \| %0111 \| if C clear or Z clear (C = 1 or Z = 0)` | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:2026`, `:2007`; `:224`, `:205` |
| Against (same table) | same | the rows sharing each encoding | `IF_C_OR_Z \| %1110 \| if C set or Z set`; `IF_NZ_OR_NC \| %0111 \| … (Z = 0 or C = 0)` | `:2004`, `:2017` |
| Against | **P2 Instructions v35** (the CSV) | the prefix rows | `IF_NOT_00 … 1110 … alias, Execute <inst> if C = 1 or Z = 1.`; `IF_NC_OR_NZ … 0111 … Execute <inst> if C = 0 or Z = 0.` | `…Sheet1.csv:482`, `:456` |

**OUR FINDING.** Each encoding is right and its words are not. `IF_NOT_00` is the negation of `IF_00`,
"C set or Z set", as its own encoding, the row that shares it and the CSV say; the manual repeats
`IF_00`'s words. `IF_NC_OR_NZ`'s words are right and its parenthesis is not: `C = 0 or Z = 0`. One
conflict class (the wording against the encoding), two rows.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** the manual's own encodings and rows, and the CSV; no bench run. · **Reached our KB?**
**Never carried** — `concepts/instruction_encoding_key.yaml:107` and
`concepts/conditional_execution.yaml:120` file `IF_NOT_00` under `1110` with `IF_C_OR_Z`. Found in
passing by the instruction-CSV reconciliation; filed 2026-11-27.

---

## E-045 — the Spec Sheet pairs the DAC's 3 ns with 75 ohm; the Datasheet pairs the 3 ns with its 120-ohm DAC and lists 75 Ω as a separate 2.0 V mode · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Spec Sheet** (P2X8C4M64P), 10/13/2021 | Hardware Function Highlights | `DAC: 64 x 16-bit, 3 ns 75 ohm` | `sources/p2-spec-sheet/p2-spec-sheet-text.txt:38` |
| Against | **P2X8C4M64P Datasheet**, 2022/11/01 | p.3, features | *"8-bit, 120-ohm (3ns) and 1k-ohm DACs with 16-bit oversampling, noise, and high/low digital modes"* | `sources/p2-datasheet/p2-datasheet-text.txt:109` |
| Also | same | p.24, Pin Mode table (M) | `DAC 123.75 Ω, 3.3 V` and `DAC 75 Ω, 2.0 V` (two of the four DAC modes) | `:1118`, `:1119` |

**OUR FINDING.** The two documents attach the 3 ns to different impedances: the Spec Sheet to 75 ohm,
the Datasheet to its 120-ohm DAC. 75 Ω is a real Datasheet figure (the 2.0 V mode), so the Spec Sheet
did not invent it; neither document says what the 3 ns measures or under which mode it holds, so the
documents cannot settle which pairing is right. The conflict between them is confirmed; which side is
wrong is not.

**Would it disappear if Parallax fixed the document tomorrow?** Yes — either document naming one
impedance for the 3 ns removes it. Erratum.

**Evidence tier:** documentary against documentary; no bench run. · **Reached our KB?** **Never
carried** (the Spec Sheet's pairing): `architecture/smart_pins.yaml:51` serves the Datasheet's
*"120-ohm (3ns)"*; `hardware/addon-hd-audio.yaml:129-130`,
`language/spin2/symbols/spin2-builtin-symbols-complete.yaml:1160`, `:1173` and
`application-notes/p2an003-dac-analog-signal-generation.yaml:146` list 123.75 Ω and 75 Ω as modes with
no time. Grepped 2026-11-27. Found by the Spec Sheet ingestion's Datasheet check
(`sources/p2-spec-sheet/p2-spec-sheet-complete-extraction-audit.md`, claim row 32); filed 2026-11-27.

---

## E-046 — the Silicon Doc misspells two instruction names: `ZCONT` for `XCONT` and `SETXFREQ` for `SETXFRQ` · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | EVENTS, the event list, events 10 and 11 | *"Streamer is ready for another command, established by XINIT/XZERO/ZCONT"*; *"Streamer ran out of commands, established by XINIT/XZERO/ZCONT"* | `sources/silicon-doc/silicon-doc-text.txt:2286-2287` |
| The claim | same | STREAMER, the dated Goertzel note | *"… due to SETXFREQ's D being a non-power …"* | `:1705` |
| Against (same document) | same | event 12, the next line; the instruction list | *"… established by XINIT/XZERO/XCONT"*; `SETXFRQ D/# - Set NCO frequency` | `:2288`; `:1281` |

**OUR FINDING.** Neither `ZCONT` nor `SETXFREQ` is an instruction; the document's own neighbouring lines
spell the real ones, `XCONT` and `SETXFRQ`. Both slips are in the DOCX itself (an unmarked render of
`word/document.xml`), so they are the document's, not the capture's.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** the document against itself. · **Reached our KB?** **Never carried** (`grep -rl
'XZERO/ZCONT\|SETXFREQ'` over `deliverables/ai/P2/`, 2026-11-27). Found while reconciling the
Silicon Doc's legacy analysis files (`sources/silicon-doc/silicon-doc-complete-extraction-audit.md`, the
2026-11-27 section); filed 2026-11-27.

---

## E-047 — the Silicon Doc's CORDIC prose prints the operand form as `D/#,S,#` on eight lines; its own QMUL line and encoding table give `D/#,S/#` · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | CORDIC SOLVER, the instruction lines for QDIV (×2), QFRAC (×2), QSQRT, QROTATE (×2) and QVECTOR | e.g. `QDIV    D/#,S,#		- Divide {$00000000:D} by S` | `sources/silicon-doc/silicon-doc-text.txt:3333-3381` |
| Against (same document) | same | the same section's QMUL line; the instruction encoding table | `QMUL    D/#,S/#		- Multiply D by S`; `EEEE 1101000 1LI DDDDDDDDD SSSSSSSSS QDIV D/#,S/#` and the other rows | `:3321`; `:5226-5231` |

**OUR FINDING.** The S operand takes a register or an immediate (`S/#`), as the encoding table's `I`
bit and the section's own QMUL line show; `S,#` is a slip repeated on the eight lines.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** the document against itself. · **Reached our KB?** **Never carried** (`grep -rl
'D/#,S,#'` over `deliverables/ai/P2/`, 2026-11-27). Found while reconciling the Silicon Doc's legacy
analysis files; filed 2026-11-27.

---

## E-048 — the P2 Edge Mini Breakout guide says each of the 64 I/O pins connects to an accessory header; its own overview, features and drawings give 40 pins on five headers · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Edge Mini Breakout Board (#64019)** guide v1.1, 11/30/2020 | p.5, §6 *I/O Pin Accessory Headers (with 5V output)* | *"With the P2 Edge Module plugged in, Each of the Propeller 2's 64 smart I/O pins connect to an accessory header, in specific groups of eight."* | `sources/edge-mini-breakout/edge-mini-breakout-text.txt:176-180` |
| Against (same document) | same | p.1 overview; p.2 features | *"Forty of the P2 Edge Smart I/O pins are available at five 0.1" pin header sockets …"*; *"40 Smart I/O pins brought out to 0.1" 2x6 way P2 accessory headers"* | `:18-20`; `:35` |
| Against (same document) | same | p.1, P32-P55 | reached *"by adding jumper wires on the bottom side of the PCB to the mini prototyping"* areas, not a header | `:26` |

**OUR FINDING.** Five headers of eight I/O pins carry 40 pins (P0-P31 and P56-P63); P32-P55 are not on
a header. The §6 sentence reads as if it was carried over from a board that brings all 64 out. The
p.5-p.6 figure of a P48-P55 header (image object 36 in the guide's image catalog) shows a header this
board does not have, the same slip in a picture.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** the document against itself (three statements and the p.10 drawings against one
sentence and one figure). · **Reached our KB?** **Follows the right statements** —
`hardware/edge-mini-breakout.yaml:28`, `:31`, `:38-41` serve 40 accessible pins and P32-P55 not on
headers (grepped 2026-11-27). Found by the Edge Mini Breakout re-extraction
(`sources/edge-mini-breakout/edge-mini-breakout-complete-extraction-audit-2026-11-27.md`); filed
2026-11-27.

---

## E-049 — the PAT event flag is described as "set whenever" the SETPAT condition holds; it is set when the condition becomes true · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**EVENTS**, *POLLPAT/WAITPAT event flag* | *"Cleared on SETPAT"* · *"Set whenever (INA & D) != S after 'SETPAT D/#,S/#' with C=0 and Z=0."* (and the three other C/Z lines) · *"Also cleared on POLLPAT/WAITPAT/JPAT/JNPAT."* | `sources/silicon-doc/silicon-doc-text.txt:2157-2162` |
| Same wording | **PASM2 Manual**, 2022-11-01 | POLLPAT and WAITPAT, *Explanation* | *"The pin-pattern-detected event flag is set whenever the masked input pins match or don't match the pattern described by a previous SETPAT instruction."* | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:3353`, `:4305` |
| Context (same document) | Silicon Doc | §EVENTS, the event list | *"Event 8 = A pattern match or mismatch occurred on either INA or INB"* | `silicon-doc-text.txt:2047` |

**OUR FINDING.** Read as a level, set for as long as the condition holds, the "Set whenever" lines do not
describe the flag; read as an event, the words fit, but the document does not say which. **What the chip
does is a bench result:** `EF-193` (`CONFIRMED`, `EF-INDEX.md:234`; ledger `:3004`, relation `:3007`) found
the flag set when the condition went from false to true, and not by a condition already true at the
`SETPAT`; `EF-194` (`CONFIRMED`, `EF-INDEX.md:235`; ledger `:3017`, relation `:3020`) found that a
condition still true after a `POLLPAT` did not set the flag again within 32 clocks. Their *Coverage* names
what was not tested; this row does not restate them.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: state that the flag is set on entry
into the condition. Erratum.

**Evidence tier:** the documents read directly, plus `EF-193` and `EF-194`. · **Reached our KB?** **Follows
the documents:** `language/pasm2/setpat.yaml:16-17`, `pollpat.yaml:10-13`, `waitpat.yaml:27`; the served
conflict is F-685. Grepped 2026-11-27. Found by the bench-versus-document class search over the EF relation
lines; filed 2026-11-27.

---

## E-050 — the XMT flag is described as "set whenever the streamer is ready for a new command" and event 10 as "established by XINIT/XZERO/ZCONT"; an idle streamer with an empty buffer, or a lone XINIT, does not set it · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**EVENTS**, *POLLXMT/WAITXMT event flag* | *"Cleared on XINIT/XZERO/XCONT."* · *"Set whenever the streamer is ready for a new command."* · *"Also cleared on POLLXMT/WAITXMT/JXMT/JNXMT."* | `sources/silicon-doc/silicon-doc-text.txt:2174-2176` |
| The claim | same | §EVENTS, the event list; the interrupt-source list | *"Event 10 = Streamer command buffer is empty - it's ready to accept a new command"*; *"Streamer is ready for another command, established by XINIT/XZERO/ZCONT"* | `:2049`; `:2286` (its `ZCONT` spelling is E-046) |
| Same wording | **PASM2 Manual**, 2022-11-01 | POLLXMT and WAITXMT, *Explanation* | *"The streamer-empty event flag is set whenever the streamer is ready for a new command."* | `sources/pasm2-manual/pasm2-manual-text-2026-11-27.txt:3420`, `:4362` |

**OUR FINDING.** Read as a level, `:2175` does not describe the flag, and neither does `:2049`; and `:2286`
names `XINIT` among the commands that establish the event. **What the chip does is a bench result:**
`EF-195` (`CONFIRMED`, `EF-INDEX.md:236`; ledger `:3030`, relation `:3033`) saw no flag from an idle streamer
with an empty buffer, or after a lone `XINIT`; `EF-196` (`CONFIRMED`, `EF-INDEX.md:237`; ledger `:3043`,
relation `:3046`) saw it set after a queued `XCONT` took over, and after a lone `XCONT` or `XZERO`. Their
*Coverage* names what was not tested; this row does not restate them.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: state what sets the flag. Erratum.

**Evidence tier:** the documents read directly, plus `EF-195` and `EF-196`. · **Reached our KB?** **Follows
the documents:** `language/pasm2/pollxmt.yaml:10`, `waitxmt.yaml:27`, `architecture/event_system.yaml:39`,
`:132`; served conflict F-686. Grepped 2026-11-27. Found by the class search; filed 2026-11-27.

---

## E-051 — the Silicon Doc says `$1F8..$1FF` "cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG"; a block write puts values in the hub for six of them · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**FAST BLOCK MOVES** | *"RAM registers $1F8..$1FF are special-purpose registers which cannot be transferred to hub RAM via SETQ+WRLONG/WMLONG."* | `sources/silicon-doc/silicon-doc-text.txt:3276` |

**OUR FINDING.** For six of the eight registers the sentence does not hold. `EF-202` (`CONFIRMED`,
`EF-INDEX.md:243`; ledger `:3121`, relation `:3124`): a `SETQ`+`WRLONG` block write from cog `$000` put
values equal to the program's PTRA, PTRB, DIRA, DIRB, OUTA and OUTB into the hub longs for `$1F8..$1FD`. Its
*Coverage* says the run cannot tell whether the hub got the register or the cog RAM behind it, and
`WMLONG` was not run; this row does not claim which. Context only: `EF-203` (`CONFIRMED`,
`EF-INDEX.md:244`; relation `:3137`, silent on the value) found the hub longs for `$1FE` and `$1FF` written
too.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: state what a block write puts in the
hub for these addresses. Erratum.

**Evidence tier:** the document read directly, plus `EF-202` (and `EF-203` as context). · **Reached our
KB?** **Follows the document:** `language/pasm2/wrlong.yaml:20`, `concepts/setq_block_ops.yaml:229`; served
conflict F-689. Grepped 2026-11-27. Found by the class search; filed 2026-11-27.

---

## E-052 — "Interrupts will be ignored during REP looping" against the same document's interrupt-branch conditions · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**INSTRUCTION REPEATING** | *"Any branch within the repeating instruction block will cancel REP activity. Interrupts will be ignored during REP looping."* | `sources/silicon-doc/silicon-doc-text.txt:775` |
| Against (same document) | same | §**INTERRUPTS**, the branch conditions | *"When an interrupt event occurs, certain conditions must be met during execution before the interrupt branch can happen:"* · *"REP must not be executing or active"* · *"Once these conditions are all met, any pending interrupt is allowed to branch"* | `:2347`, `:2352`, `:2357` |

**OUR FINDING.** Read literally, `:775` says an interrupt during a REP is lost; the same document's branch
conditions say it is held pending until the REP ends. **The chip's side is a bench result:** `EF-157`
(`CONFIRMED`, `EF-INDEX.md:198`; ledger `:2532`, relation `:2535`) agrees with `:2352`; its *Coverage* names
what was not tested, including the debug interrupt.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: "held until the block ends" in place
of "ignored". Erratum.

**Evidence tier:** the document against itself, plus `EF-157`. · **Reached our KB?** **Serves both:**
`language/pasm2/rep.yaml:19` and `concepts/rep_instruction.yaml` carry "ignored during REP looping";
`rep.yaml:20` and `rep_instruction.yaml:67` carry the pending-branch rule. Served conflict F-661. Grepped
2026-11-27. Found by the class search; filed 2026-11-27.

---

## E-053 — the USB upper pin's IN after DIRH: the Silicon Doc's "goes high whenever … room" and "wait for IN" against the Hardware Manual's write-first order · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**SMART PINS**, `%11011` USB host or device | *"This pin's IN goes high whenever the two-level FIFO output buffer in the USB smart pin has room for another byte"* · *"To affect the line states or send a packet, wait for the upper pin's IN to be high"* | `sources/silicon-doc/silicon-doc-text.txt:4589`, `:4595` |
| Against | **P2 Hardware Manual**, 2022-11-01 | §**USB Host/Device (%11011)** | *"This pin's IN is raised whenever the output buffer empties"* · *"To send a packet, first do a 'WYPIN #$80,lowerpin'. Then, after each IN rise on the upper pin, do a 'WYPIN byte,lowerpin'"* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:1491`, `:1502` |

**OUR FINDING.** The documents give different rules for the first write after DIRH. **What the chip does,
in the tested window, is a bench result:** `EF-249` (`CONFIRMED`, `EF-INDEX.md:290`; ledger `:4141`, relation
`:4144-4148`) and `EF-250` (`CONFIRMED`, `EF-INDEX.md:291`; relation `:4176`): with nothing written, IN did
not rise in the window, so `:4589` read as a level does not describe it and `:4595`'s wait could not end
before the first write; a first write without that wait was output and raised IN, as `HM:1502`'s order has
it. Their *Coverage* bounds the window (no read in the first 20,000 clocks; device mode untested).

**Would it disappear if Parallax fixed the document tomorrow?** Yes: one rule for the first write after
DIRH. Erratum.

**Evidence tier:** the two documents read directly, plus `EF-249` and `EF-250`. · **Reached our KB?**
`architecture/smart-pins/smart-pin-11011-usb-host-device.yaml:44` serves the Silicon Doc's wait rule; `:45`
says the post-DIRH question is not documented (F-715). Grepped 2026-11-27. Found by the class search; filed
2026-11-27.

---

## E-054 — the Silicon Doc's USB baud example writes `WXPN` for `WXPIN` · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**SMART PINS**, `%11011`, the D.[13..0] baud paragraph | *"… you could do 'WXPN ##$C000 \| $2666,lowerpin'."* | `sources/silicon-doc/silicon-doc-text.txt:4587` |
| Against (same document) | same | the paragraph above | *"WXPIN is used on the lower pin to establish the specific USB mode and set the baud rate."* | `:4581` |
| Against | **P2 Hardware Manual**, 2022-11-01 | §**USB Host/Device (%11011)** | *"… you could do 'WXPIN ##$E666,lowerpin'."* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:1490` |

**OUR FINDING.** `WXPN` is not an instruction; the example means `WXPIN`. Its operand, `$C000 | $2666`, is
`$E666`, the Hardware Manual's value. The slip is in the DOCX itself (`word/document.xml`), so it is the
document's.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** the document against itself and the Hardware Manual. · **Reached our KB?** **Never
carried:** no `WXPN` under `deliverables/ai/P2/`; the USB page writes `WXPIN`. Grepped 2026-11-27. Found in
the Silicon Doc carriage walk (`sources/silicon-doc/carriage-walk-2026-11-07/range-7.md:66`); filed
2026-11-27.

---

## E-055 — a live WRPIN between USB drive and sniffer: the Hardware Manual says no reset is needed; the Silicon Doc says smart-pin modes are configured only with DIR low · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Hardware Manual**, 2022-11-01 | §**USB Host/Device (%11011)** | *"Using D data of %0_11011_0 will disable output drive and effectively create a USB 'sniffer'. A new WRPIN can be done to effect such a change without resetting the smart pin."* | `sources/p2-hardware-manual/p2-hardware-manual-text-2026-11-27.txt:1489` |
| Against | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**SMART PINS**, the configuration paragraphs | *"A smart pin should be configured while its DIR bit is low, holding it in reset."* · *"… This is why smart pin modes should be selected and configured only while DIR is low."* | `sources/silicon-doc/silicon-doc-text.txt:3854`, `:3856` |
| Context (Silicon Doc, the same mode) | same | `%11011` | *"Using D data of %0_11011_0 will disable the output drive and effectively create a USB 'sniffer'."* (no reset statement either way) | `:4579` |

**OUR FINDING.** The Hardware Manual gives an exception — a live `WRPIN` between the drive and sniffer
words — that the Silicon Doc's general rule does not admit. **What the chip does in that case is a bench
result:** `EF-093` (`CONFIRMED`, `EF-INDEX.md:134`; ledger `:1694`, Grounds `:1706-1708`) found the live
change took effect without a reset. Its *Limits* are one pair, full speed, host mode, and a change of `TT`
only; the Silicon Doc's reason is a change of the *selected mode*, which `EF-093` did not make. This row
claims no more than the tested case.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: the general rule names the exception,
or the manual qualifies it. Erratum.

**Evidence tier:** the two documents read directly, plus `EF-093`. · **Reached our KB?** **Follows the
Hardware Manual, citing the bench:** `smart-pin-11011-usb-host-device.yaml:21-25`. Grepped 2026-11-27. Found
by the class search; filed 2026-11-27.

---

## E-056 — TRGINT1..3 "regardless of STALLI mode": read as the interrupt branch, it is not so; STALLI holds the branch · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Instructions v35 – Rev B/C Silicon** (the instruction CSV) | TRGINT1..3, *Description* | *"Trigger INT1, regardless of STALLI mode."* (INT2, INT3 likewise) | `sources/p2-instructions-csv/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:328-330` |
| Same sentence | **P2 Datasheet**, 2022/11/01 | p.44, the instruction table, TRGINT1..3 | *"Trigger INT1, regardless of STALLI mode."* | `sources/p2-datasheet/p2-datasheet-text.txt:1958-1960` |
| Same sentence | **PASM2 Manual**, 2022-11-01 | the *Interrupts* group list; the instruction summary | *"Trigger interrupt 1; regardless of STALLI mode"*; *"Trigger INT1, regardless of STALLI mode."* | `pasm2-manual-text-2026-11-27.txt:587-589`, `:5556` |
| Against | **Propeller 2 Documentation**, v35 (Rev B/C silicon) | §**INTERRUPTS** | *"The STALLI instruction can be used to hold off INT1, INT2 and INT3 interrupt branches indefinitely, while the ALLOWI instruction allows those interrupt branches to occur."* | `sources/silicon-doc/silicon-doc-text.txt:2272` |

**OUR FINDING.** "regardless of STALLI mode" names neither the trigger nor the branch. **Filed for one
reading only, the one the bench entry's Grounds contradict:** read as "the INT1 branch happens regardless
of STALLI", it disagrees with `:2272`. `EF-112` (`CONFIRMED`, `EF-INDEX.md:153`; ledger `:2002`, Grounds
`:2007`) found that `TRGINT1` under `STALLI` branched only after `ALLOWI`. Read as "the trigger is
registered regardless", the Grounds say it agrees, and this row does not file it. The entry's heading states
the result as "unlike" the sentence without that qualification; `EF-INDEX.md` records this as **RD-6**
(`:316`). Context: `EF-167` (`CONFIRMED`, `EF-INDEX.md:208`; relation `:2665`) found the same in hub
execution. INT2 and INT3 carry the same wording and are not measured.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: "the trigger is held until ALLOWI
under STALLI". Erratum.

**Evidence tier:** the documents read directly, plus `EF-112` (see RD-6) and `EF-167`. · **Reached our
KB?** **Diverges:** `language/pasm2/trgint1.yaml:13-15`, `:30` serve the held branch and name the table's
sentence. Grepped 2026-11-27. Found by the class search; filed 2026-11-27.

---

## E-057 — Spin2 v55 gives −1 for COGSPIN/COGINIT with no cog free; the expression returns `$8000_000F` · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Spin2 Documentation** v55 | Built-In Methods, Table 26 *Hub Methods*, the COGSPIN and COGINIT rows | *"… returns cog's ID if used as an expression element, -1 = no cog free."* (both rows) | `sources/spin2-v55/spin2-v55-text-2026-11-27.txt:2431-2432` |
| Against (the code that runs) | **Spin2 interpreter** v55 | the COGINIT handler | `coginit x,y wc` then `_ret_ bitc x,#31` | `external-inputs/source-code/spin-interpreter/v55/Spin2_interpreter.spin2:1104-1105` |
| Context | **Propeller 2 Documentation**, v35 | §**STARTING AND STOPPING COGS** | *"Otherwise, C will be set and D will be overwritten with $F."* | `sources/silicon-doc/silicon-doc-text.txt:386` |

**OUR FINDING.** With no cog free, the documented −1 is not the value returned. **What the chip returns is a
bench result:** `EF-120` (`CONFIRMED`, `EF-INDEX.md:161`; ledger `:2066`, Grounds `:2071`), matching the
interpreter code above. Its *Limits* are the new-cog selector only.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: the value, or "negative", in the two
rows. Erratum.

**Evidence tier:** the document, the interpreter listing, plus `EF-120`. · **Reached our KB?**
**Diverges:** `language/spin2/methods/coginit.yaml:54`, `cogspin.yaml:54` serve `$8000_000F` and name the
−1. Grepped 2026-11-27. Found by the class search; filed 2026-11-27.

---

## E-058 — the instruction tables mark SKIPF in hub execution `ILLEGAL`; the Silicon Doc says it reverts to SKIP behaviour there · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Instructions v35 – Rev B/C Silicon** | SKIPF, the two Hub Exec clock columns | `2,ILLEGAL,2,ILLEGAL` | `…/P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv:350` |
| Same | **P2 Datasheet**, 2022/11/01 | p.41, the instruction table, SKIPF | `2 / ILLEGAL` | `p2-datasheet-text.txt:1770` |
| Same | **PASM2 Manual**, 2022-11-01 | the instruction summary, SKIPF | `2 / ILLEGAL` | `pasm2-manual-text-2026-11-27.txt:5152` |
| Against | **Propeller 2 Documentation**, v35 | §**INSTRUCTION SKIPPING** | *"If SKIPF is used in hub exec, it will revert to SKIP behavior, canceling instructions in the pipeline, instead of stepping over them."* | `silicon-doc-text.txt:856` |

**OUR FINDING.** The tables mark the case illegal; the Silicon Doc describes what it does. **What the chip
does is a bench result:** `EF-122` (`CONFIRMED`, `EF-INDEX.md:163`; ledger `:2080`, Grounds `:2085`) and
`EF-166` (`CONFIRMED`, `EF-INDEX.md:207`; relation `:2652`) agree with `:856`. Whether `ILLEGAL` means "not to
be used" is for Parallax to say; this row records the disagreement and does not claim the use is supported.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: one statement in the tables and the
text. Erratum.

**Evidence tier:** the documents read directly, plus `EF-122` and `EF-166`. · **Reached our KB?**
`language/pasm2/skipf.yaml:18-19` serve the measured behaviour and name the `ILLEGAL`. Grepped 2026-11-27.
Found by the class search; filed 2026-11-27.

---

## E-059 — the PASM2 Manual's S-branch pages give `##Label` "a 20-bit signed offset … added to PC as-is" in cog execution; the assembled backward form does not reach its label there · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **PASM2 Manual**, 2022-11-01 | *Explanation* of DJF/DJNF, DJZ/DJNZ, IJZ/IJNZ, JATN/JNATN, JCTx/JNCTx, JFBW/JNFBW | *"… use ##Label (or insert a prior AUGS instruction) for a 20-bit signed offset (a range of -524288 to +524287). … it is added to PC as-is when in Cog/LUT execution mode and is multiplied by 4 then added to PC when in Hub execution mode"* | `pasm2-manual-text-2026-11-27.txt:2193`, `:2210`, `:2614`, `:2649`, `:2674`, `:2691` |
| Same sentence | same | the other S-branch pages | as above | `:2707`, `:2724`, `:2740`, `:2768`, `:2785`, `:2800`, `:2816`, `:2832`, `:4166`, `:4183`, `:4198`, `:4216` |
| Context | **Propeller 2 Documentation**, v35 | the instruction-set summary | the family as `rel_imm9/ind_reg20`; `DJNZ register,##far_away` | `silicon-doc-text.txt:5566`, `:5571-5575` |

**OUR FINDING.** Assembled as the assembler encodes it (an 18-bit count in the augmented field), a backward
`##label` in cog execution does not reach its label; in hub execution it does, as the manual's hub clause
says. **What the chip does is a bench result:** `EF-136` (`CONFIRMED`, `EF-INDEX.md:177`; ledger `:2259`,
relation `:2262`; 42 instructions), with context from `EF-200` (`:241`), `EF-107` (`:148`) and `EF-137`
(`:178`). **The bench does not separate the sentence from the encoding the assembler emits;** this row
records only that the sentence does not describe what the assembled form does in cog execution.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: state the field the form carries and
its cog-execution reach. Erratum.

**Evidence tier:** the manual read directly, plus `EF-136` (context `EF-107`, `EF-137`, `EF-200`). ·
**Reached our KB?** `language/pasm2/concepts/branch_addressing.yaml:97` serves the DJNZ case; `:100-101`
leave the others undocumented and name the 20-bit offset; served conflict F-669. Grepped 2026-11-27. Found by
the class search; filed 2026-11-27.

---

## E-060 — XORO32 is named "xoroshiro32+"; the chip computes the "++" form · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **P2 Instructions v35 – Rev B/C Silicon** | XORO32 | *"Iterate D with xoroshiro32+ PRNG algorithm and put PRNG result into next instruction's S."* | `…Sheet1.csv:413` |
| Same | **P2 Datasheet**, 2022/11/01 | p.38, the instruction table | the same sentence | `p2-datasheet-text.txt:1557` |
| Same | **PASM2 Manual**, 2022-11-01 | the instruction group list; the instruction summary | *"Create Xoroshiro32+ random value from D and store in next instruction's S value"*; the CSV sentence | `pasm2-manual-text-2026-11-27.txt:682`, `:4876` |
| Context | **Propeller 2 Documentation**, v35 | the revision table, the 2019_04_11 (Rev B) improvements | *"XORO32 improved."* | `silicon-doc-text.txt:69` |

**OUR FINDING.** Three documents name the algorithm "xoroshiro32+"; the Silicon Doc says only "improved";
none gives constants. **What the chip computes is a bench result:** `EF-168` (`CONFIRMED`,
`EF-INDEX.md:209`; ledger `:2675`, relation `:2678`) found xoroshiro32++ [13,5,10,9]; the "+" [14,2,7] form
it tested reproduced none of its values.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: name the "++" form and its constants.
Erratum.

**Evidence tier:** the documents read directly, plus `EF-168`. · **Reached our KB?** **Follows the
documents:** `language/pasm2/xoro32.yaml:13`, `:17`, `:19`, `:90`; served conflict F-651. Grepped 2026-11-27.
Found by the class search; filed 2026-11-27.

---

## E-061 — XZERO/XCONT are described as waiting "for the prior command's last clock cycle"; an XCONT into an empty command buffer returns at once · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 | §**STREAMER**, the instruction list | *"XZERO D/#,S/# - Issue command on final NCO rollover (waits), zeroing phase"*; XCONT likewise | `silicon-doc-text.txt:1283-1284` |
| The claim | same | §STREAMER, the XZERO/XCONT paragraph | *"XZERO and XCONT are used to maintain seamless streamer I/O, from command to command. They wait for the prior command's last clock cycle. If the streamer count has already run down to 0, there is no waiting."* | `:1407` |
| Against (same document) | same | §STREAMER, the command-buffer paragraph | *"There is a single-level command buffer in the streamer, enabling you to give it two initial commands before it makes you wait for the first command to finish before accepting another."* | `:1311` |

**OUR FINDING.** Read as the instruction stalling, `:1407` and `:1283-1284` disagree with `:1311`; read as
the buffered command waiting, they fit, but the document does not say which. **What the chip does is a bench
result:** `EF-197` (`CONFIRMED`, `EF-INDEX.md:238`; ledger `:3056`, relation `:3059`) agrees with `:1311`.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: say that the command waits, and that
the instruction stalls only with the buffer occupied. Erratum.

**Evidence tier:** the document against itself, plus `EF-197`. · **Reached our KB?** **Follows the
document:** `language/pasm2/xcont.yaml:36`; served conflict F-687. Grepped 2026-11-27. Found by the class
search; filed 2026-11-27.

---

## E-062 — starting USB: one WRPIN covering both pins (Silicon Doc) against a WRPIN on each pin (Hardware Manual) · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Propeller 2 Documentation**, v35 | §**SMART PINS**, `%11011` | *"They can both be configured via a single WRPIN with D data of %1_11011_0."* · *"To start USB, clear the DIR bits of the intended two pins and configure them both using 'WRPIN #%1_11011_0,bothpins'."* | `silicon-doc-text.txt:4579`, `:4593` |
| Against | **P2 Hardware Manual**, 2022-11-01 | §**USB Host/Device (%11011)** | *"They can be configured via WRPIN with identical D data of %1_11011_0."* · *"To start USB, clear the DIR bits of the intended two pins and configure them each via WRPIN."* | `p2-hardware-manual-text-2026-11-27.txt:1489`, `:1494` |

**OUR FINDING.** The documents give different start procedures, each without the other. **Neither is shown
wrong:** `EF-238` (`CONFIRMED`, `EF-INDEX.md:279`; ledger `:3835`, relation `:3838-3841`) found both gave the
same start, at full speed in host mode with the per-pin `WRPIN`s consecutive. Its *Coverage* names what was
not tested (low speed, device mode, a gap between the two). As in E-037, a disagreement neither side of which
is shown wrong is still an erratum.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: one procedure, or a statement that
either works. Erratum.

**Evidence tier:** the two documents read directly, plus `EF-238`. · **Reached our KB?**
`smart-pin-11011-usb-host-device.yaml:43` serves the single `WRPIN` and names the other (F-713). Grepped
2026-11-27. Owed by E-037; filed 2026-11-27.

---

## E-063 — Spin2 v55: a condition on the DEBUG BRK "has no effect"; it gates the 8-bit code · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Spin2 Documentation** v55 | the version-history table, the v50 entry | *"Because the BRK instruction used for DEBUG is handled early in the pipeline, a condition has no effect, though an _RET_ will execute normally."* | `spin2-v55-text-2026-11-27.txt:400` |
| Against | **Propeller 2 Documentation**, v35 | §**DEBUG INTERRUPT**, `BRK D/#` | *"Regardless of the execution condition, the BRK instruction will trigger a debug interrupt, if enabled. The execution condition only gates the writing of the 8-bit code"* | `silicon-doc-text.txt:2491` |

**OUR FINDING.** Filed only for the literal reading: the condition does not stop the break, but it is not
without effect, because it gates the code. `EF-085` (`CONFIRMED`, `EF-INDEX.md:126`; ledger `:1463`, Grounds
`:1478-1482`) agrees with `:2491`, stating the v55 sentence is "right about the break and, read literally,
wrong about the code". v55's next sentence (`:401`) is not in question.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: "a condition does not stop the break;
it gates only the code". Erratum.

**Evidence tier:** the two documents, plus `EF-085`. · **Reached our KB?** **Diverges:**
`language/pasm2/brk.yaml:43` and `debug.yaml:9` serve the code-gating behaviour. Grepped 2026-11-27. Found
by the class search; filed 2026-11-27.

---

The five DEBUG-display entries below share one evidence note: the bench entries for EF-025, 027, 030 and 031
do not record the display host (EF-031 says "both macOS + Windows"); the campaign's audit record
(`engineering/document-production/manuals/p2-debug-window-manual/audit/v55-vs-REF-reconciliation-2026-07-10.md:196`,
`:245`) states the runs were in PNut v55, and EF-052 records PNut v55 itself. PNut is the ground truth for
what a DEBUG display does.

## E-064 — v55 TERM: the default colour pairs name GREEN; the default green is `$00FF00`, the GREEN keyword `$09FF09` · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Spin2 Documentation** v55 | Graphical DEBUG Displays, Table 86 *TERM Instantiation*, COLOR row, Default | *"0 = ORANGE/BLACK · 1 = BLACK/ORANGE · 2 = GREEN/BLACK · 3 = BLACK/GREEN"* | `spin2-v55-text-2026-11-27.txt:4162-4168` |

**OUR FINDING.** The default column names GREEN for pairs 2 and 3. **What the tool renders is a bench
result:** `EF-025` (`CONFIRMED`, `EF-INDEX.md:66`; ledger `:93`, Grounds `:99`) found the default green distinct
from the GREEN keyword's colour. The orange pairs were not measured.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: give the default as `$00FF00`. Erratum.

**Evidence tier:** the document, plus `EF-025` (host: the note above). · **Reached our KB?** **Diverges:**
`language/spin2/debug-displays/term.yaml:33`. Grepped 2026-11-27. Found by the class search; filed 2026-11-27.

---

## E-065 — v55 LOGIC instantiation ranges: SAMPLES `4_to_2048`, SPACING `2_to_32`, LINESIZE `1_to_7` default 1 · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Spin2 Documentation** v55 | Graphical DEBUG Displays, Table 63 *LOGIC Instantiation* | `SAMPLES 4_to_2048 … 32` · `SPACING 2_to_32 … 8` · `LINESIZE 1_to_7 \| Set the line size. \| 1` | `spin2-v55-text-2026-11-27.txt:3678`, `:3679`, `:3681` |

**OUR FINDING.** The three ranges, and the LINESIZE default, are not what the window accepts: `EF-027`
(`CONFIRMED`, `EF-INDEX.md:68`; ledger `:111`, Grounds `:118`). Its ranges stand; its pixel-unit conclusion was
retracted by `EF-041` (RD-4, `EF-INDEX.md:314`) and is not used here.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: three cells. Erratum.

**Evidence tier:** the document, plus `EF-027` (host: the note above). · **Reached our KB?** **Diverges:**
`logic.yaml:38`, `:39`, `:42`. Grepped 2026-11-27. Found by the class search; filed 2026-11-27.

---

## E-066 — v55 SCOPE: the SIZE default is printed `255, 256` · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Spin2 Documentation** v55 | Table 68 *SCOPE Instantiation*, SIZE row | `SIZE width height \| Set the display size (32..2048 x 32..2048) \| 255, 256` | `spin2-v55-text-2026-11-27.txt:3766` |
| Context (same document) | same | Table 77 *FFT Instantiation*, SIZE row | `… \| 256, 256` | `:3887` |

**OUR FINDING.** The default width is 256: `EF-030` (`CONFIRMED`, `EF-INDEX.md:71`; ledger `:155`, Grounds
`:160`). It measured the width only.

**Would it disappear if Parallax fixed the document tomorrow?** Yes. Erratum.

**Evidence tier:** the document, plus `EF-030` (host: the note above). · **Reached our KB?** **Diverges:**
`scope.yaml:31`. Grepped 2026-11-27. Found by the class search; filed 2026-11-27.

---

## E-067 — v55 PLOT TEXTSTYLE: vertical justification `%10 = bottom, %11 = top` is reversed · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Spin2 Documentation** v55 | Table 83 (PLOT), TEXTSTYLE | *"%YY is vertical justification: %00 = middle, %10 = bottom, %11 = top."* | `spin2-v55-text-2026-11-27.txt:4083` |
| Context (agrees) | same | same | *"%XX is horizontal justification: %00 = middle, %10 = right, %11 = left."* | `:4084` |

**OUR FINDING.** On the vertical axis `%10` places text at the top and `%11` at the bottom; the horizontal
line agrees with the bench. `EF-031` (`CONFIRMED`, `EF-INDEX.md:72`; ledger `:163`, Grounds `:171`, re-verified
`:176-187`).

**Would it disappear if Parallax fixed the document tomorrow?** Yes: swap two words. Erratum.

**Evidence tier:** the document, plus `EF-031` (host: the note above). · **Reached our KB?** **Diverges:**
`plot.yaml:67`. Grepped 2026-11-27. Found by the class search; filed 2026-11-27.

---

## E-068 — v55 BITMAP Feeding table offers `RATE -1` at run time; there it freezes the display · `CONFIRMED`

| Side | Document @ edition | Where in that document | Verbatim | Our locator |
|---|---|---|---|---|
| The claim | **Spin2 Documentation** v55 | Table 89, *BITMAP Feeding*, RATE row | *"Set the number of pixels before each display update. 'RATE -1' sets the rate to the bitmap size."* | `spin2-v55-text-2026-11-27.txt:4289` |
| Context (same document, create message) | same | *BITMAP Instantiation*, RATE row | the same sentence | `:4280` |

**OUR FINDING.** Sent at run time, `RATE -1` does not set the rate to the bitmap size; auto-refresh stops.
`EF-052` (`CONFIRMED (PNut)`, `EF-INDEX.md:93`; ledger `:571`, `:580-581`). The create-message row is not in
question.

**Would it disappear if Parallax fixed the document tomorrow?** Yes: limit the −1 to the create message.
Erratum.

**Evidence tier:** the document, plus `EF-052` (PNut v55). · **Reached our KB?** **Diverges:**
`bitmap.yaml:47`, `:86`. Grepped 2026-11-27. Found by the class search; filed 2026-11-27.

---

## Part B — what would settle the open ones

| # | The question | What would settle it | Runnable here? |
|---|---|---|---|
| ~~**E-006**~~ | ~~On the **#64006A Control** board, does a pressed button make the P2 pin read **high** or **low**?~~ **Closed 2026-11-13:** E-006 is resolved as a misreading (the guide is self-consistent), so the question no longer stands; the released-state level is a gap for Phase 2 of the evidence-trust sprint | ~~A **bench test**: configure the pin, press the button, read `INA`. Or the board schematic from Parallax.~~ | ~~**Yes** — jumper-only rig, no external instrument. The result becomes an `EF-NNN` empirical finding and E-006 cites it.~~ — **not run** (question 6, 2026-11-10) |

---

## How an erratum gets here, and what happens after `RESOLVED`

`ingest-source` pass 6 (cross-source conflict audit) is the normal entry point: a conflict that
resolves to *"the source is wrong"* files here rather than to the corrections register or the gap
ledger. Defects found later — a manual audit, a semantic read of an example, a repopulation pass —
file here too.

**Reaching `RESOLVED` is not the end.** Three follow-ons, and the first is the one that gets skipped:

1. **If the KB `Diverges` from, or `Follows`, a wrong source — that is a correction.** File it to
   `P2KB-CORRECTION-FINDINGS.md` and fix the KB. **E-004 is the live example.**
2. **If a manual repeats it**, it is a manual correction too; route it the same way.
3. **If it was settled on the bench**, the result belongs in `P2-EMPIRICAL-FINDINGS.md` as `EF-NNN`,
   and this row cites it rather than restating it.
