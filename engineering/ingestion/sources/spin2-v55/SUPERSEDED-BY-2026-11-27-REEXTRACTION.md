# The 2026-06-10 capture is SUPERSEDED by the 2026-11-27 re-extraction — marked in place, not moved

**Source:** `Parallax Spin2 Documentation v55.docx` (this folder), `word/document.xml`.

| Old file (2026-06-10) | Superseded by (2026-11-27) | Status of the old file |
|---|---|---|
| `spin2-v55-text.txt` | `spin2-v55-text-2026-11-27.txt` | carries a separator at 231 run boundaries inside 172 tokens, among them `01_1 1` for `%01_11`; do not read |

Read only the file in the middle column for anything the document prints.

**Two reading rules for the new file.** (1) It carries the text of five unaccepted tracked insertions
(new lines `:3`, `:27`, `:2491`, `:2496`, `:3538`) that the published PDF does not print; they are not
Parallax's text (audit of record, 2026-11-27 section §5). The old file also carried the text of the two
tracked deletions; the new one does not. (2) Nested tables are written after their parent table, not
inside its cell (the three code tables of the version-history table follow that table).

**No other file in this folder carries a joined-run defect.** Every file here was searched
(`grep -rnF`, 2026-11-27) for the tokens the run-join audit lists as value-bearing (`01_1 1`,
`LONG SWAP`, `TASK CHK`, `TASK HALT`, `$1 20`, `$1 1F`) and for the prose splits `I nitializes`,
`S witches`, `R eturns`, `d efine`, `neste d`, `c an be`, `I mmediate`, `p ost-`, `v 55` and
`Documentation w`. Only the audit of record and `spin2-v55-operator-reextraction-audit.md` (its
`:42` table of the seven `p ost-` rows) quote any, to name the defect. `spin2-v55-operator-reference.md`,
`spin-interpreter-v55-delta-analysis.md` and `assets/` carry none and keep their status. The served KB
carries none of the value-bearing tokens (the audit of record, §Re-extraction 2026-11-27, 5).

## Why it is superseded

The old capture was made by a walker that wrote a separator wherever Word had started a new run
inside a paragraph or cell. Word starts a new run wherever formatting or a revision id changes, so
the separator lands inside a word, a number or a name:

| Where | Prints as | Old capture reads |
|---|---|---|
| Clock Setup table, XI-input-plus-PLL row (old `:1713`, `:1738`) | `01_11` | `01_1 1` |
| Address ranges (old `:806`, `:829`) | `$120..$1D7`, `$000..$11F` | `$1 20..$1D7`, `$000.. $1 1F` |
| Method names (old `:36`, `:39`, `:146`, `:581`, `:1675`) | `LONGSWAP`, `TASKCHK`, `TASKHALT()` | `LONG SWAP`, `TASK CHK`, `TASK HALT()` |
| Version history, operator table, prose (old `:2`, `:4`, `:39`, `:418`) | `Documentationw`, `v55`, `Initializes`, `post-assign` | `Documentation w`, `v 55`, `I nitializes`, `p ost-assign` |

The new capture is the same DOCX read with runs joined and no separator, tagged `--text-form banner`,
with `--mark-superscript` on (the DOCX holds no superscript run, so nothing is marked). Its form
is the form of `pasm2-manual-text.txt`, not the old file's form: each table row has its cells joined
` | `, a table holding a multi-line cell is written cell by cell as `[tN rRcC] text`, and there are no
HTML entities and no leading tabs. The old file carries `&amp;`, `&lt;`, `&gt;` and `&quot;` and
tab-led rows. Read the audit of record, §Re-extraction 2026-11-27, for the parity result and the
differences that are not run-join repairs.

Check: `python3 engineering/tools/validation/audit-docx-run-join.py "<docx>" <capture>` reports 0 hits
on the new file; on the old file (with `--decode-entities`) it exits 1 and lists 172 tokens, among them
`01_1 1` at `:1713` and `:1738`.

## Citing a line from the old file

A line number taken from the old file is re-located in the new file and cited there. The forms
differ, so there is no constant offset. The lines the registers cite:

| Old `spin2-v55-text.txt` | New `spin2-v55-text-2026-11-27.txt` |
|---|---|
| `:59` (`\d = "\d"`) | `:394` |
| `:92-100`, `:116` (v52 `NEXT`/`QUIT` 1..15; v52a "changed by one") | `:440-443`, `:472` |
| `:166` (names up to 32 characters) | `:722` |
| `:313` (the ORG examples) | `:1298-1302` |
| `:418` (`post-assign` row; column heads `:413`) | `:1905` (the Table 25 row 10 block) |
| `:457-460` (`/`, `+/`, `//`, `+//` rows) | `:2146-2175` (Table 25, rows 48-52) |
| `:783` (REPEAT `NEXT`/`QUIT` 1..16) | `:2821` |
| `:913` (PASM DEBUG outputs) | `:3197` |
| `:1006` (`C_Z` row) | `:3348` |
| `:1144` (LOGIC example, `RFBYTE`) | `:3697`, with the `wrfast` code at `:3709-3727` |
| `:1500-1509`, `:1504`, `:1505` (the drive-high rows) | `:4859-4886`, `:4871`, `:4874` |
| `:1713`, `:1738` (clock mode `01_1 1`) | `:5608`, `:5732` (read `01_11`) |

## Why the old file is NOT moved

The registers, the bench ledger and compile-proof register, the correction-sweep archives, the sprint
plan and rules, and the analysis and audit records name `spin2-v55-text.txt`: 92 files under
`engineering/` (`grep -rlF`, 2026-11-27, `*.md`, `*.py`, `*.sh`; references from the shipped KB were not
counted). A move would strand those paths, so the file stays where it is and every reference keeps
resolving. The physical archive-move waits until the references are re-pointed.
