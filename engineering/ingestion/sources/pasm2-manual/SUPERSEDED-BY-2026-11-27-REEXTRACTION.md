# The 2026-08-26 captures are SUPERSEDED by the 2026-11-27 re-extraction — marked in place, not moved

**Source:** `Propeller 2 Assembly Language (PASM2) Manual - 20221101.docx` (this folder), `word/document.xml`.

| Old file (2026-08-26) | Superseded by (2026-11-27) | Status of the old file |
|---|---|---|
| `pasm2-manual-text.txt` | `pasm2-manual-text-2026-11-27.txt` | carries fused values; do not read |
| `complete-pasm2-manual-reference.md` | `complete-pasm2-manual-reference-2026-11-27.md` | carries fused values; do not read |

Read only the two files in the middle column for anything the manual prints.

**The document's status carries over** from the old reference file's header, which the new
header does not repeat: *"PRELIMINARY draft — documentary but not final. Where it disagrees with
`pnut-ts` or the Silicon Doc it does NOT automatically win."*

## Other files in this folder that carry fused values

No new file supersedes these; each carries at least one superscript joined onto the text before
it. **Do not read them for any value the manual prints.**

| File | What it is | A fused value it carries |
|---|---|---|
| `pasm2-manual-narrative.txt` | text taken from the PDF (2025-08-14) | `Hub1 and PC` … `5–122 / 14–322` (`:3036`) |
| `extracted-instruction-tables.json` | instruction tables parsed from the narrative | `"write": "Hub1"`, `5–122 / 14–322` (`:898-905`); the en dash is stored as a six-character JSON escape (a backslash, then `u2013`), so a search for the printed `5–122` does not find it; `grep -nE '5.u2013122'` does |
| `ENCODING-UPDATE-SUMMARY.md` | notes on the YAML encoding update | `write: D1` given as the correct result (`:18`, `:81`) |
| `updated-yamls/` — `altb`, `callb`, `cmpsub`, `dirrnd`, `drvl`, `drvrnd`, `jnct3`, `jnqmt`, `jnxmt`, `rcr`, `rczr`, `setbyte`, `testn`, `tjnf`, `zerox` (`.yaml`) | per-instruction YAML built from those tables | `callb.yaml:27` `write: Hub1 and PC`, `:30` `clocks: 5–122 / 14–322`; `jnqmt.yaml:21` `write: PC1`; `setbyte.yaml:51` `write: D1`; `drvl.yaml:20` `DIRx1 + OUTx`; `rcr.yaml:44` `Last bit out1`; `rczr.yaml:32` `Access2` |
| `updated-yamls.zip` | archive of `updated-yamls/` (159 files, the fifteen above among them) | its `callb.yaml` carries `Hub1 and PC` and `5–122 / 14–322` |

Every other file in this folder was searched for the fused strings listed in the audit of record
(`pasm2-manual-complete-extraction-audit.md`, the 2026-11-27 section) and carries none; it keeps its
status.

## Why they are superseded

The manual prints 230 superscript runs (229 marks; one mark is two runs), every one a footnote or
table-note number, `1` to `4`; none is an exponent. The old captures join each one onto the text
before it, so a footnote mark reads as part of a value:

| Where | Prints as | Old capture reads |
|---|---|---|
| CALLA / CALLB opcode table | `Hub¹ and PC`, `5–12² / 14–32²` | `Hub1 and PC`, `5–122 / 14–322` |
| ALTx, CMPSUB, SETBYTE / SETNIB / SETWORD opcode tables, Write column | `D¹` | `D1` |
| Branch-on-event and test-and-jump opcode tables, Write column | `PC¹` | `PC1` |
| DJF / DJZ / IJZ opcode tables, Write column | `D and PC¹` | `D and PC1` |
| DRVx and FLTx opcode tables, Write column | `DIRx¹ + OUTx` | `DIRx1 + OUTx` |
| Special-purpose registers table | `$1F0¹` … `$1F7¹`, `$1FE³`, `$1FF⁴` | `$1F01` … `$1F71`, `$1FE3`, `$1FF4` (four-digit addresses for nine-bit registers) |
| Instruction summary (PASM2 IN BRIEF), Clocks column | `5...12 ¹ / 14...32 ¹` | `5...12 1 / 14...32 1` |

The new captures write each superscript as `^{…}` (`Hub^{1} and PC`, `5–12^{2} / 14–32^{2}`,
`$1F0^{1}`); adjacent superscript runs are one token, and a superscript run that also carries the
tab printed after the mark keeps it inside the token (`^{1`, tab, `}Locations $1F0–$1F7 …`, the
special-purpose registers' notes 1 and 3). Nothing else in the text differs: rendered
with the marking off, each new file reproduces its old file except for the header lines.

Check: `python3 engineering/tools/validation/audit-docx-superscript-fusion.py` on the DOCX and
the two new files reports 230 of 230 superscript runs marked and no fused occurrence; on the two
old files it reports 0 of 230 marked and lists each fused occurrence with its line.

## Citing a line from an old file

A line number taken from an old file is re-located in the new file and cited there.

| Old file | New file line |
|---|---|
| `pasm2-manual-text.txt` line N | `pasm2-manual-text-2026-11-27.txt` line N+1 (one header line) |
| `complete-pasm2-manual-reference.md` line N, N ≥ 6 | `complete-pasm2-manual-reference-2026-11-27.md` line N−2 (the old file's five-line header is three lines) |

For example, the CALLA / CALLB rows at old text `:1666-1669` are new text `:1667-1670`; at old
reference `:3870-3873` they are new reference `:3868-3871`.

## Why the old files are NOT moved

The registers, the audits and the sprint records cite `pasm2-manual-text.txt` by line, and other
files in this folder were built from the old captures. A move would strand those paths, so the
files stay where they are and every reference keeps resolving. The physical archive-move waits
until the references are re-pointed.
