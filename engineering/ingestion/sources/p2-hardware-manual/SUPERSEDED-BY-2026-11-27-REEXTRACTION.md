# The 2026-08-24 captures are SUPERSEDED by the 2026-11-27 re-extraction — marked in place, not moved

**Source:** `Propeller 2 Hardware Manual - 20221101.docx` (this folder), `word/document.xml`.

| Old file (2026-08-24) | Superseded by (2026-11-27) | Status of the old file |
|---|---|---|
| `p2-hardware-manual-text.txt` | `p2-hardware-manual-text-2026-11-27.txt` | carries fused values; do not read |
| `complete-tables-reference.md` | `complete-tables-reference-2026-11-27.md` | carries fused values; do not read |

Read only the two files in the middle column for anything the manual prints.

**No other file in this folder carries a fused value.** Every file here was searched for each fused
string the fusion audit lists (`grep -rF`, and the ten Table 25 values, `OE2`, `Output1` and
`ENOB1` also as bare words): `hardware-manual-2022-extraction.md`,
`hardware-manual-audit-README.md`, `hardware-manual-audit-METHODOLOGY.md` and `assets/` carry
none, and keep their status. The audit of record and this note quote the fused forms only to name
the defect. The served KB carries none of them either (the audit of record, §7.6).

## Why they are superseded

The manual prints 49 superscript runs (footnote marks and table-note numbers). The old captures
join each one onto the text before it, so a footnote mark reads as part of a value:

| Where | Prints as | Old capture reads |
|---|---|---|
| Boot Pattern header (Table 5) | `P61¹ P60¹ P59¹` | `P611 P601 P591` (pins above P63) |
| Special-Purpose Registers (Table 9) | `INA¹ INB²` | `INA1 INB2` |
| Pin Mode (Table 18) | `Pin Output¹`, `OE²`, `ADC, Pin 1x ³` | `Pin Output1`, `OE2`, `ADC, Pin 1x 3` |
| Smart Pin Modes (Table 25) | ten 5-bit modes with note ¹, e.g. `00100¹` | six-digit values, e.g. `001001` |

The new captures write each superscript as `^{…}` (`P61^{1}`, `00100^{1}`, `^{1} OUT signal
overridden`); adjacent superscript runs are one token, so a mark printed with its trailing space
is `^{1 }`. Nothing else in the text differs: with each `^{x}` written back as a bare `x`, each new
file is the old file plus its header lines, and the new tables file also carries the reading of
Table 25 (reconciliation R1/R2 of
`sources/p2-datasheet/complete-tables-reference.md:49-50`) directly below that table.

Check: `python3 engineering/tools/validation/audit-docx-superscript-fusion.py` on the DOCX and
the two new files reports 49 of 49 superscript runs marked and no fused occurrence; on the two
old files it reports 0 of 49 marked and lists each fused occurrence with its line.

## Citing a line from an old file

A line number taken from an old file is re-located in the new file and cited there.

| Old file | New file line |
|---|---|
| `p2-hardware-manual-text.txt` line N | `p2-hardware-manual-text-2026-11-27.txt` line N+1 (one header line) |
| `complete-tables-reference.md` line N, N ≤ 314 (Tables 1–25) | `complete-tables-reference-2026-11-27.md` line N+1 |
| `complete-tables-reference.md` line N, N ≥ 315 (Tables 26–53) | `complete-tables-reference-2026-11-27.md` line N+10 (the Table 25 reading adds 9 lines) |

For example, the boot header at old text `:272` is new text `:273`; Table 25 at old tables
`:275-314` is new tables `:276-315`, its reading at `:317-324`.

## Why the old files are NOT moved

They are referenced from the registers, the bench ledger, the sprint plan and rules, and the
analysis records: 41 files under `engineering/` name `p2-hardware-manual-text.txt` and 4 name
`p2-hardware-manual/complete-tables-reference.md` (`grep -rlF`, 2026-11-27, not counting this note
and the fusion audit tool; references from the shipped KB were not counted). A move would strand those paths, so the files stay where they are
and every reference keeps resolving. The physical archive-move waits until the references are
re-pointed.
