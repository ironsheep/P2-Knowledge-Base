# Release steps: P2 Interpreters & Emulators Guide v1.1.3, second build

The certificate for the build of 2026-12-31 14:25. `audit-release-steps.py` reads it.

build: a5199e175cd94cf6130536c443f65e51
read: SKILL.md 861f174a47d2480814ccecb5e133acd2
read: project-overlay.md 7eb84695d96265a10945cbaddef2ea6f
read: changelog-voicing.md f169e40954c955203e643367be95e476
read: changelog-style-guide.md 7c44796278245875b705adcfe0a46354
sheets viewed: 145 of 145
changelog lines checked: 38 of 38
source changes matched: 26 of 26
step Phase 0: v1.1.3, one PDF, compared with p2-xbyte-programming-guide-v1.1.2, packet p2-xbyte-programming-guide/ in the campaign folder; a re-release under the same version on Stephen's word of 2026-12-31, so the v1.1.3 tag moves
step 1a: runner 16 passed, 1 RED as expected (release-steps); log 402 of 402 lines read, 46 warnings judged: 4 hyperref, 1 column type defined twice, 9 table widths short by at most 0.41pt, 4 overfull boxes of at most 0.41pt, 28 underfull; nothing on the pages reads as wrong; pages 43 and 111 have one line each with slightly wide word spaces
step 1b: 20 LOOK lines explained by CHANGES.md rows 2, 8, 13, 17-19, 22 and 26; 6359 source runs checked, 2 not found, both `CALL #\pop_two` and both printed right on pages 27 and 77; 57 listings, 39 tables, 7 figures and 45 callouts in source, .tex and PDF alike; .tex 7152 of 7152 lines read
step 1c: word diff 879 of 879 lines read; 26 of 26 CHANGES.md rows accounted for on the pages (row 20 is withdrawn); 237 WORDING.md entries checked both ways, the 9 whose final text differs were changed again by the whole-document read; 116 to 118 pages, 10.1% of released words gone, 13 headings reworded, style unchanged; against the first v1.1.3 build 12 pages differ and no word does
step 1d: 118 of 118 pages viewed beside v1.1.2 and again at full size; the four repaired breaks hold (pages 55-56, 66-67, 78-79, 101); the white space at the foot of page 46 was judged and left, reason in read-through.md
step 1e: metadata gate CLEAN with --prior 1.1.2 --require-rights
step 1f: no printed Revision History and no YAML companion, so it does not apply
step 2a: audit-changelog READY; both guides read whole; both text checks empty; 38 lines found on their pages, 26 rows matched, 13 headings counted; left out as minor precision: the Z80 dropped from the easy guests in 7.6 and a few section pointers
step 2b: heading v1.1.3 (2026-12-31); index says 1.1.3 and December 2026, as the cover does
step 2c: master changelog copied to DOCs/p2-xbyte-programming-guide-changelog.md, byte for byte
step 2d: headers current 3 of 3; 3 of 3 programs compile with and without -d; corpus identity 3 of 3; README said "both examples" of three, corrected; ZIP rebuilt, 4 of 4 files identical
step 2e: index already at 1.1.3, December 2026; description reread and still true; ZIP linked in index and announcement
step 3a: PUBLISH line 2026-12-31 14:25 replaces the 13:39 and the v1.1.1 lines, freshness row updated; no PLATFORM line is ready to drop, five documents still have to be released
step 3b: roster row 1.1.3 stands, detail entry names the second build; descriptor tag p2-xbyte-programming-guide-v1.1.3, 2026-12-31, 118pp
step 3c: document dashboard row 1.1.3 and 118 pages; heads board keeps P2AN002 v1.0.6 as newest, since this is no new version; no 1.1.2 left in either
step 3d: announcement row v1.1.2 -> v1.1.3 stands, both from tags; description reread; the other 15 rows agree with their latest tags
step 3e: all four features already adopted; footnote 31 records that they hold on v1.1.3
step 3f: no register entry closes (F-846 is about the .yaml); no punch-list item is open for this guide alone; campaign file notes the second build; register hygiene CLEAN
step 3g: cover, metadata, request.json, both changelogs, index, two dashboards, roster row, detail, ledger, freshness row, descriptor and announcement all say 1.1.3; page count 118 throughout
step Phase 4: no current-state statement names 1.1.2; the one hit is the ledger line's own comparison
step 5a: shared tools and style files were committed in 615b2702 and 67a1fe01; no shared tool, filter or guide is changed since
overlay "Augments Phase 1 — VERIFY: add the example-corpus identity gate": identity 3 of 3 GREEN, then ZIP currency 4 of 4 GREEN
overlay "Augments Phase 1 — VERIFY: the in-doc Revision History agreement gate": the guide prints no Revision History
overlay "Augments Phase 1 — VERIFY: the PDF metadata gate (MANDATORY, every release)": CLEAN with --prior 1.1.2 --require-rights; title, subject, author and rights read from the PDF
overlay "Augments Phase 1 — VERIFY: the all-caps line-break search must use `-layout`": 1 hit in layout mode, "XBYTE-specific", a real hyphen with a recorded verdict; 1 in the prior PDF
overlay "Augments Phase 5 — the example ZIP is NOT gitignored in this repo": ZIP staged by explicit path and seen in the staged list
overlay "Augments Phase 3 — advance `last_published_tag` to the tag THIS release creates": set; fleet loop shows only the two unreleased manuals
overlay "Augments Phase 5 — a manual release's push publishes unreleased KB content (F-476)": GREEN, no KB content past v1.27.2
overlay "Augments Phase 0 — release cadence: which vehicle carries a fix": one patch bump, 1.1.2 to 1.1.3, carries every open correction for this guide
