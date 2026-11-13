# Visit 2 and 3 questions: need screen (2026-11-12)

Before any V2/V3 rig is built, each planned question (`engineering/planning/P2KB-EVIDENCE-TRUST-SPRINT-PLAN.md`
§9, Visits V2 and V3) is screened against the need test in `.claude/doctrine-overlay.md`, *The KB serves only
what changes the code an agent writes*, sharpened 2026-11-12: a condition earns study only if a user would
set out to reach it on purpose and getting it right is hard; otherwise the question is cut and its served
"not documented" line is cut in Phase 2, not measured. This is a judgement per question, not a sweep.

Facts per question (served lines, how it was listed, sources) come from a read-only survey of the served
tree, the plan, `engineering/analysis/2026-11-10-bench-catalogue.md` and the ingested sources. SD =
`engineering/ingestion/sources/silicon-doc/silicon-doc-text.txt`; HM = the hardware-manual text; served paths
are under `deliverables/ai/P2/`, `sp/` = `architecture/smart-pins/`, `SP` = `architecture/smart_pins.yaml`.

**Status: decided.** Stephen accepted all eleven cuts on 2026-11-12 ("yes accept all 11 cuts"). The CUT
rows get no rig and no VO row; their served "not documented" lines are cut in Phase 2's sweep.

## KEEP (15 rows)

| Id | Question | Why it passes | Served line(s) |
|---|---|---|---|
| E1 | Does OUT high enable the ADC in DAC modes %00010/%00011 (TT %00/%01), as EF-071 found for %00001? | SD 3944/3961 offer it as a feature ("measure loading on the DAC pin"); a user does it on purpose | `sp/…00010…:47,185`, `sp/…00011…:50,200`, `SP:377,415`, `silicon_errata.yaml:105` |
| E3 | Does the EF-071 result hold on a second pin pair? | the erratum's pin scope decides which pins a DAC user can trust; same rig as E1 | `silicon_errata.yaml:105` |
| F2–F4 | Which decides whether %11100 continuous mode keeps the first word: WYPIN gap, enable order, or clock rate? | starting an SPI-style transmit is deliberate, and the documented procedure (SD 4650) is easy to get out of order | `sp/…11100…:156,159`, `SP:495`, `language/spin2/methods/pinstart.yaml:23`, `language/pasm2/wypin.yaml:73` — these state EF-090's measured rule, not a gap, so Phase 2 scopes the claim rather than cutting a line |
| M3a | Can Z be less than X in %10101? | a user computing a ratio from Z and X must know the range | `sp/…10101…:41` |
| M3b | What does scope-mode Z hold above the 8-bit sample; must the ADC input mode be set separately? | setting up scope mode is deliberate and the set-up is not stated | `sp/…11010…:134,135` |
| M4-out | What does the pin **drive** while DIR is low, in %11000–%11011, %11101 and %11111? | a user configuring a pin on a live bus needs to know whether it glitches during set-up | `SP:492-494,496,498` (output part only); %11100 and %11110 already state it (`SP:495,497`, SD 4660, 4714) and serve as the rig's controls |
| M5 | Is a phase written by WXPIN during reset kept after DIRH in %00111? | phasing two NCO outputs is deliberate; SD 4006 says it works for %00110 | `sp/…00111…:26`, `SP:476`, `wxpin.yaml:147` |
| M6 | What do %11100/%11101 do with B = the pin's own state (no B selector)? | the served SPI guide's own example (`spi-implementation-guide.yaml:33`) omits the selector, so a user following it reaches this | `sp/…11100…:26`, `sp/…11101…:26`, `spi-implementation-guide.yaml:23-24,42-43` |
| M9 | The measured relation from X, Y and clock to %00110 output frequency | choosing Y for a wanted frequency is the mode's main use; no source states the formula | `sp/…00110…:20,164` |
| N1 | Capture lag for filt1–filt3 and the other taps | a user who filters inputs and captures with the streamer must align data to the lag | `SP:235` |
| N4 | Pin order inside wrap-around groups %101..%111 (P0–P7 segment) | streaming a set that spans those groups is deliberate | `streamer/pin-selection.yaml:97-98` |
| G1 | Does USB error [6] set at EOP SE0 > 2 or > 3 bit periods? | a host reads the error flag after every packet, and the documents conflict (SD 4623 vs HM 1507) | `sp/…11011…:77,84,94` |
| G2 | Do status bits [3]–[0] set at the documented J/K/SE0 durations? | plug-in detection and packet-complete tests (SD 4612, 4616) use them; the documents conflict | `sp/…11011…:80-84,94` |
| G3 | Is one WRPIN covering both pins the same as one per pin? | every USB user writes the start sequence; SD and HM differ | `sp/…11011…:43` |
| G5 | What does WXPIN D[14] do with the baud fixed (V3)? | switching full/low-speed idle levels is deliberate (SD 4581-4587) | `sp/…11011…:13,40-41` |

## CUT (11 rows) — the served "not documented" line is cut in Phase 2

| Id | Question | Why it fails |
|---|---|---|
| E2 | TT %10/%11 with a DAC smart-pin mode to enable the ADC | no scenario found for choosing OTHER as the ADC enable in a DAC mode |
| F1 | EF-015: does a second %10010 measurement arrive with no RDPIN between? | a user always reads the first result with RDPIN; the served loop is the measured case |
| M1 | RDPIN's C per mode (13 served lines) | in these modes C carries nothing a user reads; the served guidance (mask bit 31 or use inline RDPIN) already stops the wrong code |
| M2 | RDPIN or IN before the first sample, word or WYPIN | a correct program waits for IN; reading before it is the mistake |
| M3c | Offset from a Y write to the first %00101 base-period boundary | no scenario found that needs the sub-period start |
| M4-in | IN and Z while DIR is low | nothing is read from a pin held in reset on purpose |
| M7 | WXPIN issued during a serial transfer | reached only by racing a transfer still running |
| M8 | Two cogs DIR-high with opposing OUT at other drives | only misuse drives one pin two ways (EF-114 already covers the case that matters) |
| N2 | LUT read vs NCO advance order within a clock | no user decision depends on the same-clock order |
| N3 | Streamer and an active smart-pin output on the same pin | no scenario found for both on one pin on purpose |
| G4 | USB SE1 arms (V3) | HM 1510 names SE1 illegal; reached only by a fault or external driving |

(M4 is split: its output part is kept, its IN/Z part cut; counted once in each table.)

## Effect on the visits

- V2 keeps P-E (E1, E3), P-F (F2–F4 only), P-M (M3a, M3b, M4-out, M5, M6, M9), P-N (N1, N4), P-G (G1–G3).
- V3 keeps only G5. The continuity check stays its first arm. The SE1 arms go.
- The cut served lines (about 25, mostly the 13 RDPIN-C lines and the reset-state IN/Z lines) are listed
  for Phase 2's sweep, which applies the same test and cuts them rather than measuring them.
