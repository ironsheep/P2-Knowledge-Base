# Release steps: P2AN007 v1.0.5

The certificate for the build of 2026-12-31 13:46. `audit-release-steps.py` reads it.

build: 7ffb729902e5fe9d3a9965106164db61
read: SKILL.md e87e88912b82c3ea1cfa23a207b8a2c8
read: project-overlay.md 7eb84695d96265a10945cbaddef2ea6f
read: changelog-voicing.md f169e40954c955203e643367be95e476
read: changelog-style-guide.md 7c44796278245875b705adcfe0a46354
sheets viewed: 30 of 30
changelog lines checked: 19 of 19
source changes matched: 19 of 19
step Phase 0: P2AN007 v1.0.5, one PDF, prior tag p2an007-v1.0.4, packet P2AN007/ in the campaign folder; the two skill files (468 and 333 lines) and both changelog guides (798 and 198) read whole before Phase 1, and again part way through Phase 2: the changelog, ZIP and published copy were edited before that second read, then checked against it, and stand
step 1a: first runner 14 passed, 4 RED as expected (zip-currency, release-steps, descriptor-baseline, current-version); log 313 of 313 lines read, 10 warning lines judged, none visible as a fault: 4 option notices, 1 column notice, 2 font notices (cover small capitals), 3 underfull boxes after tables; no overfull box
step 1b: 4 LOOK lines explained: overall share (CHANGES.md rows 1 to 19), Recipe R3 (rows 10, 11), Revision History and its 302-word passage (row 17); 1221 source runs checked, 0 not found; no figures, 3 tables (pages 3, 4, 19) and 7 listings in source and PDF; .tex 1361 of 1361 lines read
step 1c: word diff read whole, 436 of 436 lines; 19 of 19 CHANGES.md rows found on their pages; every change traces to a row; 16 to 19 pages, 17.7% of released words gone, headings 20 to 20, style unchanged
step 1d: 19 of 19 pages viewed at full size, and 30 of 30 side-by-side sheets, which show all 16 pages of v1.0.4; overall look as v1.0.4; judged ordinary hyphenation, not faults: "pub-lishing" inside the cover box, and one word divided over each of two page turns (14 to 15, 17 to 18)
step 1e: 7 fields verified; one hit, the 1.0.4 row of the printed Revision History, which is right; rights present
step 1f: Revision History top row 1.0.5 equals the cover, and rows 1.0.0 to 1.0.4 all have tags; the YAML companion differs only on the mailbox recipe (F-842), held by Stephen until every document is released
step 2a: audit-changelog run with the Skill tool, READY: both text checks empty, 19 of 19 lines found on the pages, 19 of 19 rows matched (1 and 13 left out: version stamp, a removed pointer)
step 2b: heading v1.0.5 (2026-12-27), the date the page prints; index says 1.0.5 and December 2026, as the cover does
step 2c: master changelog copied to DOCs/p2an007-changelog.md, byte for byte
step 2d: headers verified 6 of 6; 6 of 6 programs compile with and without -d; corpus identity 6 of 6; library README and PURPOSES read, correct; ZIP rebuilt, 7 of 7 files identical
step 2e: index version and month changed; its description said every cross-cog claim is confirmed on silicon, but the programs have changed since that run, so it now says the publishing methods were measured (EF-036 to EF-039); "aligned" added; ZIP linked in index and announcement
step 3a: PUBLISH line 2026-12-31 13:46 added, the v1.0.4 line removed, freshness row current; no PLATFORM line dropped, since PNut-Term-TS is still to be rebuilt
step 3b: roster row 1.0.5, detail entry written, descriptor tag p2an007-v1.0.5 with 2026-12-31 and 19pp
step 3c: document dashboard row 1.0.5 and 19 pages; heads board newest P2AN007 v1.0.5, 1 more approved; no old version of this note left
step 3d: announcement row v1.0.4 -> v1.0.5, both from tags; its silicon sentence narrowed as in the index; the other 15 rows agree with their latest tags
step 3e: all four features already adopted; footnote 27 records that they hold on v1.0.5
step 3f: F-817 closed after reading page 4, F-317 closed after reading the Subject of all seven app-note PDFs against their covers, both archived; F-842 stays open; drain row closed; the four punch-list mentions are history; no punch list in the workspace; campaign file marked released; register hygiene CLEAN
step 3g: cover, metadata, request.json, both changelogs, Revision History, index, two dashboards, roster row, detail, ledger, freshness row, descriptor and announcement all say 1.0.5; page count 19 throughout
step Phase 4: audit-current-version.py GREEN, 797 pages read, 3 version statements, 0 wrong or missing
step 5a: no shared file needs a commit of its own; the PNut-Term-TS line in the roster is left out of this commit
overlay "Augments Phase 1 — VERIFY: add the example-corpus identity gate": identity 6 of 6 GREEN, then ZIP currency 7 of 7 GREEN
overlay "Augments Phase 1 — VERIFY: the in-doc Revision History agreement gate": read from the PDF, cover 1.0.5 and top row 1.0.5
overlay "Augments Phase 1 — VERIFY: the PDF metadata gate (MANDATORY, every release)": 7 fields verified with --prior 1.0.4 --require-rights
overlay "Augments Phase 1 — VERIFY: the all-caps line-break search must use `-layout`": 0 hits, and 0 in the prior PDF
overlay "Augments Phase 5 — the example ZIP is NOT gitignored in this repo": ZIP staged by explicit path and seen in the staged list
overlay "Augments Phase 3 — advance `last_published_tag` to the tag THIS release creates": set; fleet loop shows only this note, until its tag exists, and two unreleased manuals
overlay "Augments Phase 5 — a manual release's push publishes unreleased KB content (F-476)": GREEN, no KB content past v1.27.2
overlay "Augments Phase 0 — release cadence: which vehicle carries a fix": one patch bump, 1.0.4 to 1.0.5, carries every open correction for this note
