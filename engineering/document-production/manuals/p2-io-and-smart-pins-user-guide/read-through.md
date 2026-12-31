# Read-through record: P2 I/O & Smart Pins User Guide v1.0.13

The whole guide read against itself, 2026-12-30: front matter, 19 chapters, seven appendices, index, diagrams and
programs. Rules: `document-audit`, dimension #16. The gate `audit-read-through.py` compares the lines at the end with
the text.

First reader: Claude, the session that made the corrections. Second reader: fresh agents, one per half, that had not
worked on the guide. Every line was read by both; the first reader had seen the second's findings before the body.

## Found and fixed

| Where | Mistake |
|---|---|
| Front matter | the Intent Index and the cross-references described in forms the guide does not use; Spin2 methods "mixed case"; DAC noise sent to Chapter 10 |
| §1.1, §1.10 | "the LED examples use P56" where some use an external LED; TESTPN said to write the pin's state, not its inverse; a source title cut short |
| §2.12 | open-drain described as the alternative to external pull-ups, which it needs |
| §4.2, §4.9, §5.4 | "four kinds of mode" for four modes; a discarded read "where the value is already in hand"; a pointer that covers two of its three cases |
| §7.1, §8.1, §8.5 | a delayed "assertion" for either edge; an NCO output that "toggles" at overflow; an NCO said to drive the DAC directly |
| §12.3 | input B of `P_LOGIC_B_FB` said to follow the input selectors; §2.3 and the Silicon Doc make it the odd/even partner |
| §12.3 | level 255 given as 3.28 V |
| §15.1 | an RPM scale factor named that the chapter does not have |
| §16.3 | "the table stops at 14 bits" for its SINC2 columns; a limit listed among advantages |
| §16.8 | "high input impedance", against the divider the same item describes and the bench ledger (EF-255, EF-256) |
| §19.4 | the packet listing waited for IN before the first write, against §19.4 itself; it could wait for ever |
| Appendix A | clock stretching credited to Chapter 6; synchronized outputs sent to Chapter 7; `P_REG_*` left out |
| Appendix B | nine constants sent to a chapter that does not cover them; a section title that does not exist |
| Appendix C | "all formulas"; two pointers to the wrong place |
| Appendix D | no row for DAC noise or the external ADC; two counting jobs given modes that do not do them; SINC2 filtering from 8 bits |
| Appendix E | X = 1 called a default; X = 0 "continuous" for measurement modes |
| Appendix F | §18.4 for §10.4; three chapter titles that are not the chapters'; `P_REG_UP_DOWN` called gated |
| Index | about 45 entries without the chapter that explains them; a closing line about page numbers |
| Triangle PWM figure | drawn at 71% for a duty value of 6 in a frame of 8 |
| ADC field figure | bit labels that disagree with the field map of §4.2 |

## Looked at and left

- Appendix C rounds its serial and NCO values where Chapters 8, 11 and 17 truncate as the code does. Each follows its
  own stated formula.
- §7.6 and §9.2 fragments have no `_clkfreq`; their comments give the clock.
- §10.8 `SINE_PEAK` leaves a little of the range unused, for rounding.
- Appendices A and D suggest sawtooth for motors and triangle for LEDs; the examples of Chapter 9 use the reverse. Both
  modes serve both loads.
- Appendices D and F give `P_ADC` as 8-14 bits, the useful part of the 2-14 bit range of §16.3.
- §16.7 and Appendix C scale a rough estimate by 16384 and by 2^bits - 1. The difference is far below the error the
  text gives for the estimate.
- §17.5 has a `RETURN` after an endless `REPEAT`. It is harmless.

## Changed after the reading

The first build showed three faults on the page. Each changed passage was read again in its section by both readers,
with the pointers into and out of it, and no mistake was found.

| Where | Change |
|---|---|
| Appendix A, Quick Mode Lookup | one row for each of the four counting modes, in place of `P_REG_*, P_COUNT_*`, whose asterisks did not print |
| Appendix D, All Input Modes at a Glance | the heading "Autonomous" is now "Runs Alone"; it touched the next heading |
| §14.10, Example 3 | "a cog of its own" is now "its own cog"; a lone parenthesis began a line |

## Record

