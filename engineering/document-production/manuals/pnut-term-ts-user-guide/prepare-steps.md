# Preparation record: PNut-Term-TS User Guide v1.0.2

For the approved test render `pnut-term-ts-user-guide-look-v11`, 2026-12-31. The build that comes back is compared with it.

build: 45923f9063f6e98e17a6dd4015f3f113
read: SKILL.md dd729b5b84671f5235e6298780f6e02c
read: project-overlay.md 089435220a8c65b99c4310a5dff32d51
read: changelog-voicing.md f169e40954c955203e643367be95e476
read: changelog-style-guide.md 7c44796278245875b705adcfe0a46354
read: page-fault-standard.md d3381835e82bf30d719d849e0f58e74b
pages viewed: 46 of 46
figures viewed enlarged: 10 of 10
changelog lines checked: 23 of 23

step 1: named by Stephen; last of the 18 documents in the update
step 2: request.json has one document, version 1.0.2, December 2026; multi-file, assembled by assemble-manual.sh
step 3: assembled from front-matter.md and pnut-term-ts-body.md
step 4: whole text read by two readers (read-through.md). All 46 pages of render v8 viewed by the first reader and all 46
  of v9, one to a picture, by a fresh reader who was not told what had been fixed. Every page that changed after that was
  viewed: 12 in v9, 12 in v10, page 9 in v11. Page-fault check CLEAN on v11. Compile log read: no error, no missing
  glyph, widest overfull 3.00pt (framed screenshots). The .tex was compared from render to render; only intended lines differ
step 5: version set in request.json alone, which the cover reads; no platform feature outstanding
changelog: audit-changelog READY, no finding; the line on the Contents pages confirmed on the render
released edition: 47 pages to 46, 63 headings to 63, 3.4% of the released words gone, each long passage explained by CHANGES.md
metadata: audit-pdf-metadata.py CLEAN with the prior version and rights required

overlay "third version location": does not apply, the guide prints no Revision History
overlay "example corpus": does not apply, the guide ships no programs
overlay "font glyphs": gate PASS in the prepare runner
overlay "comment overflow": no code line over 76 columns
overlay "debug() directive": no directive line was changed
overlay "outbound re-listed": done after staging
