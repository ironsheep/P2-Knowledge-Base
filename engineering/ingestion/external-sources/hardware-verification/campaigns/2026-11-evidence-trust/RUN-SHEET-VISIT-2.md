# Run sheet — evidence-trust bench, Visit 2 (bare board), November 2026

Five programs, five loads. **Bare board, nothing attached, no jumpers.** Every program keeps to P0–P7 and
P32–P47 for anything it drives or configures. P-N's 32-pin capture also *reads* P8–P31 and P48–P63 as
inputs; it never drives or configures them.

Each question here passed the need screen
(`engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/need-screen.md`): a user would set out to do it,
and getting it right is hard. Every rig was reviewed by a fresh reader to READY before this sheet was written.

**For the run**
1. USB serial connected (DEBUG on P62/P63). Board on its 20 MHz crystal; each program sets 200 MHz at
   load and none changes the clock after that.
2. **No power-cycle is needed** before or between these loads. Load in any order.
3. Build each with `pnut-ts -d` (**1.55.12**) and load it to RAM with DEBUG on, one download per load.
   Check that the `DOWNLOAD TO RAM` line names the binary with the size in the table.
4. **Save the whole console output** of each load into `tests/logs/`, as before.
5. If the end marker does not appear within the hang limit, power-cycle, save the log as it is, and go
   on to the next program. That is a hang, not a result.
6. **No jumpers in Visit 2.** P-G's Visit-2 program reads the USB pair's pads through relative pin routing;
   a jumper left fitted from another session would change what it reads.

| # | Program (`tests/`) | `.bin` bytes | Pins in use (keep clear) | Runs | Hang limit | Ends with |
|---|---|---|---|---|---|---|
| 1 | `test-evidence-trust-pe-dac-adc-enable.spin2` | 22,238 | **P2–P5** (P2, P4 driven) | under 1 s | 30 s | `=== END ===` |
| 2 | `test-evidence-trust-pf-sync-tx-first-word.spin2` | 23,926 | **P4–P6** (driven or configured) | about 1 s | 30 s | `=== END ===` |
| 3 | `test-evidence-trust-pm-smart-pin-modes.spin2` | 33,434 | **P3–P6** (driven or configured) | about 5 s | 60 s | `=== END ===` |
| 4 | `test-evidence-trust-pn-filter-lag-wrap-order.spin2` | 28,802 | **P0–P7, P32–P47** (driven) | about 15 s (estimate) | 120 s | `=== END ===` |
| 5 | `test-evidence-trust-pg-usb-status-start.spin2` | 30,138 | **P0–P3** (P0/P1 driven, P2/P3 read) | under 10 s | 60 s | `=== END ===` |

**What each program asks**
- **P-E, DAC modes:** does OUT high switch the ADC on in the 16-bit dither DAC modes (%00010, %00011), as the
  published table says, or does the %00001 erratum (EF-071) extend to them; and does EF-071 hold on a second
  pin pair (P2/P3). Read both from the pin's read state and from the RQPIN accumulation.
- **P-F, sync-serial transmit:** what decides whether %11100 continuous mode keeps the first word — the gap
  between the two WYPINs, the order of the enable, or the clock rate — separating the two causes EF-090 could
  not tell apart.
- **P-M, smart-pin modes:** can %10101's Z be less than X after a late start; what scope mode's Z holds above
  the 8-bit sample, and whether the ADC input mode must be set separately; what each ADC, USB and serial mode
  holds the pin at during reset; whether a WXPIN phase written in reset survives DIRH in %00111; sync serial
  with B left as the pin's own state; and the measured %00110 NCO frequency against the candidate formulas.
- **P-N, streamer pin capture:** the capture lag of the input filters filt1–filt3 and the taps not yet
  measured; and the pin order inside the wrap-around groups %101..%111 (the P0–P7 and P40–P47 parts).
- **P-G, USB pair (no wiring):** when error bit [6] sets for an end-of-packet SE0 (over 2 or over 3 bit
  periods — the documents differ); when status bits [3]–[0] set for J, K and SE0; whether one WRPIN on both
  pins equals one per pin; and what WXPIN D[14] does to the idle levels, read through the routed pad monitors.

**Expected in the logs, not faults**
- P-M: the M4R ADC-loading lines may read `NOT EXERCISED`; that only means the ADC was idle there.
- P-N: lanes on pins the rig does not drive print as `-` or `u` in the lane maps; that is by design.
- P-G: if the full-speed write timing is too tight on this board, the full-speed G1/G2 cells read
  `NO READING` and a `PACING` line counts the failures; low speed then carries G1/G2.
- P-F: a `HISTORY observation` line may follow `HISTORY ... NO READING`.

**Reading it.** These labels mean that arm is not a result: `RIG FAIL` (a control or a premise missed),
`NO READING`, `NOT SEPARABLE` and `HUNG`. `OTHER` and `MIXED` are readings outside the expected ones, with
their raw values printed. Either way, send the log as it is.
