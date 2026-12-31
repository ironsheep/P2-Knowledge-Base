# Read-through record: P2 Assembly Programming (deSilva tutorial) v3.0.11

The whole tutorial read against itself, 2026-12-30: cover, front pages, body, tables, diagrams, programs, appendix and
index. Rules: `document-audit`, dimension #16. The gate `audit-read-through.py` compares the lines at the end with the
text.

First reader: Claude, the session that made the corrections. Second reader: a fresh agent that had not worked on the
tutorial. Every line was read by both; the first reader had seen the second's findings before the body.

## Found and fixed

| Where | Mistake |
|---|---|
| Cover | the color key lists purple for CORDIC code; no listing in the book is purple |
| Preface, Further Reading | the companion reference called by two names, one of them the title of Parallax's own document |
| Ch 1 | the 15 kΩ drive credited to Chapter 14, it is in Chapter 8; 25 million clocks for 0.25 s, it is 50 million; "like SOS" for short-short-long; "omit this preamble from examples" though complete programs keep it |
| Ch 3 | an error comment saying "error" twice; bracket forms in the heading over the parenthesis forms; Chapter 4 said to teach hub execution |
| Ch 4, Ch 5 | Chapter 5 promised fixed-point trigonometry it does not have; `SUBX` listed as learned but never shown; `QDIV` "if you want exact", when both divisions are |
| Ch 6 | a condition said to govern the next instruction, it governs its own; Chapter 7 promised a square-root instruction it does not show |
| Ch 7 | the tone generator writes to a DAC pin that nothing sets up |
| Ch 8 | "Smart Events", a name used nowhere else; the light chaser on pins 56 to 63, which Chapter 2 says not to use |
| Ch 12 | "50% faster" for a loop that takes 4 clocks in place of 8 |
| Ch 13 | "the key instruction is" before two instructions |
| Ch 16 | "Video" and "I/O" manuals that do not exist |
| Appendix A | hub access called round-robin, the P1 scheme Chapter 2 contrasts with the P2; "timing tables" that are not there; "the table above" for more than one table |
| Index | the egg beater listed in Chapter 4; seven entries missing the chapter that teaches the item |
| Summaries of Ch 3, 11, 13, 14 | bullets starting in lower case |
| Instruction figure | labels said to be for jumps only; Chapter 3 uses them for data too |

## Looked at and left

- The storyteller's "15 years of Propeller programming" (Ch 11) and first P2 project (Epilogue) belong to the voice.
- Ch 1 blinks pin 56 although Edge 32MB boards use 38 and 39: its first sidetrack says so.

## Record

second-reader: yes
open: 0
pointers: 82
file: 296c2e8650f60562f80308da3d4d9781e3587842a7cac408bd62b7c082a15477 6477 manuals/p2-pasm-desilva-style/opus-master/COMPLETE-OPUS-MASTER.md
file: 852c82d5819a7771652ed0a066e3f6a668a150d21632848b3bff7f2e9a1bbb54 438 workspace/p2-pasm-desilva-style/templates/p2kb-desilva-diagrams.sty
