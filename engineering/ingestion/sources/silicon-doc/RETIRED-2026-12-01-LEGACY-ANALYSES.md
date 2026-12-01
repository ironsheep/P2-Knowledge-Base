# Six 2025 analyses retired (2026-12-01)

Carried out as the audit of record proposed (`silicon-doc-complete-extraction-audit.md`, *Retirement proposed for the
five*), plus the 2025 cross-source analysis.

| File | Disposition | Why |
|---|---|---|
| `silicon-doc-v35-walkthrough-audit.md` | `archived/` (tracked) | 27 refuted claims (ledger W1-W27); its 140-question record has look-back value |
| `silicon-doc-v35-critical-findings.md` | `archived/` (tracked) | the walkthrough's summary (K1-K5) |
| `silicon-doc-v35-comparative-analysis.md` | deleted | 62 of 66 units market opinion (C1-C2); nothing to carry |
| `SILICON-DOC-V35-INTEGRATION-SUMMARY.md` | `archive/` (git-ignored) | status report whose authority claim is false (S1-S7) |
| `silicon-extraction-audit.md` (2025-08-14) | `archive/` (git-ignored) | superseded audit, 23 refuted claims (X1-X23) |
| `silicon-doc-cross-source-analysis.md` (2025-09-02) | `archive/` (git-ignored) | "No conflicts found" (E-012..E-015 and E-024..E-029 name this document) |

**Nothing carried:** the audit of record found no re-extraction finding in the five (*Re-extraction findings: none*).
**The audit of record's legacy citations** (its ledger cites lines in all five) resolve with
`git show 48b6def9:engineering/ingestion/sources/silicon-doc/<file>`; the two `archived/` files keep their content
unchanged, so their cited lines still hold.
**References redirected first:** dashboard `README.md:25`; `methodology/central-repository-build-methodology.md:140-141`;
`SUPERSEDED-BY-2026-08-26-DOCX.md` (below). `CLEANUP-NEEDED.md:38`, the correction-sweep archives and the assembly
manual's ignored `audit/` files are history and keep the old paths.

## The six PDF-era derived files, retired in a second pass (2026-12-01)

Restore path: `git show a1494af7:engineering/ingestion/sources/silicon-doc/<file>`. The verdicts are the audit of
record's amended reconciliation rows (`silicon-doc-complete-extraction-audit.md`, *Reconciliation against the prior
PDF-era artifacts*).

| File | Disposition | Why |
|---|---|---|
| `COG-RAM-REGISTER-MAP.md` | `archive/` (git-ignored) | the map is the capture's `:436-468`; its one disagreement is F-363 |
| `INSTRUCTION-TIMING-AND-ENCODING.md` | `archive/` | the capture holds the pipeline and timing (`:286`, `:4978-4997`); its "5+" follows the PDF rendering (E-035) |
| `WW-FIELD-ENCODING.md` | `archive/` | the WW table is the capture's `:316-317`; its CALLPA/CALLPB lines are wrong |
| `KNOWN-BUGS-CRITICAL.md` | `archive/` | the bugs are the capture's `:121-133`, bench EF-066/EF-067, `AUTHORITATIVE-SOURCES.md` E1/E2; its test cases were never run |
| `silicon-doc-v35-facts-only.md` | `archive/` | a PDF-era summary with an inverted boot order and three claims in neither rendering |
| `instruction-encodings-for-verification.md` | deleted | 16 wrong opcode fields in a file titled "for verification"; the capture's table (`:5004-5428`) and the instruction CSV hold every encoding |

**Nothing carried:** every true statement in the six is in the capture, the instruction CSV or the bench ledger. Nothing
wrong in them reached the served KB (greps in the audit's amendment). **References redirected first:**
- `work-modes/central-repository-build.md` (the tree and the source glob);
- `methodology/central-repository-build-methodology.md` (the narrative-layer tree);
- `work-modes/download-on-demand-api.md` (a `source` field).

`SUPERSEDED-BY-2026-08-26-DOCX.md` is amended. `p2-instructions-csv-complete-extraction-audit.md:24` and
`reconcile-instruction-csv.py:40` say the encodings file was *not read*, which stays true. Correction-sweep archives,
`FABRICATION-AUDIT-FAN-OUT-SPEC.md`, and the narrative extractor under `engineering/knowledge-base/P2-support/` are
history or unused, and keep the old paths. The extractor checks `.exists()` before reading.
