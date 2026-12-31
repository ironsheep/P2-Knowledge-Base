# Release steps: P2AN006 v1.0.3

The certificate for the build of 2026-12-31 15:46, the second build of v1.0.3. `audit-release-steps.py` reads it.

build: 738fa3b2bdb7f3e60f5a4967ea65bae0
read: SKILL.md e87e88912b82c3ea1cfa23a207b8a2c8
read: project-overlay.md 7eb84695d96265a10945cbaddef2ea6f
read: changelog-voicing.md f169e40954c955203e643367be95e476
read: changelog-style-guide.md 7c44796278245875b705adcfe0a46354
sheets viewed: 25 of 25
changelog lines checked: 19 of 19
source changes matched: 24 of 24
step Phase 0: P2AN006 v1.0.3, one PDF, prior tag p2an006-v1.0.2, packet P2AN006/ in the campaign folder; Stephen named it again on 2026-12-31 after the rebuild; the first build was never tagged or published
step 1a: first runner 14 passed, 4 RED as expected (zip-currency, release-steps, descriptor-baseline, current-version); log 323 of 323 lines read, 13 warning lines judged, none visible as a fault: 4 option notices, 1 column notice, 2 font notices (cover small capitals), 4 underfull boxes at tables, and the layout table on page 5, 0.27pt too wide, with its own notice
step 1b: 5 LOOK lines explained: overall share (CHANGES.md rows 1 to 24), the R3 section (rows 13, 14), the R4 section (rows 15, 16), Revision History and its 223-word passage (row 20); 952 source runs checked, 0 not found; no figures, 5 tables (pages 3, 4, 5, 6, 16) and 6 listings (pages 2, 4, 6, 8, 9, 11) in source and PDF; .tex 1146 of 1146 lines read
step 1c: word diff read whole, 327 of 327 lines; 24 of 24 CHANGES.md rows found on their pages; every change traces to a row; 14 to 16 pages, 21.0% of released words gone, headings 17 to 17, style unchanged
step 1d: 16 of 16 pages viewed, 14 of 14 pages of v1.0.2, and 25 of 25 side-by-side sheets; pages 1, 5, 6, 13, 14 and 16 at full size; every page the same, pixel for pixel, as the test render whose pages were each viewed; no visible fault; overall look as v1.0.2
step 1e: 7 fields verified; one hit, the 1.0.2 row of the printed Revision History, which is right; rights present
step 1f: Revision History top row 1.0.3 equals the cover, and rows 1.0.0 to 1.0.2 all have tags; the YAML companion agrees on constants, API, layout and sizing method, and differs on its subtitle, two pitfalls and the verify line (F-841), held by Stephen until every document is released
step 2a: audit-changelog READY: both text checks empty, 19 of 19 lines found on the pages, 24 of 24 rows matched (1, 2 and 3 left out: version stamp, wording, layout of one table)
step 2b: heading v1.0.3 (2026-12-28), the date the page prints; index says 1.0.3 and December 2026, as the cover does
step 2c: master changelog copied to DOCs/p2an006-changelog.md, byte for byte
step 2d: headers verified 4 of 4, the utility keeps its own; 5 of 5 programs compile with and without -d; corpus identity 4 of 4; library README and PURPOSES read, correct; ZIP rebuilt, 6 of 6 files identical
step 2e: index version and month changed; its title promised to catch an overflow "before it corrupts memory" and now says "soon after it happens", as the cover does; description reread, still true; ZIP linked in index and announcement
step 3a: PUBLISH line 2026-12-31 15:46 added, the v1.0.2 line removed, freshness row current; no PLATFORM line dropped, since P2AN007 and PNut-Term-TS are still to be rebuilt
step 3b: roster row 1.0.3, detail entry written, descriptor tag p2an006-v1.0.3 with 2026-12-31 and 16pp
step 3c: document dashboard row 1.0.3 and 16 pages; heads board newest P2AN006 v1.0.3, 2 more approved; no old version of this note left
step 3d: announcement row v1.0.2 -> v1.0.3, both from tags; its description said "a clear, halted error" and now says "a clear error message"; the other 15 rows agree with their latest tags
step 3e: all four features already adopted; footnote 29 records that they hold on v1.0.3
step 3f: F-280, F-300 and F-301 closed and archived after reading all 18 published PDFs, with `pnut_ts` corrected on three web pages; the P2AN006 half of F-817 closed after reading pages 5 and 14; F-317 no longer lists this note; F-316 narrowed to its XMP part; F-841 stays open; drain row closed; one stale punch-list pointer corrected; campaign file marked released; register hygiene CLEAN
step 3g: cover, metadata, request.json, both changelogs, Revision History, index, two dashboards, roster row, detail, ledger, freshness row, descriptor and announcement all say 1.0.3; page count 16 throughout
step Phase 4: audit-current-version.py GREEN, 797 pages read, 4 version statements, 0 wrong or missing
step 5a: the two trust pages with the corrected compiler name go in a commit of their own before this one
overlay "Augments Phase 1 — VERIFY: add the example-corpus identity gate": identity 4 of 4 GREEN, then ZIP currency 6 of 6 GREEN
overlay "Augments Phase 1 — VERIFY: the in-doc Revision History agreement gate": read from the PDF, cover 1.0.3 and top row 1.0.3
overlay "Augments Phase 1 — VERIFY: the PDF metadata gate (MANDATORY, every release)": 7 fields verified with --prior 1.0.2 --require-rights
overlay "Augments Phase 1 — VERIFY: the all-caps line-break search must use `-layout`": 0 hits, and 0 in the prior PDF
overlay "Augments Phase 5 — the example ZIP is NOT gitignored in this repo": ZIP staged by explicit path and seen in the staged list
overlay "Augments Phase 3 — advance `last_published_tag` to the tag THIS release creates": set; fleet loop shows only this note, until its tag exists, and two unreleased manuals
overlay "Augments Phase 5 — a manual release's push publishes unreleased KB content (F-476)": GREEN, no KB content past v1.27.2
overlay "Augments Phase 0 — release cadence: which vehicle carries a fix": one patch bump, 1.0.2 to 1.0.3, carries every open correction for this note; both builds share it
