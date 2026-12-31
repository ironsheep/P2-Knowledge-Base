# P2AN001: changes from v1.0.6 to v1.0.7

Page numbers are the updated PDF's. The note grew from 20 pages to 23; the added length is mostly the
named constants and method comments in the three programs.

`.yaml` paths are under `deliverables/ai/P2/`. "Companion" is
`application-notes/p2an001-single-pin-instrumentation-adc.yaml`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.0.7, December 2026 | New version |
| 2 | 2, 3, 5, 8, 9, 10, 14, 19, 20, 21 | Throughout | Readings are scaled by the pin group's measured VIO, entered as `FULLSCALE_UV`; 3.3 V is only nominal. A meter joins the hardware list | Companion; `architecture/io_pin_timing.yaml` (VIO 3.15 to 3.45 V) |
| 3 | 3, 7, 8, 12, 15 | How It Works, all programs | Each program reads out two samples before its first source switch, so three settling samples are always discarded | Companion |
| 4 | 4, 5, 6, 10, 11, 14, 15 | Harness, all programs | The loopback DAC is scaled to `$FF00`, its largest valid value | `architecture/smart-pins/smart-pin-00011-dac-16bit-pwm-dither.yaml` |
| 5 | 5–8, 10–13, 14–17 | All programs | Constants named, methods and locals documented, single-letter names replaced | Our Spin2 authoring standard |
| 6 | 6, 8, 11, 18, 20 | Base build, Recipes 2 and 4, Verify | A pin just below GIO is held at 0 instead of wrapping to a huge reading | Companion; `language/spin2/methods/muldiv64.yaml` |
| 7 | 10, 21 | Recipe 2, Pitfalls | Pins in one group share a VIO, not matching references; each pin is measured against its own | `architecture/pin-power-domains.yaml` |
| 8 | 10 | Recipe 2 | The three-pin technique is credited to the designer's forum post; no Parallax document gives a noise figure | Punch list PL-11 |
| 9 | 14, 16, 17 | Recipe 3 | Each filter stage keeps an average, not a growing sum, so deep stages no longer overflow. Start-up times and the comparison with the base build are corrected | Arithmetic: 32-bit overflow in the released program |
| 10 | 18 | Recipe 4 | New pitfall: 10 mA limit through the protection diode, with the smallest safe resistor worked out | `architecture/io_pin_timing.yaml` |
| 11 | 18 | Recipe 4 | Advice to match the on-chip resistor's temperature coefficient, to tie a capacitor to GIO, and to couple AC through a capacitor is removed | No `.yaml` file supports it; GIO is internal |
| 12 | 19 | Recipe 5 | 946 rotations at 50 Hz, not 947; "within about 0.1%" replaces "exactly" | Arithmetic |
| 13 | 20 | When it doesn't work | New entry: a steady but wrong reading | Follows from change 2 |
| 14 | 4, 20 | Pitfalls | The error floor is the measured figure, at most 9 mV on one P2. The resistor explanation and the 15 mV forum figure are removed | Companion |
| 15 | 20 | Pitfalls | New pitfall: one pin's references are not another's | `architecture/pin-power-domains.yaml` |
| 16 | 21 | Pitfalls | The bond-wire remark, the 320 MHz research-code remark and the "about 10 MHz up" claim are removed | No `.yaml` file supports them |
| 17 | 22 | References | The datasheet is listed | Source of changes 2 and 10 |
| 18 | 23 | Revision History | Row for 1.0.7 | New version |
| 19 | 1, 2, 3, 4, 14, 19, 20, 22 | Throughout | "Absolute" is defined as a result in volts, not an exact one. Resolution, drift, hum and calibration are described without promising more than was measured | Your review, 2026-12-28; EF-024 |
| 20 | 1, 9, 19, 20, 22 | Recipe 5 and mentions of it | "Power-line" replaces "mains", which is named once; the constant is `LINE_HZ` | Your review, 2026-12-28 |

## Programs

All three (`adc-single-pin-base`, `adc-three-pin`, `adc-filter-cascade`) conform to the authoring standard and
compile with `pnut-ts` 1.55.13. They match their printed listings. **None was run on hardware in this update.**

## Left as released

The programs change the ADC's source with a WRPIN while the pin runs. That stands: Question 1 in `CAMPAIGN.md` was
researched on 2026-12-28, and Chip Gracey's own ADC programs and our bench run EF-449 do the same.
