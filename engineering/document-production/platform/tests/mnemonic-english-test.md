---
title: Mnemonic English Filter Test
---

# Chapter 1: ordinary words that are also instruction names

## English (stay lowercase)

CASE-OR-1. Zero bytes align the next data or instruction to a word boundary.

CASE-AND-1. The pointer selects the code and instruction that follow.

CASE-NOT-1. The wait is for the hub slot, not instruction fetch.

CASE-LONG-1. The directive will declare long data for the table.

CASE-CALL-1. The disassembly indicates call depth, and jump and call instructions change the flow.

CASE-PUSH-1. The pointer advances on each push, and after the push operation it is one higher.

CASE-SKIP-1. Inside a skip sequence the absolute form is used.

CASE-SKIP-2. This one reports skip and execution state.

CASE-SKIP-3. Execute with Skip Pattern

CASE-DEBUG-1. Even non-stallable debug interrupts wait, so end the debug session without debug output.

- CASE-LIST-1. Insert debug statements, then align the data or instruction.

| Case | Text |
|:-----|:-----|
| CASE-TABLE-1 | the first debug interrupt and the call depth |

CASE-OPTION-1. Compile with `-d` (equivalently `--debug`), or `pnut-ts --debug --long demo.spin2`.

## Still the instruction (uppercased)

CASE-OPTION-NEG-1. The spans `debug()`, `x - long`, `-long` and `rdlong x, y` are code.

CASE-NEG-1. Here the or instruction, the and instruction and the not instruction are named.

CASE-NEG-2. Use the long directive, the call instruction, the push instruction and the debug instruction.

CASE-NEG-3. The text comes from debug() on the serial line.

CASE-NEG-4. Cancelled by skip in place, then shl with mov and drvh after it.

## Written uppercase by the author (left as written)

CASE-UPPER-1. The DEBUG interrupt, the CALL depth, LONG data and data OR instruction.
