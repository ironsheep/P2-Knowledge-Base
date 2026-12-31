# P2AN004 — Example Library

The complete, runnable source for the worked recipes in **Application Note
P2AN004, "Read Real-World Sensors by Frequency, Rotation, and RC Timing on a P2
Pin."** Each file is extracted verbatim from the opus-master so the download and
the document never drift.

| File | Recipe | Demonstrates |
|---|---|---|
| `rc-decay-reader.spin2` | R1 (RC-decay reader) | charge-float-time RC sensor read, polled, via %10001 P_HIGH_TICKS |
| `light-to-freq-reader.spin2` | R2 (light-to-frequency) | TSL235R Hz reading (reciprocal counter) + Hz->irradiance |
| `quadrature-knob.spin2` | R3 (encoder instrument) | production encoder knob (clamp + preset + det4x + button) with a two-jumper self-test |

**Verification.** Every file compiles clean under `pnut-ts -d` (v1.55, `_clkfreq =
200_000_000`). Build with DEBUG enabled (`-d`) so the `debug()` output stream
appears.

- **R3 tests itself** — jumper pin 28->24 and 29->25 and the program drives its own
  A/B quadrature pattern, so it should read a *known* detent count (5, then 3)
  with no encoder attached. Remove the jumpers before connecting an encoder.
- **R1 and R2 need their sensors** — R1 needs an R-C sensor network on the pin; R2
  needs a TSL235R. Their absolute readings need calibrating against a reference
  (see the note's Verify sections).

**Packaging.** At release these files are published as `P2AN004-src.zip`
beside the PDF in `deliverables/documents/DOCs/`, with a download link in the
publication roster (per the app-note production convention — see
`../../APP-NOTE-CREATION-GUIDE.md` §6).
