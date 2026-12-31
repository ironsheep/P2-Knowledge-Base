# Release steps: P2AN003 v1.0.4

The certificate for the build of 2026-12-31 13:43. `audit-release-steps.py` reads it.

build: 78df0bd6e42f014e5fe22bae3bf87aa9
read: SKILL.md 861f174a47d2480814ccecb5e133acd2
read: project-overlay.md 7eb84695d96265a10945cbaddef2ea6f
read: changelog-voicing.md f169e40954c955203e643367be95e476
read: changelog-style-guide.md 7c44796278245875b705adcfe0a46354
sheets viewed: 33 of 33
changelog lines checked: 18 of 18
source changes matched: 23 of 23
step Phase 0: P2AN003 v1.0.4, one PDF, prior tag p2an003-v1.0.3, packet P2AN003/ in the campaign folder; Stephen named it on 2026-12-31
step 1a: runner 14 passed, 3 RED as expected (zip-currency, descriptor-baseline, release-steps); log 310 of 310 lines read, 9 warnings judged: 6 option, column or font notices and 2 underfull boxes with no visible effect, 1 for small capitals missing on the cover line, which prints in normal capitals as in v1.0.3; no overfull box
step 1b: 2 LOOK lines explained, both the Revision History's short form (CHANGES.md row 21); 1396 source runs checked, 0 not found; 8 listings and 2 tables in source and PDF, no figures; .tex 1440 of 1440 lines read
step 1c: word diff of both master files read whole; 23 of 23 CHANGES.md rows found on their pages; other changes trace to the read-through record; 20 to 21 pages, 12.8% of released words gone, headings 20 to 20, style unchanged
step 1d: 21 of 21 pages viewed at full size and beside v1.0.3; page-fault gate clean; page 13 starts Recipe 5's listing with two code lines at its foot, judged acceptable and recorded in read-through.md; pages 7 and 12 end with some white space
step 1e: metadata gate has one hit, the 1.0.3 row of the printed Revision History, which is right; rights present
step 1f: Revision History top row 1.0.4 equals the cover, and rows 1.0.0 to 1.0.3 all have tags; the YAML companion still describes the v1.0.3 programs in two lines (F-837), held by Stephen until every document is released
step 2a: audit-changelog first NOT READY, 4 changes without a line and 5 lines inexact or too long; fixed; the audit against the pages then found the opening line and the $FF00 line inexact, both corrected; then READY, both text checks empty, 18 lines found on the pages, 23 rows matched (1, 7, 20 and 21 left out: version stamp, minor precision, page layout, house form)
step 2b: heading v1.0.4 (2026-12-27), the date the page prints; index says 1.0.4 and December 2026, as the cover does
step 2c: master changelog copied to DOCs/p2an003-changelog.md, byte for byte
step 2d: headers verified 5 of 5; 5 of 5 programs compile with and without -d, and the known-answer listing with -d; corpus identity 5 of 5; library README read, two terms and one link corrected; ZIP rebuilt, 6 of 6 files identical
step 2e: index version and month changed; description reread, "16-bit audio-quality", "effective 16 bits" and "runs on a bare P2 board" corrected; ZIP linked in index and announcement
step 3a: PUBLISH line 2026-12-31 13:43 added, the v1.0.3 line removed, freshness row current; no PLATFORM line dropped, since three app notes and PNut-Term-TS are still to be rebuilt
step 3b: roster row 1.0.4, detail entry written, descriptor tag p2an003-v1.0.4 with 2026-12-31 and 21pp
step 3c: document dashboard row 1.0.4 and 21 pages; heads board newest P2AN003 v1.0.4, 4 more approved; no old version left
step 3d: announcement row v1.0.3 -> v1.0.4, both from tags; description corrected; the other 15 rows agree with their latest tags
step 3e: all four features already adopted; footnote 35 records that they hold on v1.0.4
step 3f: F-814 closed and archived after reading pages 12 and 13; F-280, F-317, F-301 and F-300 no longer list this note; no punch list of its own and nothing open in the shared one; campaign file marked released; register hygiene CLEAN
step 3g: cover, metadata, request.json, both changelogs, Revision History, index, two dashboards, roster row, detail, ledger, freshness row, descriptor and announcement all say 1.0.4; page count 21 throughout
step Phase 4: every remaining 1.0.3 is history, another document's version, or F-837's own text; app-notes/README.md lists 1.0.0 or 1.0.1 for four notes, named in the report
step 5a: no shared tool, filter or guide is changed for this release
overlay "Augments Phase 1 — VERIFY: add the example-corpus identity gate": identity 5 of 5 GREEN, then ZIP currency 6 of 6 GREEN
overlay "Augments Phase 1 — VERIFY: the in-doc Revision History agreement gate": read from the PDF, cover 1.0.4 and top row 1.0.4
overlay "Augments Phase 1 — VERIFY: the PDF metadata gate (MANDATORY, every release)": 7 fields verified with --prior 1.0.3 --require-rights
overlay "Augments Phase 1 — VERIFY: the all-caps line-break search must use `-layout`": 0 hits in layout mode, 0 in the prior PDF; the gate's own fixed control, Assembly v3.1.11, covers the search
overlay "Augments Phase 5 — the example ZIP is NOT gitignored in this repo": ZIP staged by explicit path and seen in the staged list
overlay "Augments Phase 3 — advance `last_published_tag` to the tag THIS release creates": set; fleet loop shows only this note, until its tag exists, and two unreleased manuals
overlay "Augments Phase 5 — a manual release's push publishes unreleased KB content (F-476)": GREEN, no KB content past v1.27.2
overlay "Augments Phase 0 — release cadence: which vehicle carries a fix": one patch bump, 1.0.3 to 1.0.4, carries every open correction for this note
