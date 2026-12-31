# Release steps: P2AN004 v1.0.5

The certificate for the build of 2026-12-31 13:44. `audit-release-steps.py` reads it.

build: cab6f10385c1502d858e32a9768baffb
read: SKILL.md e87e88912b82c3ea1cfa23a207b8a2c8
read: project-overlay.md 7eb84695d96265a10945cbaddef2ea6f
read: changelog-voicing.md f169e40954c955203e643367be95e476
read: changelog-style-guide.md 7c44796278245875b705adcfe0a46354
sheets viewed: 23 of 23
changelog lines checked: 20 of 20
source changes matched: 23 of 23
step Phase 0: P2AN004 v1.0.5, one PDF, prior tag p2an004-v1.0.4, packet P2AN004/ in the campaign folder; Stephen named it on 2026-12-31
step 1a: first runner 14 passed, 4 RED as expected (zip-currency, release-steps, descriptor-baseline, current-version); log 321 of 321 lines read, 12 warnings judged, none visible as a fault: 4 option notices, 1 column notice, 2 font notices (cover small capitals print as normal capitals, as in v1.0.4), 5 underfull boxes, 2 of them slightly loose lines on page 18; no overfull box
step 1b: 7 LOOK lines explained: overall share and the R3 section (CHANGES.md rows 4, 13 to 18), Revision History three times (row 22), Pitfalls & Notes (rows 18, 21, 23), See It Work (row 20); 1096 source runs checked, 0 not found; 3 figures, 3 tables and 3 listings in source and PDF; .tex 1177 of 1177 lines read
step 1c: word diff read whole, 403 of 403 lines; 23 of 23 CHANGES.md rows found on their pages, row 10's page number corrected from 9 to 10; other changes trace to the read-through record; 16 to 18 pages, 20.3% of released words gone, headings 17 to 17, style unchanged
step 1d: 18 of 18 pages viewed at readable full size, 16 of 16 pages of v1.0.4, and 23 of 23 side-by-side sheets; no visible fault; page 18 holds only the Acknowledgments; overall look as v1.0.4
step 1e: 7 fields verified; one hit, the 1.0.4 row of the printed Revision History, which is right; rights present
step 1f: Revision History top row 1.0.5 equals the cover, and rows 1.0.0 to 1.0.4 all have tags; the YAML companion agrees on the facts but still describes the v1.0.4 programs (F-839), held by Stephen until every document is released
step 2a: audit-changelog first NOT READY: one banned "no longer", an opening line that claimed too much, and changes without a line (R1 timing start, dark frequency, clamp fault-finding, FILT1's reset setting, release of the self-test pins); fixed; then READY, both text checks empty, 20 lines found on the pages, 23 rows matched (1, 20, 21's second half, 22 and 23 left out: version stamp, wording, minor precision, house form, repeated text)
step 2b: heading v1.0.5 (2026-12-27), the date the page prints; index says 1.0.5 and December 2026, as the cover does
step 2c: master changelog copied to DOCs/p2an004-changelog.md, byte for byte
step 2d: headers verified 3 of 3; 3 of 3 programs compile with and without -d; corpus identity 3 of 3; library README and PURPOSES read, correct; ZIP rebuilt, 4 of 4 files identical
step 2e: index version and month changed; description reread, "defer their absolute calibration to a hardware pass" replaced, as the note no longer says it; ZIP linked in index and announcement
step 3a: PUBLISH line 2026-12-31 13:44 added, the v1.0.4 line removed, freshness row current; no PLATFORM line dropped, since P2AN006, P2AN007 and PNut-Term-TS are still to be rebuilt
step 3b: roster row 1.0.5, detail entry written, descriptor tag p2an004-v1.0.5 with 2026-12-31 and 18pp; the descriptor's dark-frequency line corrected
step 3c: document dashboard row 1.0.5 and 18 pages; heads board newest P2AN004 v1.0.5, 3 more approved; no old version of this note left
step 3d: announcement row v1.0.4 -> v1.0.5, both from tags; its heading still had the old title and was corrected; description reread, still true; the other 15 rows agree with their latest tags
step 3e: all four features already adopted; footnote 20 records that they hold on v1.0.5
step 3f: F-815 closed and archived after reading pages 5, 6, 8 and 9; F-280 and F-317 no longer list this note; its drain row is closed; the "few ppm" punch-list item removed, comm check empty; campaign file marked released; register hygiene CLEAN
step 3g: cover, metadata, request.json, both changelogs, Revision History, index, two dashboards, roster row, detail, ledger, freshness row, descriptor and announcement all say 1.0.5; page count 18 throughout
step Phase 4: audit-current-version.py GREEN, 797 pages read, 3 version statements, 0 wrong or missing
step 5a: the version gate and the pages it corrected went into four commits of their own before this release (ef75ded9, e664956b, ebd739bd, 2c6e223e)
overlay "Augments Phase 1 — VERIFY: add the example-corpus identity gate": identity 3 of 3 GREEN, then ZIP currency 4 of 4 GREEN
overlay "Augments Phase 1 — VERIFY: the in-doc Revision History agreement gate": read from the PDF, cover 1.0.5 and top row 1.0.5
overlay "Augments Phase 1 — VERIFY: the PDF metadata gate (MANDATORY, every release)": 7 fields verified with --prior 1.0.4 --require-rights
overlay "Augments Phase 1 — VERIFY: the all-caps line-break search must use `-layout`": 1 hit, "RC-decay" on page 2, a real hyphen, the same as in the prior PDF
overlay "Augments Phase 5 — the example ZIP is NOT gitignored in this repo": ZIP staged by explicit path and seen in the staged list
overlay "Augments Phase 3 — advance `last_published_tag` to the tag THIS release creates": set; fleet loop shows only this note, until its tag exists, and two unreleased manuals
overlay "Augments Phase 5 — a manual release's push publishes unreleased KB content (F-476)": GREEN, no KB content past v1.27.2
overlay "Augments Phase 0 — release cadence: which vehicle carries a fix": one patch bump, 1.0.4 to 1.0.5, carries every open correction for this note
