# Read-through record: P2 Debug Window Manual v1.1.6

The whole manual read against itself, 2026-12-30: front matter, Parts I to IV, appendices, index and the window
pictures. Rules: `document-audit`, dimension #16. The gate `audit-read-through.py` compares the lines at the end with
the text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
manual and was not given the first reader's findings. Every line was read by both.

## Found and fixed

| Where | Mistake |
|---|---|
| Part I opening | "declaration" and "packet" named as Chapter 1's vocabulary; the chapter teaches name, feed, element, keyword |
| Ch 1 | Chapter 2 said twice to cover installing the tools, which it does not; "its chapter says whether" a window has buffered mode, which most do not say; `SAVE` failures 1 and 3 called the hard ones to notice, where 3 and 4 are |
| Ch 1 | no word that the pictures use light backgrounds and other settings than the listings |
| Ch 2, App A, App C | eleven color names in two places, ten in the third: `GRAY` and `GREY` are one color |
| Ch 3 | every bare number called a command, against the table's `32`-`255`; color said to come only from the codes, against the color keywords; the scrolling log said to rewrite the display each pass; an exercise asking for what its example already does |
| Ch 3, 5, 6, 10 | the four-number form of `SAVE` ruled out by the wording |
| Ch 5 | the erase form of `CROP` called the second, it is the third; an exercise that ends each frame with `CLEAR` |
| Ch 6 | "idle" twice in one sentence; an exercise that puts twelve bits in a four-bit packing |
| Ch 6, reread after the release check | the SPI example said to sample only on changes, it repeats equal samples; "per clock cycle" beside "each clock edge"; timestamp pairs said to pack by Chapter 13, whose fields are too narrow; "shows" for "show" |
| Ch 15 | three windows where there are two; `CROP` forms a, b and c used and never labelled |
| App A | runtime commands missing for TERM and BITMAP; SPECTRO's bin range missing; two labels that differ from the chapters |
| App C | no LOGIC row in the coordinate table |
| Index | CORDIC sent to Chapter 4; 13 entries short of chapters that explain them |

## Looked at and left

- The pictures of the gauge, LOGIC, SCOPE, FFT, SPECTRO and MIDI windows come from an earlier version of each program.
  They show what the text says they show, and Chapter 1 now says they can differ. New pictures need the host screen.
- Chapters 12 and 15 list MIDI among the windows whose readout differs from the reported position; MIDI has no readout.
  The advice given is right for it.
- Chapter 13's packed `LOGIC` windows name the packing keyword after the channel; Chapter 6 shows it before. Both open.

## Record

second-reader: yes
open: 0
pointers: 245
file: 621cf322dca44d38990ee8db6180a02280ae1f0e24516b80afad85cb1e10969f 369 manuals/p2-debug-window-manual/opus-master/appendix-a-command-reference.md
file: c960b5d21b94433ac98a4d5fdc6304cae0563eb4243d18b2bfee6ea4b5e2a9a3 41 manuals/p2-debug-window-manual/opus-master/appendix-b-packed-data.md
file: 8e9340458e90049e114012ea626b601ce15648c209d288f5ecd7309206f63a3e 88 manuals/p2-debug-window-manual/opus-master/appendix-c-color-coordinate.md
file: a85ebbe01c21594f84e60090b245f7d006956ecfc4b19406c9dd9b993ce6c029 361 manuals/p2-debug-window-manual/opus-master/ch01-foundation.md
file: 3c30aff17663eb5e1885de7c6198274b966f30766ce92ed5aae13cd45f63ee90 245 manuals/p2-debug-window-manual/opus-master/ch02-getting-started.md
file: 35c8c943e6bc2bfefaeeae274db5cf77c79b9bafdd644a93751489122c6f0ea4 361 manuals/p2-debug-window-manual/opus-master/ch03-term.md
file: c601cb22946a1b80331d4a149cabddd757c95e014c8e94218024efd91e8660e4 448 manuals/p2-debug-window-manual/opus-master/ch04-bitmap.md
file: e9af2c533d04d9d837c7787187a60ee895872f7efe3ef5760164bce0c1c495d4 923 manuals/p2-debug-window-manual/opus-master/ch05-plot.md
file: f1f9c7b4a45b2b1e893cce2e874e1285985651c89ca85cb7c7ae17c886d2da46 475 manuals/p2-debug-window-manual/opus-master/ch06-logic.md
file: b5664c76202eea78f32ed2df566765b898ddf92d25980f3b3a1a0fb0c2e0acfd 487 manuals/p2-debug-window-manual/opus-master/ch07-scope.md
file: 26ba4c96feab511dddf966974343bdd705d972228889ab9e780b4e68330b4156 299 manuals/p2-debug-window-manual/opus-master/ch08-scope-xy.md
file: 64f73e32f8ccbc74d98df200eabb5ec768c490d2e8ef4c74acd7bb2ad2024a44 395 manuals/p2-debug-window-manual/opus-master/ch09-fft.md
file: ac99c9144c33ad57adc4362acb7f900a680004c69e768487a07db9edd4a1d2a7 368 manuals/p2-debug-window-manual/opus-master/ch10-spectro.md
file: 2e226549c02c311f5c9d0fb03c3e5958ae5a63d0472a7230cd456d691612f5d4 291 manuals/p2-debug-window-manual/opus-master/ch11-midi.md
file: 1e3dceff579fe06ff3f2597ed0eb885d3b1b6072f48b757f2cc57be38e945d7b 289 manuals/p2-debug-window-manual/opus-master/ch12-bidirectional.md
file: 909fa2c288f1bdcb4d84b3da34f610776088db70be152a27abd36cab3292770d 305 manuals/p2-debug-window-manual/opus-master/ch13-packed-data.md
file: c3a5b92ada68a6817911686af09d71caada4dcb7271f2055ac23c083d795edc3 323 manuals/p2-debug-window-manual/opus-master/ch14-multiwindow-pasm.md
file: 5332f231a81ad2389963ef41abb06d91332e1e5ee63dc3aabff58d5d33b8ee12 368 manuals/p2-debug-window-manual/opus-master/ch15-panels.md
file: 40ed11ff3d6ec5928ad397aec04555aa8582b43d6f51e7635a40cc97d8233fad 127 manuals/p2-debug-window-manual/opus-master/front-matter.md
file: 93536b581b3cbd28304cd0927d9531a2f5c83e033e5a61e68c305cb98adffc72 146 manuals/p2-debug-window-manual/opus-master/index.md
file: 418ac6e8443d1d69e933a66af149eafdb1a352dff8b7b1ee4b4da4e5aa09c75c 16 manuals/p2-debug-window-manual/opus-master/part-1-foundation.md
file: 2c4e53624a8d1a226f6f438e1648b9439bf7be8408247fd4f5af9db8e9774b3b 20 manuals/p2-debug-window-manual/opus-master/part-2-windows.md
file: b2e6133bd4c4bf72ecc8fa17bef3ae436f490cbde176d459e917f10922708989 19 manuals/p2-debug-window-manual/opus-master/part-3-integration.md
file: 29bb8b445f8f8bb193907c44b8478baae543614121782d5f72ff124a5cbea0a1 15 manuals/p2-debug-window-manual/opus-master/part-4-appendices.md