second-reader: yes
open: 0
pointers: 394
file: 3248333b3c451d94a50b5c35b3079c61b426423e1ee3964ccea7091a1af8c530 333 manuals/p2-io-and-smart-pins-user-guide/opus-master/front-matter.md
file: 18e3d34462099b7efc477c3c56c78aab24537909fc5cc575fa4e78444b746341 1287 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-1-fundamentals/chapter-01-direct-io.md
file: a5e8a9c3c3e7eea3716a863cb31a0e29eb3ad4cc4cecc7556eb650a26700978e 568 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-1-fundamentals/chapter-02-enhanced-direct-io.md
file: 441a280314e086f04ebe92bbe1ef108888d1e4a29bfbf2a66b29eda2890c3f1d 411 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-1-fundamentals/chapter-03-smart-pin-architecture.md
file: 0ca36aa5401a5da47fe7be0bad09e30a9d52a336bb45e3aa335f5475bc49c79d 634 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-1-fundamentals/chapter-04-smart-pin-configuration.md
file: ea9e74b01985640ad90cd674f42e4f8ae9d2f9d98019c2b81688063de4582ce8 567 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-1-fundamentals/chapter-05-working-with-smart-pins.md
file: fc5de02849956015c344fd79b45ecfaa93eff867aee62e5f53be16858f2de69c 463 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-2-output-modes/chapter-06-digital-output.md
file: 2ceede1595620accee47abc0dbbb6ec449aab8056d4dfca8aeba9b9623fc7d3c 435 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-2-output-modes/chapter-07-pulse-transition.md
file: e428f16b70dfafb63201fb15faad2fc762486615eb66c06132a2900cc9308b1a 461 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-2-output-modes/chapter-08-nco-frequency.md
file: 7c721b9410cc2d7d611cb90f615cdf64c1b4941eef644a41e23406f2d6e59134 677 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-2-output-modes/chapter-09-pwm-output.md
file: a238f075c4a56893ea321e83af739f3491b7288c2aed25c5d71f72a6469abc74 676 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-2-output-modes/chapter-10-dac-output.md
file: d998c4c058e54485f52ee1b980bb26a5dd7083cdebe8189ac49287988f5b6087 639 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-2-output-modes/chapter-11-serial-transmit.md
file: 9f06bd65d6c3a548a80e425187fd51bf33b00625aa68faa8b72da1fda65f243c 657 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-3-input-modes/chapter-12-digital-input.md
file: 5d19d59c3d6f148cc04e444af0371c6b806ae99e116a34c426609aba7e4d4341 704 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-3-input-modes/chapter-13-timing-measurement.md
file: 8703871dbf290839c982084eff2b53161091bc5c96593e12e20aa5888f0b3111 684 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-3-input-modes/chapter-14-counting.md
file: b51df58068286251f094a97c50fcd5a1e774de9925a57e9d6418c659e775b57d 667 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-3-input-modes/chapter-15-period-frequency.md
file: e82c3c8e1a305cf50fc5d54fe0f6c6b2fbfa8fd1bafe5aaa3da815f7982ab677 791 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-3-input-modes/chapter-16-adc.md
file: 840435df75e46e8c2aad28db563c666d25824dab203374adc9245c3e1bd8f740 763 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-3-input-modes/chapter-17-serial-receive.md
file: e8b44f49e78f247bc64add559c4950515c4da3c939611be9e153e7c1ac9d2c09 563 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-4-special-modes/chapter-18-repository.md
file: e8ca1d1e729e8c32717f3b427215afcbd721619c646e9498576ea9c9d91a5d50 468 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-4-special-modes/chapter-19-usb.md
file: 762cda3539ef4c10e16f551fc9e9fc0de5601cedca0b9f807ac42c26beb6d3ff 122 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-5-appendices/appendix-a-intent-index.md
file: e8fc695221aeaf4f2ab85a09998dba96cb5669a1a6a80f916620cac5253ad366 303 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-5-appendices/appendix-b-p-constants.md
file: 9155f822ff3891020cf6717657ab89f37f614801eb1c74ae294639d678688643 547 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-5-appendices/appendix-c-formulas-reference.md
file: 3cf461de6dc0dccada03b26d3706c17b410fdbd331b9f812e40ae1743defd2be 233 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-5-appendices/appendix-d-mode-comparison-charts.md
file: acde8679fe56574ffa1b3fab2677f428a224742f1b80f7e2149adec823dce549 657 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-5-appendices/appendix-e-troubleshooting.md
file: 5a3fcc0c32d1eb6c1b9c8821df68fd2799df5417a2e26bf304c15e212621e13f 1205 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-5-appendices/appendix-f-mode-reference.md
file: 5b8586b5b1cd19ae4d776ad6102a477fe05806c1eea18d28d96f67291f5bcfb6 19 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-5-appendices/appendix-g-fpga-differences.md
file: b26ebffb4043f980c2de00a77bfdd5daeb0003cea54b9ce4795ac908b20942f3 302 manuals/p2-io-and-smart-pins-user-guide/opus-master/part-5-appendices/index.md
file: 7b8c3c525c84d1b581a8a1caf4fd6a1f5abd7a03d92685a10cd73cf26611f3f1 654 workspace/p2-io-and-smart-pins-user-guide/templates/p2kb-iosp-diagrams.sty
