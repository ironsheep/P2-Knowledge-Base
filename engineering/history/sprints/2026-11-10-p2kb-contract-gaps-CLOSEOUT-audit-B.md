# Closeout audit B — contract-gaps plan §10-§17, Blast Radius, Planning Gate forward commitments

Paths: KB = deliverables/ai/P2/. EF = engineering/ingestion/external-sources/hardware-verification/P2-EMPIRICAL-FINDINGS.md. SD-ranges = engineering/ingestion/sources/silicon-doc/carriage-walk-2026-11-07/.
Release diff computed: `git diff --name-only v1.25.5..v1.26.0 -- deliverables/ai/P2/` (previous tag is v1.25.5; v1.25.6 was never tagged) = 504 files (500 M, 4 A, 0 D), all .yaml.

| § | commitment (short) | status | evidence file:line / count | note |
|---|---|---|---|---|
| 10 | CALLD far field and `##` 18-bit S: bench arms A, B; compiler on punch list 14, 15 | SHIPPED | EF-106 (P2-EMPIRICAL-FINDINGS.md:1926), EF-107 (:1938); DRAFTS/PNUT-TS-PUNCH-LIST.md:161 (item 14), :192 (item 15), :234 (new item 16) | arms ran; punch items sent on |
| 10 | TRGINT under STALLI: arm H | SHIPPED | EF-112 (:1994); KB language/pasm2/trgint1.yaml:13-24; trgint2.yaml:13-14 | TRGINT2/3 stated unmeasured |
| 10 | Async RX stop bit (SD:4727-4736) | SHIPPED | KB architecture/smart-pins/smart-pin-11111-async-serial-receive.yaml:10-17, :242 ("no stop-bit step") | sources: block names the SD section, not the line numbers |
| 10 | Two AUGS in a row: "not documented" in augs.yaml | SHIPPED | language/pasm2/augs.yaml:46; also augd.yaml:36 | |
| 10 | ALTI I bit in other modes: "not documented" in alti.yaml | SHIPPED | language/pasm2/alti.yaml:43 | |
| 10 | XORO32 algorithm "not documented" on xoro32.yaml | SHIPPED | language/pasm2/xoro32.yaml:25 | |
| 10 | SEUSS permutations on seussf/seussr | SHIPPED | language/pasm2/seussf.yaml:15; seussr.yaml:15 | |
| 10 | Egg-beater phase on hub.yaml | SHIPPED | architecture/hub.yaml:74 | |
| 10 | COGINIT start time on coginit.yaml | SHIPPED | language/pasm2/coginit.yaml:24 | |
| 10 | SETQ start-up formula on setq_block_ops.yaml | SHIPPED | language/pasm2/concepts/setq_block_ops.yaml:208 ("the clocks a block transfer spends before its first long moves"), :39, :49, :184, :207 | file is under concepts/, plan names it bare |
| 10 | Verify: no item closed by inference; none contradicts a later source | AMBIGUOUS | no artifact | cannot be shown by files; change-set audit record claims review only |
| 11 | architecture/cog_state.yaml exists, one canonical home | SHIPPED | architecture/cog_state.yaml, 454 lines, 23 states (`states:` L52-L407) | new file; in deliverables/ai/p2kb-index.json and engineering/tools/p2kb-categories.json |
| 11 | Each state: sets / consumes / ends / COGINIT resets | SHIPPED | 23 x set_by/consumed_by/ended_by, 23 running_cog + 23 free_cog cells (grep counts) | |
| 11 | Every cell has a source or EF; no-answer = "Not documented" | SHIPPED | 23 state-level `source:` + 23 coginit-level `source:`; header :8 lists EF-033..EF-123; Not-documented cells e.g. :59, :79, :96 | SD cited by section name, not SD line numbers (plan lists SD:398 ...) |
| 11 | Arms C, D, F, G, I applied | SHIPPED | EF-108, -109, -110, -111, -113, -123 cited cog_state.yaml:8, :76, :88, :112, :129 | |
| 11 | system-registers COGINIT lines point to cog_state | SHIPPED | architecture/system-registers/complete-system-registers-index.yaml:136, :149, :257, :328; dira-dirb-registers.yaml; "Cleared on reset and COGINIT" now 0 hits | |
| 11 | Wrong COGINIT text at language/spin2/methods/coginit.yaml:134-135 fixed, points to cog_state | SHIPPED | language/spin2/methods/coginit.yaml:130, :145; language/pasm2/coginit.yaml:37 | |
| 11 | Edge: restart in place against a free cog | SHIPPED | cog_state.yaml:45-47 (running_cog vs free_cog), :59-60, :79-80, :96-97 | |
| 11 | Error: no cell infers from a neighbouring state | AMBIGUOUS | none | 23 states not re-derived cell by cell |
| 12 | F-640 fix (spin2-pasm2-integration mixed_execution_modes) | SHIPPED | language/spin2/integration/spin2-pasm2-integration.yaml:310 (`JMP ptra`), :321-322; register: operations/correction-sweeps/2026-11-10-v1.26.0-P2KB-CORRECTION-FINDINGS-archive.md:20 (RESOLVED) | |
| 12 | Sweep by operand over KB and 14 masters | SHIPPED | «#464» CLOSED text; archive :27; KB remaining `#\@`/`##@` hits are rule text (spin2-pasm2-integration.yaml:399-402, at.yaml:221) | no per-operand search record file; evidence is task text + archive |
| 12 | Whole-file record as a pre-tag gate with negative control | SHIPPED | engineering/tools/validation/audit-yaml-certification-record.py (14,278 bytes); `--negative-control` run: "Negative control: PASS" | I ran it read-only |
| 12 | Gate wired into validate-dod-release.py | SHIPPED | engineering/tools/validate-dod-release.py:1729 (`validate_yaml_certification_record`), :2054 (in check list) | |
| 12 | Gate passes on the real release diff | SHIPPED | `audit-yaml-certification-record.py --range v1.25.5..v1.26.0`: "PASS: 504 changed YAML file(s), all with a record row" | |
| 12 | Edge: related-only file needs row; deleted file needs none | SHIPPED | script header L4-15 and real_git_cases() L208-246; release deleted 0 files | |
| 12 | audit-kb-pending reads no undecided entry | SHIPPED | correction-sweeps/2026-11-10-v1.26.0-P2KB-CORRECTION-FINDINGS-archive.md:16 ("audit-kb-pending.py --final passed after the live read") | not re-run (project gate) |
| 12 | Error: F-640's fix compiles under audit-kb-code-compiles | AMBIGUOUS | «#464» CLOSED: CP-046..053 (COMPILE-PROOFS.md:1864-2021 exist) | compile gate not re-run |
| 13 | Reach row: BRK bit order (instructions-b.md:311) | SHIPPED | engineering/planning/P2KB-CONTRACT-GAPS-MANUAL-REACH.md:18 | |
| 13 | Reach row: TRGINT wording (instructions-t.md:434,448; appendix-c:443-445), waits on arm H | SHIPPED | MANUAL-REACH.md:20 (updated with EF-112 and replacement text) | |
| 13 | Reach row: XBYTE flags from index (xbyte-body.md:822,1113) | SHIPPED | MANUAL-REACH.md:22 (and :23) | |
| 13 | Reach row: special-registers.md:501 Q write-only | SHIPPED | MANUAL-REACH.md:21 | |
| 13 | Edge: master already correct (instructions-r.md:284) gets no row | SHIPPED | grep `instructions-r.md:284` in MANUAL-REACH.md = 0 | |
| 13 | Error: no change under manuals/ in the sprint's commits | SHIPPED | `git diff --stat 2ab699e2..v1.26.0 -- engineering/document-production/manuals/` empty; same to HEAD | |
| 13 | Running record complete and consistent with plan | PARTIAL | MANUAL-REACH.md has 217 lines (rows :18-:217); plan's 4 rows all present | (a) rows :211-:217 use a different column order (master path first, then master text, then YAML, then note) from the header at :16; (b) rows :105, :107, :109, :110 and :195 still read "waits on the ... YAML wording" although the YAML landed; (c) no column for plan § on :211-:217 |
| 14 | Tag v1.26.0 at the content+index commits | SHIPPED | `git tag`: v1.26.0 (2026-11-09 23:41 UTC) on dd936722; content commit 488a70fc; origin/main contains the tag | task text says "pushed 00:31 UTC" 11-10 |
| 14 | Bump proposed (minor), additive | SHIPPED | v1.26.0 = minor; 4 new YAML files (cog_state, colorspace-and-dvi, instruction_encoding_key, pixel_mixer) | |
| 14 | CHANGELOG entry exists, in KB voice | SHIPPED | CHANGELOG.md:23-57 (`## [1.26.0] - 2026-11-09`, 31 bullets under `### Added`) | |
| 14 | Changelog "written from the diff" (every claim checked; covers the diff) | PARTIAL | CHANGELOG.md:23-57 has only `### Added`; v1.25.5 (:59-67) uses `### Fixed` | v1.26.0 entry has no Fixed/Changed section: nothing on the 358-file `compiler_*` key retirement, F-640/F-643 by id, the removed unsourced claims across ~450 "certified with fixes" files. Also says "183 PASM2 instruction pages point to it"; actual files carrying the pointer at v1.26.0 = 186 (`git grep -lF "See language/pasm2/concepts/instruction_encoding_key.yaml" v1.26.0`) |
| 14 | README badge | SHIPPED | README.md:5 (`version-1.26.0`) | |
| 14 | YAML-HEAD-DASHBOARD.md release row | PARTIAL | engineering/operations/YAML-HEAD-DASHBOARD.md:18 | row says "477 modified files in deliverables/ai/P2/"; actual 500 modified + 4 added = 504 (git diff --diff-filter=M = 500) |
| 14 | engineering/README.md YAML row | SHIPPED | engineering/README.md:22 (v1.26.0 2026-11-09) | |
| 14 | Published p2kb_find / p2kb_get probes (one fix, one alias) after 5 min | AMBIGUOUS | «#467» CLOSED text only ("Live read ... COGINIT $8000_000F fix and cog_state alias published"); archive :16 | no probe transcript in a file; not re-probed (outside scope) |
| 14 | Change-set audit record | SHIPPED | engineering/operations/correction-sweeps/2026-11-09-v1.26.0-change-set-audit.md (51 lines): 3 passes, findings by class, arbiter rulings, "What was not checked" | header says "about 505 YAML files (four new)"; actual 504 |
| 14 | Audit record's cited artifacts exist (SOURCE-ERRATA E-032, VO-J-056) | SHIPPED | SOURCE-ERRATA.md:117, :922 (E-032); VERIFICATION-OPPORTUNITIES.md:101 (VO-J-056) | |
| 14 | Stephen's review before the version | SHIPPED | change-set audit header L3 ("Stephen reviewed the change set on 2026-11-09") | |
| 15 | SILICON-DOC-CARRIAGE-LEDGER.md + range-1..8 files | SHIPPED | SILICON-DOC-CARRIAGE-LEDGER.md (92 lines); carriage-walk-2026-11-07/range-1..8.md + BRIEF.md | |
| 15 | Totals 387/94/51/53/37 of 622 | SHIPPED | ledger table L22-35 (387+94+51+53+37 = 622) | per-range 7/5, 5/2, 4/16, 3/4, 7/7, 9/2, 12/10, 4/7 match ledger |
| 15 | Every SD heading has a disposition | SHIPPED | each range file has `## Sections` table with a Disposition column (e.g. range-8.md:18-36) | |
| 15 | Edge: facts already in plan marked, not counted twice | SHIPPED | "IN-PLAN §n" in Disposition column (e.g. range-2.md:32, range-8.md:111) | |
| 15 | Error: sample of MATCH rows re-read by hand | PARTIAL | tables/notes: range-1.md:202, range-2.md:129, range-3.md:312, range-4.md:233, range-6 inline "RE-READ" (:37, :38, :70, :80, :81), range-5 inline («#456» re-read) | no re-read sample for range-7 or range-8 (range-8 has 0 "re-read" hits); range-7 closure para L146 covers fixed rows only |
| 15 | Ledger rows closed or marked | PARTIAL | grep of bare MISMATCH/PARTIAL/NOT-CARRIED cells | still bare: range-1.md:58 (row 161 colorspace) and :81 (row 222 100 uA) say "stay with their ranges" - content now carried (strm/colorspace-and-dvi.yaml:25,89; architecture/clock_system.yaml:297) but the rows were never re-marked; range-7.md:111 (SD:4799-4804, PARTIAL, `architecture/boot-rom/spi-flash-boot.yaml` not edited, hub $00000 holding the image still unstated at spi-flash-boot.yaml:43-44); range-8.md:29 Sections row "PARTIAL (P61..P58 ...)" not updated though serial_loader.yaml:147 fixed it |
| 17 | Walk counts and "26 findings hand-checked, all confirmed" | SHIPPED | ledger L47-L63 ("All 26 ... confirmed") | |
| 17.1 | Range 1 package (MISMATCH 7, NC 5) | SHIPPED | range-1.md:192 Closure; coginit.yaml (spin2/methods:130,145; pasm2:24,37); hub.yaml; reti/special_registers via closure; modc/modz/modcz | 2 PARTIAL rows left unmarked (see §15 row) |
| 17.2 | Range 2 package (5/2): Q, EXECF, REP-hub, XBYTE | SHIPPED | range-2.md:104-122 Closure table; xbyte_engine.yaml:323-339 (single_step_emulation), :115-123 legend; branch_addressing.yaml:51-68,149-155 | REP hub cost kept "not documented here": recorded deviation («#451» CLOSED, range-2.md:111) |
| 17.3 | Range 3 package (4/16): streamer, colorspace, DVI | SHIPPED | range-3.md:189-320 Closure (4 MISMATCH, 16 NC, PARTIAL, MATCH sample); new architecture/streamer/colorspace-and-dvi.yaml (341 lines, `source:` keys L35,65,84,96,111,130,161,321; aliases L5) | new file decided by where agents look (range-3.md:196-203) |
| 17.4 | Range 4 package (3/4): RETI/RESI flags, clock, interrupts, J-file event clearing | SHIPPED | range-4.md:188 Closure (17 CLOSED); reti1.yaml:6-7 (C=IRET1[31], Z=IRET1[30]); jint.yaml:8, jse1.yaml:8, jnpat.yaml:9, jatn.yaml:8, jfbw.yaml:8; clock_system.yaml:150 | |
| 17.5 | Range 5 package (7/7): LOCKTRY, FIFO, sharing | SHIPPED | range-5.md:106 Closure ("7 MISMATCH, 5 contract NOT-CARRIED, 7 PARTIAL"; other 2 NC are mechanism/example); locks.yaml:101-116; hub.yaml; fifo.yaml:64-80; no "power-of-2"/"Minimum transfer" hits remain | |
| 17.6 | Range 6 package (9/2): smart pin repository, RDPIN, mode examples | SHIPPED | range-6.md rows :21-:82 carry CLOSED (task 457); rdpin.yaml:23,32,36 (C = MSB of Z); smart_pins.yaml:433-440 (write-only/read-only); smart-pin-01011:88 (filt1 wording) | |
| 17.7 | Range 7 package (12/10): ADC, USB, async | SHIPPED | range-7.md:146 Closure; 12 MISMATCH + 9 contract NC FIXED; smart-pin-11110:42,46; smart-pin-11111:45 | 1 mechanism NC kept (L52); PARTIAL SD:4799-4804 left (see §15) |
| 17.8 | Range 8 package (4/7): loader, opcode sharing, MODCZ, `[count]` | SHIPPED | range-8.md Findings L128-175; testp.yaml:81, testpn.yaml:67, dirl.yaml:22, getbrk.yaml:10, cogbrk.yaml:26, testb.yaml:2,45-48; byte.yaml:10, word.yaml, long.yaml:10; instruction_encoding_key.yaml:117,164 (empty slots); serial_loader.yaml:66,82,111,130,146-147 | FPGA NC row kept as mechanism |
| 17.9 | Source errata: SD R legend, LOCKREL typo, ORG limit, booter P60 prose, HW loader inversion | SHIPPED (with deviation) | SOURCE-ERRATA.md:753 (E-026 R legend), :781 (E-027 LOCKREL), :807 (E-028 ORG), :831 (E-029 booter P60), :870 (E-030 loader inversion), :898 (E-031 Spin2 ORG $100) | six entries E-026..E-031, not "E-025 to E-029"; E-025 (:735) is the PRNG SETB entry from §6/«#452». Deviation recorded: «#460» CLOSED and ledger L78-80 |
| 17.9 | YAML reached: org.yaml, serial_loader.yaml timing | SHIPPED | «#460» CLOSED; serial_loader.yaml:27,31; org.yaml (in record) | |
| 17.10 | Encoding key: one canonical sourced home | SHIPPED | language/pasm2/concepts/instruction_encoding_key.yaml (166 lines): `letters:` L53-88, `condition_codes` L91, write/c/z/clocks L110-113; sources L159-166 | |
| 17.10 | All comments repointed; `grep -rl encoding-table-reference` = 0 | SHIPPED | grep over deliverables/ai/P2 = 0; 186 files now carry `# [bits|write|c|z|clocks] See language/pasm2/concepts/instruction_encoding_key.yaml` (was 140 at v1.25.5: `git grep -l encoding-table-reference v1.25.5`) | plan says 140; 46 more pointers than planned (CHANGELOG says 183) |
| 17.10 | Every key letter has a source; unexplained letter "not documented" | SHIPPED | instruction_encoding_key.yaml:88 (`no_other_letters`), L117, L159-166 | R row agrees with call.yaml:63 per «#447» |
| 17.10 | The 140 (95 added) certified under §16 | SHIPPED | all 140 files are in the 504-row record (comm of changed set vs record rows = 0 missing) | |
| 17.10 | Error: validate-crossref-keys resolves the new home; diff sample = comment line only | AMBIGUOUS | «#447» CLOSED ("repoint audit ... 137 byte-identical + 3 parsed-neutral, crossref 4358"); audit script was scratchpad (audit447.py), not versioned | not re-run |
| 17.11 | Five `compiler_*` table keys deleted everywhere | SHIPPED | grep `^\s*compiler_(operand_format|encoding|syntax|category|effects):` over deliverables/ai/P2 = 0 | |
| 17.11 | Prose `compiler_*` keys kept | SHIPPED | `compiler_note|portability|behavior` present in 4 files | |
| 17.11 | One script cut + diff audit proving only those lines lost | AMBIGUOUS | «#468» CLOSED ("diff audit over all 358 ... negative control fired") | script not in repo; not re-run |
| 17.11 | 182 other files certified whole + class defects fixed | SHIPPED (with deviation) | «#468» CLOSED: "84 files certified (not the 182 at planning)"; all 358 are in the record | deviation recorded in task text only; not in plan or a file |
| 17.11 | gen-pasm2-encoding-reference.py takes operand column from `syntax:` | SHIPPED | engineering/tools/gen-pasm2-encoding-reference.py:45,47,82,184; no `compiler_category` | |
| 17.11 | update-p2-reference-complete.py `operand_format` copy removed | SHIPPED | grep `operand_format` in the tool = 0 | |
| 17.11 | p2kb-mcp cert-bundle fixtures follow served content | SHIPPED | engineering/tools/p2kb-mcp/cert-bundle/MANIFEST.sha256 (git-ignored): hub.yaml, hubset.yaml, cog_state.yaml sha256 equal to current files | moved from «#468» to «#467»; «#467» CLOSED text does not mention it, evidence is the sha match |
| 17 | Async TX examples rewritten to the SD sequence; IN before first write "not documented" | SHIPPED | smart-pin-11110-async-serial-transmit.yaml:42, :46 | no bench, as the plan ruled |
| 17 | "Not blank after all" SD:3032-3037, 3259-3298 compared | SHIPPED | ledger L83-92 ("Not compared") | |
| 17 | Verify: changed code examples pass audit-kb-code-compiles | AMBIGUOUS | «#461»..«#468» CLOSED texts (compile PASS 3191/3204/3206); not re-run | |
| 17 | Verify: change-set audit re-reads a sample of MATCH rows | AMBIGUOUS | audit record L7-12 reads every file whole; no explicit MATCH-row sample | |
| 16 | YAML-CERTIFICATION-RECORD.md exists | SHIPPED | engineering/operations/YAML-CERTIFICATION-RECORD.md (542 lines; 504 rows) | |
| 16 | Every YAML file in the release diff has a row | SHIPPED | 504 changed (v1.25.5..v1.26.0) vs 504 distinct rows: 0 missing, 0 extra, 0 duplicates | |
| 16 | Row format: file, date, sources read, result | SHIPPED | all 504 rows have 4 cells; results: 450 "certified with fixes", 54 "certified"; dates 2026-11-08 (147), 2026-11-09 (357) | |
| 16 | Certify-list artifact committed | SHIPPED (with deviation) | engineering/planning/P2KB-CONTRACT-GAPS-CERTIFY-LIST.txt, 407 lines, git-tracked | plan says 175; it grew with §17 packages as the plan allowed (§17 "add their files to the list"); 407 < 504 changed files, so the list is not the whole certified set |
| 16 | "Certified whole" content (every claim checked) | AMBIGUOUS | rows only | the record states what was read; claim-by-claim content not auditable from files |
| BR | Guide-layer conformance (audit-guide-conformance --inventory) | AMBIGUOUS | plan shows PASS 49 on 2026-11-07; «#466» CLOSED says PASS 49 before and after | not re-run |
| BR | Fact changes in KB voice + CHANGELOG | PARTIAL | see §14 CHANGELOG row | |
| BR | Release state: README badge, dashboard, engineering/README | PARTIAL | README.md:5 OK; engineering/README.md:22 OK; dashboard :18 has wrong "477" | |
| BR | Counts: yaml-knowledge-base-maintenance §2.6/§2.7 totals | SHIPPED | .claude/skills/yaml-knowledge-base-maintenance/SKILL.md §2.6 L195, §2.7 L226, table L241 "472 changed YAML files ... (2026-11-09)" | dated reading allowed by plan; git-ignored file |
| BR | Compile and bench records | SHIPPED | COMPILE-PROOFS.md:21 (next CP-058), CP-045..CP-057; EF-106..EF-123 (P2-EMPIRICAL-FINDINGS.md:1926-2079); VERIFICATION-OPPORTUNITIES.md VO-J-037..VO-J-056 (28 VO-J-03x/04x/05x rows) | |
| BR | Punch list items 14, 15 closed or sent on | SHIPPED | DRAFTS/PNUT-TS-PUNCH-LIST.md:161 "(SENT ON)", :192 "(SENT ON in cog ...)" | new item 16 added |
| BR | Manuals not changed; reach recorded | SHIPPED | see §13 rows | |
| BR | Analysis carries a pointer to the plan | SHIPPED | engineering/analysis/2026-11-07-chip-simulator-gaps-vs-kb-purpose.md:7 | |
| BR | Release procedure docs (release-yamls §1.5/§5.5, maintenance, PROCESS-DOC-CATALOG, record) | SHIPPED | .claude/skills/release-yamls/SKILL.md:151-157 (sampling), :333 ("32 checks (2026-11-09)"), :361; yaml-knowledge-base-maintenance SKILL.md:248-255 (§2.8); engineering/operations/PROCESS-DOC-CATALOG.md:120-121 | plan said "30 -> 31 checks"; now 32 (33 post-commit per «#467») |
| BR | Bench prototypes folder | SHIPPED | engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-kb-contract-gaps/prototypes/ (callddemo, proto_armB, proto_arms .spin2), tracked; plus RESULTS.md, RUN-SHEET.md, tests/ | plan path `campaigns/2026-11-kb-contract-gaps/` is relative to the hardware-verification folder |
| BR | Silicon Doc walk files; SOURCE-ERRATA (§17.9) | SHIPPED | ledger + range files; SOURCE-ERRATA.md:753-898 | |
| Gate 3 | F-642, F-641, F-424, F-280, F-316, F-317, F-301, F-300 declined, to the manual effort | SHIPPED | all still open in P2KB-CORRECTION-FINDINGS.md (:115, :119, :809, :894, :984, :1093, :1307, :1373) | declined = left open, as stated |
| Gate 3 | F-332, F-341, F-367 to the process plan | SHIPPED | still open: P2KB-CORRECTION-FINDINGS.md:622, :666, :526 | |
| Gate 3 | F-344 to the process plan | AMBIGUOUS | register :53 says F-344 closed 2026-11-10 "by the #64006A Control add-on re-extraction" (archive correction-sweeps/2026-11-10-control-addon-reextraction-...); :442 still lists F-344 under "ingestion, not YAML" | disposition changed outside this sprint; row :442 stale |
| Gate 3 | F-562, F-566, F-354 stay held | SHIPPED | register :215, :187, :448/:571 | F-566 text: "closes when the next KB release serves it" - v1.26.0 was that release (not confirmed it carried the quick-bytes URLs) |
| Gate 3 | F-571 stays with p2kb-mcp; F-299 platform polish; F-418 keeps scope decision | SHIPPED | register :129 (PARTIAL), :1295 area / :1450, :489 ("scope decision owed") | |
| Gate 3 | F-640 joins (§12) | SHIPPED | resolved, archive:20 | |
| Gate 5 | Debug toolbox «#435-437, #441» run after this sprint | SHIPPED | export Pending section: #435, #436, #437, #441 pending, not started | plan says stored seq 28-31; export shows `seq:3` (#435), `seq:4` (#436) |
| #466 | Changed: rows -> commit lists file | SHIPPED | «#466» has no "Changed:" rows; commits cited inline: 2ce0eafb lists COMPILE-PROOFS.md; affacf7f lists PROCESS-DOC-CATALOG.md; 2ad09b6d lists SILICON-DOC-CARRIAGE-LEDGER.md; "Contract-gaps §13: manual reach rows" = ade111f3 lists MANUAL-REACH.md + CERTIFY-LIST.txt | groups 1-2 "Owned by «#467»" (done: CHANGELOG, README, dashboard); groups 4-5 later done under «#465» |
| Dispatch rules | Rules imply artifacts: staging files, CP/F/EF/E ids by arbiter, `*KB:*` line in CP records, record rows 4 cells | SHIPPED | DISPATCH-RULES.md:16-21, :144-149; 23 `*KB:*` lines in CP records; record format verified | no missing artifact found |

## Counts
SHIPPED 82 · SHIPPED-with-deviation 3 (17.9 errata numbering, 17.11 certify 84 not 182, §16 certify-list size) · PARTIAL 7 · AMBIGUOUS 11 · MISSING 0.

## Non-SHIPPED items
PARTIAL
1. §13 reach record: MANUAL-REACH.md rows :211-:217 have a different column order from the header (:16); rows :105, :107, :109, :110, :195 still say "waits on ... YAML wording" though the YAML landed.
2. §14 CHANGELOG.md:23-57: only `### Added`; no Fixed/Changed section (no `compiler_*` retirement across 358 files, no F-640/F-643 ids, no removed-unsourced-claims class); says 183 pointer pages, actual 186.
3. §14 YAML-HEAD-DASHBOARD.md:18 "477 modified files": actual 500 modified + 4 added = 504.
4. §15 MATCH-sample re-read: none recorded for range-7 or range-8 (range-5 only inline notes).
5. §15 unmarked ledger rows: range-1.md:58, :81 (content now carried elsewhere, rows not re-marked); range-7.md:111 (SD:4799-4804 PARTIAL, spi-flash-boot.yaml:43-44 never states the image also sits at hub $00000 - file not edited); range-8.md:29 Sections row still "PARTIAL".
6. Blast Radius "Release state" row is PARTIAL only because of item 3.
7. Blast Radius "Fact changes + CHANGELOG" is PARTIAL only because of item 2.

AMBIGUOUS (not provable from files; not re-run because they are project gates or live probes)
- §10 verify (no inference, none contradicts); §11 "no cell infers from a neighbour".
- §12 F-640 example compiles (CP-046..053 exist, compile gate not re-run).
- §14 live p2kb_find/p2kb_get probes (only «#467» CLOSED text and archive:16).
- §16 "certified whole" content (the record states reads; claim-by-claim not auditable).
- §17.10 crossref resolves + diff-sample audit (script was a scratchpad file); §17.11 cut-script diff audit (same); §17 changed examples compile; §17 change-set audit MATCH-sample; Blast Radius guide-conformance re-run.
- Gate 3 F-344: register :53 closed it 2026-11-10 by a separate re-extraction while :442 still lists it under ingestion; the plan's "to the process plan" disposition was overtaken.

## Stale plan text (plan says X, reality is Y)
- Tasks table (plan ~L858) and §17.9: "E-025 to E-029", five items. Reality: six entries E-026..E-031 (E-025 is the PRNG SETB entry from «#452»; E-031 is Spin2 ORG $100, proven by CP-045). Ledger L78-80 and «#460» CLOSED record this; the plan text does not.
- §17.10 "140 PASM2 files": 140 at v1.25.5, 186 carry the pointer at v1.26.0 (CHANGELOG says 183).
- §17.11 "182 certified under §16": «#468» certified 84.
- §16 "175 files / 91 founding": certify list is 407 lines, record 504 rows, release diff 504.
- Plan header "Status: READY ... sprint started only on Stephen's word": sprint is complete and released as v1.26.0.
- §12 "audit-kb-pending --session lists F-640 as held": F-640 and F-643 are RESOLVED (archive 2026-11-10).
- Blast Radius / release skill "30 checks moves to 31": release-yamls SKILL.md:333 says 32 (2026-11-09); «#467» says 33 post-commit.
- Planning Gate 3 "19 open entries": F-344 and F-640 are now closed.
- Tasks note "«#435»-«#437», «#441» moved to seq 28-31": export shows `seq:3` (#435) and `seq:4` (#436).
- §13 "Reach measured so far" lists 4 rows; MANUAL-REACH.md holds 217 lines of rows (expected growth, plan text is a snapshot).
- Change-set audit record header "about 505 YAML files": 504.
- Record paths: plan's `campaigns/2026-11-kb-contract-gaps/prototypes/` actually sits under engineering/ingestion/external-sources/hardware-verification/.

## Source-citation check on added served assertions
Four new files carry sources: cog_state.yaml (23+23 `source:` keys), colorspace-and-dvi.yaml (`source:` keys L35,65,84,96,111,130,161,321), pixel_mixer.yaml (1 `sources:`), instruction_encoding_key.yaml (`sources:` L159-166). Spot checks of added statements (reti1.yaml, rdpin.yaml, testp/dirl/getbrk/cogbrk, serial_loader.yaml, trgint1.yaml, smart-pin-11110/11111, org.yaml) each carry a document/EF/CP source; SD cited by section name rather than line number. No uncited assertion found in the spot checks; whole-diff sourcing rests on audit-yaml-claim-sourcing (0/0/0 in the task texts, not re-run).
