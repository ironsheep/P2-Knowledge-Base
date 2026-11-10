# EF index — draft from the 2026-11-09 run audit

Working output of `2026-11-09-evidence-trust-audit-study.md` pass 1. One row per accepted entry
in `hardware-verification/P2-EMPIRICAL-FINDINGS.md`, with the fields of
`AUTHORITATIVE-SOURCES.md` §1.5.4 that the frozen entries do not carry. It becomes the maintained
EF index under `hardware-verification/` when the fix change set lands. Rows are as read by the
audit agents; register rows (in the study) were hand-checked, these index rows were not each
re-opened.

**Common to every row unless stated:** silicon Rev C (the only revision we hold); binary hash not
recorded (all 119); separate execution / observation / conformance verdicts not recorded (all);
`pnut-ts` version stated only per section where it is stated at all.

**Verdicts:** MEETS · RI = record incomplete (fields only) · NMW = needs more work (bench question) ·
DNS = does not support its claim · TOOL = host/toolchain behaviour, not silicon.

| EF | Kind | Doc relation | Verdict | Gap / note |
|---|---|---|---|---|
| 001 | tool | silent | TOOL | host unnamed |
| 002 | tool | agrees (v55) | TOOL | |
| 003 | tool | silent | TOOL | one create-line form tested |
| 004 | tool | contradicts our manual snippet | TOOL | |
| H01 | tool | silent | TOOL | fixed host bug |
| 010 | conformance | contradicts our YAML | RI | clock, toolchain |
| 011 | characterization | silent | RI | Y values, applicability |
| 012 | conformance | agrees (IOSP, Titus) | RI | |
| 013 | conformance | agrees (Titus) | RI | |
| 014 | conformance | agrees (IOSP) | RI | no control |
| 015 | conformance | agrees | NMW | RDPIN restart vs self-restart (register 21) |
| 016 | characterization | contradicts a repeated gotcha | RI | negative measured once; two bytes, one rate |
| 017 | conformance | agrees (Silicon Doc) | RI | Y=%00 only |
| 018 | conformance | documents-conflict (PASM2 manual) | NMW | ADDS cases do not separate unsigned carry (register 19) |
| 019 | regression | silent | RI | "4% offset" unexplained |
| 020 | conformance | contradicts IOSP ch05 | NMW | no flag preset; one family member (register 18) |
| 021 | tool | silent | RI | prior-session, no test |
| 022 | tool | silent | RI | synthesis |
| 023 | characterization | silent | RI | clock |
| 024 | characterization | contradicts our derived nominal | RI | VIO value; served ≤9 mV (register 20) |
| 025 | tool | contradicts v55 | TOOL | |
| 026 | tool | contradicts v55 | TOOL | widths not ∝ \|n\| (register 17) |
| 027 | tool | contradicts v55 ranges | TOOL | bounds partly untested |
| 028 | tool | contradicts our manual | TOOL | |
| 029 | tool | contradicts an earlier finding | TOOL | |
| 030 | tool | contradicts v55 | TOOL | width only |
| 031 | tool | documents-conflict (v55 vs REF) | TOOL | |
| 032 | tool | silent | TOOL | default POLAR only |
| 033 | conformance | contradicts "must immediately precede" | RI | M4 described differently from the program |
| 034 | characterization | agrees (Silicon Doc) | NMW | streaming rate folds start-up (register 22) |
| 035 | conformance | agrees | RI | |
| 036 | conformance | agrees (P2AN007) | RI | |
| 037 | characterization | silent | RI | |
| 038 | conformance | agrees (P2AN007) | RI | grounds line contradicts served advice (register 11) |
| 039 | conformance | agrees | RI | 1 µs build inconsistent |
| 040 | conformance | agrees | RI | compiler-determined |
| 041 | tool | agrees (v55) | TOOL | |
| 042 | tool | contradicts our manual | NMW | status vs its own provenance block |
| 043 | tool | contradicts `logic.yaml` | DNS | PNut half (register 8) |
| 044 | tool | agrees (v55) | TOOL | |
| 045 | tool | silent | TOOL | PNut hang not served |
| 046 | tool | silent | TOOL | |
| 047 | tool | agrees (REF) | TOOL | |
| 048 | tool | silent | DNS | tested the inline arg, not the directive (register 7) |
| 049 | tool | agrees (REF) | TOOL | |
| 050 | tool | contradicts the REF | NMW | no positive SET control |
| 051 | tool | silent | TOOL | CLEAR only |
| 052 | tool | contradicts v55 | TOOL | |
| 053 | boundary-map | silent (refutes a community report) | RI | |
| 054 | conformance | agrees | RI | |
| 055 | characterization | contradicts our YAML | RI | no program named |
| 056 | characterization | silent | RI | refined by 070/072, no pointer |
| 057 | characterization | agrees | NMW | residue vs debugger perturbation not separated |
| 058 | conformance | agrees | RI | |
| 059 | characterization | silent | RI | |
| 060 | tool | silent | RI | assembler; no program |
| 061 | tool | contradicts our manual | RI | prior-session, no artefact |
| 062 | conformance | agrees; contradicts our guide | RI | |
| 063 | conformance | agrees | RI | |
| 064 | conformance | agrees | RI | |
| 065 | characterization | silent | RI | |
| 066 | erratum-reproduction, workaround-validation (E2) | agrees (KNOWN BUGS) | RI | |
| 067 | erratum-reproduction, boundary-map (E1) | agrees (KNOWN BUGS) | RI | ALTD only |
| 068 | erratum-reproduction, characterization (E3) | silent | RI | not-tested cases |
| 069 | erratum-reproduction (E4) | contradicts Silicon Doc STREAMER | NMW | one non-Goertzel mode (register 9) |
| 070 | erratum-reproduction, workaround-validation (E5) | silent | RI | SINC mode not stated |
| 071 | erratum-reproduction, workaround-validation (E6) | contradicts the %TT table | NMW | %00001 only, INA only (register 10) |
| 072 | characterization | agrees (Silicon Doc SINC2 note) | RI | reclassified in place |
| 073 | conformance, boundary-map | agrees / silent | RI | blocking promise unscoped |
| 074 | erratum-reproduction, boundary-map (E7) | contradicts the blocking promise | RI | corrected in place |
| 075 | workaround-validation (E3) | silent | RI | |
| 076 | workaround-validation (E4+E5) | silent | RI | title wider than tested |
| 077 | workaround-validation (E7) | silent | RI | |
| 078 | characterization, boundary-map (E3) | silent | RI | |
| 079 | characterization, boundary-map (E3) | silent | RI | |
| 080 | boundary-map (E3) | silent | RI | |
| 081 | characterization, boundary-map (E3) | agrees | RI | universal title |
| 082 | characterization (E3) | silent | RI | universal title |
| 083 | characterization (E3) | silent | RI | analysis script not shown hand-traced |
| 084 | erratum-reproduction, boundary-map, workaround-validation (E7) | silent | RI | title corrected in place |
| 085 | conformance, characterization | agrees | RI | |
| 086 | erratum-reproduction, boundary-map (E7) | silent | RI | `OBSERVED` arms |
| 087 | workaround-validation (E7) | silent | RI | |
| 088 | workaround-validation (E7) | silent | RI | writes at WAITX #12 only |
| 089 | characterization | silent | RI | search terms not recorded |
| 090 | conformance, characterization | agrees (Silicon Doc) | NMW | arms differ in two ways (register 6) |
| 091 | conformance, characterization | agrees | RI | AUGD not run |
| 092 | conformance, regression | agrees | RI | run justification thin |
| 093 | conformance | documents-conflict | RI | unjudged WXPIN step |
| 094 | characterization | silent | RI | |
| 095 | characterization | silent | RI | true reading not pre-registered |
| 096 | characterization | silent | RI | |
| 097 | characterization | silent | RI | %10101/%10110 observable (register 23) |
| 098 | characterization | silent | RI | |
| 099 | characterization | silent | RI | interrupt path not tested |
| 100 | characterization | silent | RI | clock |
| 101 | characterization | silent | RI | |
| 102 | conformance, characterization | agrees (baud only) | RI | precondition not served (register 32) |
| 103 | tool | silent | TOOL | name length/case not excluded |
| 104 | characterization | silent | RI | |
| 105 | characterization, boundary-map | silent | RI | headline states inferred state |
| 106 | characterization, tool | silent | RI | re-run raw values not quoted |
| 107 | characterization, tool | contradicts PASM2 manual p.74 | RI | 46 siblings not run (register 1) |
| 108 | characterization | silent | RI | |
| 109 | characterization | silent | RI | |
| 110 | characterization | silent | RI | |
| 111 | characterization | silent | RI | |
| 112 | conformance, characterization | documents-ambiguous (headline says contradicts) | RI | register 33 |
| 113 | characterization, boundary-map | silent | RI | SETQ precondition unstated |
| 114 | characterization | documents-ambiguous ("OR'd") | RI | served clause misleads (register 26) |
| 115 | characterization | silent | RI | |
| 116 | characterization | silent | RI | two cases, no rule |
| 117 | conformance, characterization | agrees | RI | |
| 118 | characterization | silent | RI | |
| 119 | characterization | silent | RI | |
| 120 | conformance | contradicts Spin2 doc (−1) | RI | trap served correctly |
| 121 | characterization | silent | RI | |
| 122 | conformance | documents-conflict (recorded as agrees) | RI | register 33 |
| 123 | characterization | silent | RI | |

**Totals (119, counted from the table):** MEETS 0 · RI 85 · NMW 10 · DNS 2 · TOOL 22. No entry
meets the full §1.5.4 record, because no entry carries a hash or separate verdicts; the record
fields are what the index supplies. Ten entries need a bench question before their served claims
can stand as written; two do not support the claim they are served for. (Several TOOL rows also
carry served over-reach; those are in the study register.)
