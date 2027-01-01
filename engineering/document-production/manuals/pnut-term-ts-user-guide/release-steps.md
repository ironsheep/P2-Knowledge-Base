# Release steps: PNut-Term-TS User Guide v1.0.2

The certificate for the build of 2026-12-31 21:30. `audit-release-steps.py` reads it.

build: 2bf324c90bf67ff56775fd7c0757a59e
read: SKILL.md e87e88912b82c3ea1cfa23a207b8a2c8
read: project-overlay.md 7eb84695d96265a10945cbaddef2ea6f
read: changelog-voicing.md f169e40954c955203e643367be95e476
read: changelog-style-guide.md 7c44796278245875b705adcfe0a46354
read: page-fault-standard.md d3381835e82bf30d719d849e0f58e74b
pages confirmed: 46 of 46
changelog lines checked: 23 of 23
source changes matched: 20 of 20
step Phase 0: PNut-Term-TS User Guide v1.0.2, one PDF, prior tag pnut-term-ts-user-guide-v1.0.1, packet pnut-term-ts-user-guide/ in the campaign folder; the two skill files (468 and 333 lines), both changelog guides (798 and 198) and the page-fault standard (57) read whole before Phase 1, and the skill files again before Phase 2
step 1a: first runner 14 passed, 3 RED as expected (release-steps, descriptor-baseline, current-version); log 322 of 322 lines read, 23 warning lines judged, none visible on a page: 9 underfull boxes at table spacing, 5 overfull boxes (0.27pt at two tables, 2.99 to 3.00pt at three framed screenshots), 2 table-width notices of 0.27pt, 4 option notices, 1 column notice, 2 font notices
step 1b: the same as the approved render look-v11: 46 of 46 pages, 0 .tex lines and 0 log warnings differ; 3 LOOK passages and the caption count explained (two figure-list captions now short, CHANGES.md row 19, the option table's empty title gone); 2145 source runs checked, 0 not found; 10 figures, 14 tables and 15 listings in source and PDF; .tex 2681 of 2681 lines read
step 1c: word diff read whole, 314 of 314 lines, both master files; 20 of 20 CHANGES.md rows found on their pages; 47 to 46 pages, 3.4% of released words gone, headings 63 to 63, style unchanged; the largest change is the short titles in the List of Figures
step 1d: 46 of 46 pages viewed, two to a row, and all 47 pages of v1.0.1 beside them; all ten figures viewed enlarged; no fault found; overall look as v1.0.1
step 1e: audit-pdf-metadata.py with --prior 1.0.1 --require-rights CLEAN; the rights name Iron Sheep Productions alone, as the licence page does
step 1f: does not apply: not an app note, prints no Revision History, has no YAML companion
step 2a: audit-changelog run with the Skill tool, READY, no finding: both text checks empty, 23 of 23 lines found on the pages, 20 of 20 rows matched (1, 17 and 20 left out: version stamp, a typing error, a capital letter)
step 2b: heading v1.0.2 (2026-12-31); cover and index both say December 2026
step 2c: master changelog copied to DOCs/pnut-term-ts-user-guide-changelog.md, byte for byte
step 2d: does not apply: the guide ships no programs and has no ZIP
step 2e: index version and month changed; its description reread, still true of this edition
step 3a: PUBLISH line 2026-12-31 21:30 added, freshness row current; PLATFORM lines up to 2026-12-29 dropped, since all 18 documents have a later PUBLISH; superseded PUBLISH lines and the notes about them dropped too; the 12-30 and 12-31 lines stay
step 3b: roster row 1.0.2, detail entry written, descriptor tag pnut-term-ts-user-guide-v1.0.2 with 2026-12-31 and 46pp; its pointers to the Architect's Guide now say Part IV, and its feed version v1.0.7
step 3c: document dashboard row 1.0.2 and 46 pages; heads board newest PNut-Term-TS User Guide v1.0.2, all 18 released; no old version of this guide left
step 3d: no row for this guide, by design: the announcement lists the P2 references put out for review; its 16 rows all agree with their latest tags
step 3e: all three features already adopted; a note under footnote 12 records that they hold on v1.0.2
step 3f: no finding closes: F-316 keeps only its XMP part, which covers every document; drain row closed; the punch-list mention is history and the workspace has no punch list; campaign file marked released; register hygiene CLEAN
step 3g: cover, metadata, request.json, both changelogs, index, two dashboards, roster row, detail, ledger, freshness row and descriptor all say 1.0.2; page count 46 throughout; the tag to make is pnut-term-ts-user-guide-v1.0.2, after v1.0.1
step Phase 4: audit-current-version.py GREEN, 799 pages read, 3 version statements, 0 wrong or missing; the workspace README still said the template was undecided, so its wiring section was rewritten
step 5a: committed first, each diff read: four platform files with their ledger lines, five check tools, the page-fault standard and two Forge guides
overlay "Augments Phase 1 — VERIFY: add the example-corpus identity gate": no example library; the runner's identity check is GREEN with 0 files
overlay "Augments Phase 1 — VERIFY: the in-doc Revision History agreement gate": does not apply, the PDF text has no Revision History
overlay "Augments Phase 1 — VERIFY: the PDF metadata gate (MANDATORY, every release)": CLEAN with --prior 1.0.1 --require-rights
overlay "Augments Phase 1 — VERIFY: the all-caps line-break search must use `-layout`": 0 hits, and 0 in the prior PDF
overlay "Augments Phase 5 — the example ZIP is NOT gitignored in this repo": does not apply, there is no ZIP
overlay "Augments Phase 3 — advance `last_published_tag` to the tag THIS release creates": set; fleet loop shows only this guide, until its tag exists, and two unreleased manuals
overlay "Augments Phase 5 — a manual release's push publishes unreleased KB content (F-476)": GREEN, no KB content past v1.27.2
overlay "Augments Phase 0 — release cadence: which vehicle carries a fix": one patch bump, 1.0.1 to 1.0.2, carries every open correction for this guide
