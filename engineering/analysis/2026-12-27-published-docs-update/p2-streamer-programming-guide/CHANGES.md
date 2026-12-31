# P2 Streamer Programming Guide: changes from v1.1.4 to v1.1.5

Page numbers are the updated PDF's. `.yaml` paths are under `deliverables/ai/P2/`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.1.5, December 2026 | New version |
| 2 | 8 | Sources | *Spin2 Language Documentation v55* is the published name | The document itself |
| 3 | 10, 21 | NCO accuracy | Better than a part in ten million at pixel rates; up to 2.4 ppm at a 48 kHz sample rate | Worked out from the NCO's step, clock ÷ 2^31 (`architecture/streamer/nco-timing.yaml`) |
| 4 | 17 | DAC channels | X0–X3 are routed onto DAC0–DAC3, and each of those reaches the pins that match its number | `architecture/streamer/dac-routing.yaml` |
| 5 | 18 | Figure 3.1 | The "phase" label no longer runs into the note beside it | Seen on the page |
| 6 | 21, 22 | 3.5 Clock accuracy | The standard Edge module has the TCXO from its Rev C on; Rev A and Rev B have a crystal | `hardware/edge-standard-module.yaml`, `hardware/edge-32mb-module.yaml`, `hardware/p2-eval-board.yaml` |
| 7 | 24, 37, 55, 58 | D[23] in capture modes | It turns on the streamer's hub writes; `WRFAST` is a separate step that comes first | `architecture/streamer/modes-reference.yaml` |
| 8 | 24, 78 | Count field | 16 bits, and nothing checks it: a larger count spills into the pin and mode bits. At most 8,191 bytes in one 1-pin SPI command | `architecture/streamer/modes-reference.yaml` |
| 9 | 25 | XCONT and XZERO | They return in 2 clocks when the buffer is empty, and wait only when a command is already queued | `architecture/streamer/overview.yaml` |
| 10 | 27, 29, 92 | Pin side of the output modes | Needs DIR high (not `WRPIN`) and OUT low | `architecture/streamer/pin-selection.yaml` |
| 11 | 27 | 5.1 New caution | Two things that can overwrite a LUT in use: the Spin2 interpreter, and the paired cog | `architecture/lookup_ram.yaml`, `language/pasm2/setq2.yaml` |
| 12 | 29, 35 | RDFAST and WRFAST | Run them and the streamer command from cog or LUT RAM | `architecture/fifo.yaml` |
| 13 | 29, 55, 56 | Alternate bit order | It reorders the 1-, 2- or 4-bit values within each byte. New caution: it belongs only in modes with an `a` bit | `architecture/streamer/pin-selection.yaml` |
| 14 | 30 | 6.1 Example | `DRVL` stays inside one port, so a window across both ports needs two | `language/pasm2/drvl.yaml` |
| 15 | 33 | 7.2 and Figure 7.1 | The low byte of an RGB24 long is unused | `architecture/streamer/modes-reference.yaml` |
| 16 | 34 | 7.3 Example | DAC channels only, 350 lines so that the picture fits in hub RAM | `architecture/hub.yaml` |
| 17 | 36, 38, 40 | End of a capture | `WAITXFI`, then `WRFAST #0,#0`, before the data is used | `architecture/fifo.yaml` |
| 18 | 37 | 8.0 New box | How fast a capture can run, and how late a filter makes it. Replaces a paragraph that said this was not known | `architecture/streamer/pin-capture.yaml` |
| 19 | 39, 40 | 9.2 ADC capture | Everything follows from one `adc_pin` constant; it waits for the filter to fill and sets its own sample rate. New box: the readings do not span 0 to 255 | `architecture/smart-pins/smart-pin-11010-adc-scope-trigger.yaml` |
| 20 | 44 | 10.4 LUT table | Built in the LUT by a PASM2 loop. The released Spin2 loop could not reach a streaming cog's LUT | `architecture/lookup_ram.yaml` |
| 21 | 44, 45, 81, 93 | SINC1 and SINC2 | A SINC2 result is the difference between two readings; what a one-clock change does to a SINC1 sample | `architecture/streamer/dds-goertzel.yaml`, `language/pasm2/getxacc.yaml` |
| 22 | 49 | 11.0 Box | Digital output needs OUT low as well as DIR high | `architecture/streamer/pin-selection.yaml` |
| 23 | 50, 51 | 11.3 DAC mode words | `X_PINS_OFF`, and no pin number: a DAC pin picks its channel by its own number | `architecture/streamer/dac-routing.yaml` |
| 24 | 52, 53 | 12.0 Pin field | What `+` and `\|` each do with an unaligned base, stated for the modes where it happens; a stray backslash is gone | `architecture/streamer/pin-selection.yaml` |
| 25 | 58 | 13.1 DDS symbols | Values given in hexadecimal: the released table broke them over six lines | Seen on the page |
| 26 | 60, 61 | 13.4 Composition | VGA word without `X_PINS_ON`; `adc_base`, a multiple of four, in the Goertzel word | `architecture/streamer/modes-reference.yaml` |
| 27 | 62, 63 | Events | `EVENT_XMT` means the streamer took a queued command. New caution: four waits that may never end, and a timeout | `architecture/streamer/overview.yaml` |
| 28 | 64, 65, 93 | 14.5 DEBUG | The streamer keeps running; a `DEBUG` inside the measurement delays the reading. Execute none until the result is stored | `architecture/streamer/overview.yaml` |
| 29 | 66, 68 | 15.0 Converter | What selection `%01` does: the matrix for the colors, and a full-swing horizontal sync from one bit | `architecture/streamer/colorspace-and-dvi.yaml` |
| 30 | 70–72 | 15.1 VGA program | Its own clock settings; blank lines 800 pixels in all (they were 960); horizontal sync full-swing and active low; vertical sync idles high; pixel data kept off the digital pins | `architecture/streamer/colorspace-and-dvi.yaml`, `architecture/streamer/modes-reference.yaml` |
| 31 | 74, 75 | 15.2 HDMI program | Its own clock settings. Two boxes about blanking are gone, because the program shows it | `hardware/edge-standard-module.yaml` |
| 32 | 78 | 16.1 SPI phase | The clock starts on its next base-period boundary, so the spacing must be found for each SCK rate | `architecture/smart-pins/smart-pin-00101-transition-output.yaml` |
| 33 | 79–81 | 17.1 Goertzel detector | Pin block and channel from one constant; scaled from the real clock; first three readings thrown away; the ADC pin's DIR stays low | `architecture/streamer/dds-goertzel.yaml` |
| 34 | 82, 83 | 17.2 Function generator | A complete PASM2 program that builds its own table | `architecture/lookup_ram.yaml` |
| 35 | 84, 85 | 18.1 Double buffering | The swap happens at the end of a frame, with `FBLOCK`. New caution: which displays it suits | `architecture/fifo.yaml`, `language/pasm2/waitfbw.yaml` |
| 36 | 14, 51, 55, 86, 93, 95, 96 | Page layout | Lead-ins and index letters stay with what follows them | Seen on the pages |
| 37 | 66, 68, 70–72, 74 | 15.0 to 15.2, VGA color level | Red, green and blue use `P_DAC_75R_2V`, scaled by 90/128 (`$5A`) in the colorspace converter: 0.70 V at full white, where the released setting works out to about 1.25 V. Horizontal sync keeps `P_DAC_124R_3V`. Both levels are calculated, not measured | Your decision of 2026-12-28. VESA Video Signal Standard v1 r1: 0.700 V into 75 Ω. No `.yaml` file gives the level yet (F-845) |

All four complete programs in the guide compile with pnut-ts 1.55.13. The guide ships no program files. None of the
new or changed code was run on hardware. A second reader checked every changed program against the `.yaml` files;
the eight points it raised are fixed. A second reader also checked change 37: no fault in the program, and the
three wording points it raised are fixed.
