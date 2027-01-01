# Platform Feature Adoption — the per-document state table

**One table. Rows are documents, columns are platform features that each document
adopts at its own next release.** This is the master list: it answers "has this
document taken feature X yet," and it is what `prepare-manual` consults before
staging.

**Why this exists.** A shared-platform feature that needs per-document work cannot
be turned on set-wide — that would churn every published corpus to fix one. So
adoption is deliberately per document, at its next natural release, for any reason.
Until then the document is unchanged, never broken.

> **THE STANDING RULE (Stephen, 2026-09-10): every time we release a document, that
> document adopts everything still outstanding for it.** A release is the opportunity,
> and the opportunity is not declined. This replaces the earlier framing in which
> deferral was a judgement call made per release — it was that framing which let ⏳
> rows sit through about a dozen releases (**F-301**).
>
> A `⏳` in a row therefore means *"owed, and it will be taken at that document's next
> release"* — never *"pending a decision about whether to bother."* The only thing a
> release may not do is mark a feature `✅` it has not PROVEN on the returned PDF:
> adoption is wired **and** audited, so a document mid-release sits at `🔧` and
> `release-manual` Phase 3e flips it once the artifact says so.
>
> Where adoption is genuinely blocked by something outside the release (a prerequisite
> another document owns, a conflict needing a ruling), the block is named in the
> footnote with what would unblock it — a blocker is a fact, not a deferral.

**Why it is ONE table.** Adoption used to live in three places — a per-feature file,
prose in the punch list, and the roster's coarse `Platform` column. The per-feature
file recorded the rule correctly and was then passed over about a dozen times
(**F-301**), because nothing consulted it at the moment of release. State lives here;
each feature's *mechanism* stays in its own document, linked below.

**Legend:** ✅ adopted · 🔧 adopting/proving · ⏳ owed at next release · — n/a

---

## The table

| Document | Type | Metadata single-source | Rights metadata | Cross-ref filter | Generated example headers | Silicon notes ²⁸ |
|---|---|:--:|:--:|:--:|:--:|:--:|
| **Getting Started** | manual | **✅** ²¹ | **✅** ²¹ | **✅** ²¹ | **✅** ¹⁰ | — |
| **I/O & Smart Pins** | manual | **✅** ²³ | **✅** ²³ | **✅** ²³ | **✅** ²³ | **✅** ³³ |
| **Assembly Reference** | manual | **✅** ⁹ ¹⁶ ²⁴ | **✅** ⁹ | **✅** ⁹ | — | **✅** ³⁴ |
| **DeSilva Tutorial** | manual | **✅** ²² | **✅** ²² | **✅** ²² | **✅** ¹⁰ | **✅** ³² |
| **Debug Window** | manual | **✅** ²⁹ | **✅** ²⁹ | **✅** ²⁹ | **✅** ¹⁰ | **✅** ²⁹ |
| **Streamer Guide** | manual | **✅** ⁷ | **✅** ⁸ | ✅ | — | **✅** ³⁰ |
| **Architect's Guide** | manual | **✅** ²⁶ | **✅** ²⁶ | **✅** ²⁶ | — | — |
| **Interpreters & Emulators (XBYTE)** | manual | **✅** ³¹ | **✅** ³¹ | **✅** ³¹ | ✅ | **✅** ³¹ |
| **P2 Errata** | manual | **✅** ²⁵ | **✅** ²⁵ | **✅** ²⁵ | **✅** ²⁵ | — |
| P2 Diagnostics Handbook *(prototype)* | guide | ✅ | ✅ | ✅ | ✅ | — |
| **Single-Step Debugger** | manual | **✅** | **✅** ¹³ | **✅** ¹⁴ | — | — |
| **PNut-Term-TS User Guide** | guide | **✅** | **✅** ¹² | **✅** ⁶ | — | — |
| **P2AN001** | app-note | **✅** ¹⁷ | **✅** ¹⁷ | **✅** ¹⁷ | **✅** ¹⁸ | — |
| **P2AN002** | app-note | **✅** ¹⁹ | **✅** ¹⁹ | **✅** ¹⁹ | **✅** ¹⁹ | — |
| **P2AN004** | app-note | **✅** ²⁰ | **✅** ²⁰ | **✅** ²⁰ | **✅** ²⁰ | — |
| **P2AN007** | app-note | **✅** ²⁷ | **✅** ²⁷ | **✅** ²⁷ | **✅** ²⁷ | — |
| **P2AN006** | app-note | **✅** ²⁹ | **✅** ²⁹ | **✅** ²⁹ | **✅** ²⁹ | — |
| **P2AN003** | app-note | **✅** ³⁵ | **✅** ³⁵ | **✅** ³⁵ | **✅** ³⁵ | — |
| **P2AN005** | app-note | **✅** ³⁷ | **✅** ³⁷ | **✅** ³⁷ | **✅** ³⁷ | — |
| Layout Torture Test | instrument | — | — | — | — | — |
| **AI Privacy Guide** | guide | **✅** ³⁶ | **✅** ³⁶ | **✅** ³⁶ | — | — |

¹ Wired in `request.json` with the correct filter ordering and shipped in released
PDFs, **but no visual audit is recorded** — the pilot row was left mid-flight. Close
the audit at its next release rather than assuming it passed.
² Its template declares **no `\title` and no `\author` at all**, and cover vs
`request.json` disagree on **both** title and subtitle. Needs the conflict resolved
(the cover wins) before it can convert.
³ Resolved at v1.1.1: the cover and the PDF properties both read *"P2 Interpreters &
Emulators Guide"* from `request.json` (see ³¹).
⁴ All seven share `p2kb-appnote-reference.latex`, which hardcodes
`\title{P2 Application Note}`. Converting the shared template converts all seven at
once — `request.json` `metadata.title` already equals each cover title.
⁶ **ADOPTED AND AUDITED 2026-08-23 — verified on the returned PDF, 27 of 27.**
`p2kb-platform-crossref` now sits between `figures` and `tables` in `request.json`, the ordering
the three adopted manuals share; it MUST precede `tables`, which flattens each cell to a string
and would leave table-borne refs dead. The filter itself was already in the manual store
(hash match), so only `request.json` staged.

**Full accounting of all 47 `Chapter N` occurrences in the generated `.tex`: 19 are chapter
headings (never self-linked, by design), 27 are linked, 1 is a LaTeX comment.** The artifact
itself carries 201 `/Link` annotations and 250 `/GoTo` actions, so the links exist in the PDF
and not merely in the markup. **Zero mis-fires** — every reference is a self-reference, and the
one external pointer (*The P2 Architect's Guide, **Part 3***) says "Part", which the filter
does not match.

**The first pass linked only 26 of 27, and the miss is worth carrying forward as a hazard for
every adopting manual.** The source had wrapped a reference across a line:

```
...configures 8N1 exclusively (Chapter
7), and 300 baud is...
```

Pandoc renders that as `Str "(Chapter"` · **SoftBreak** · `Str "7),"`, and the filter matches
`Chapter` + *Space* + number — a SoftBreak is not a Space, so the reference is invisible to it.
**Not a filter bug: a source line-wrap artifact, and a SILENT one** — nothing in the build
reports a reference that failed to link. Fixed by reflowing the paragraph; the second render
then read 27 of 27.

Swept all four adopted manuals for the same pattern afterwards: **zero** elsewhere, so this was
a one-off rather than a fleet condition.

> **✅ PLATFORM FIX APPROVED AND LANDED 2026-08-23** (Stephen's call). The filter now accepts a
> **Space OR a SoftBreak** between the keyword and its number, so a reference that straddles a
> line break in the author's source links like any other.
>
> **Proven by a before/after round-trip on the interactive daemon, read off the ARTIFACT** — a
> purpose-built 4-page document carrying eight cases: three ordinary-space controls, three
> line-wrapped cases, and **two negative controls** (`Chapter 99` plain, `Chapter 98` wrapped)
> targeting headings that do not exist.
>
> | Run | Filter | Body links on the case page | Wrapped cases | Negative controls |
> |---|---|:--:|---|---|
> | `crossref-softbreak-v1` | before | **3** | all three DEAD | correctly plain |
> | `crossref-softbreak-v2` | after | **6** | all three link, correct targets | **still correctly plain** |
>
> The negative controls are the load-bearing half: the SoftBreak branch still honours the
> target-must-exist rule, so the fix did not turn the filter into something that links anything
> that looks like a reference. Compile log clean on all five serious signatures. **Visually
> confirmed on the rendered page: no visual change at all** — a wrapped reference sets as
> ordinary inline prose, because pandoc's LaTeX writer emits a newline for SoftBreak and TeX
> reads that as a space, which is exactly what the emitted Space produces.
>
> **Re-swept the WHOLE corpus at landing, not just the adopted four: ZERO wrapped-reference
> sites in any manual or app note.** So this is a **pure no-op today** and carries **no
> re-render debt for anyone** — it is preventive, protecting future authoring rather than fixing
> present output. **Adoption stays per manual, at each one's next release** (Stephen, 2026-08-23);
> no document is re-rendered on account of this change.

*Prior state, for the record:* deferred at the v1.0.0 prepare (2026-08-19) because the audit
would have gated a release scoped not to wait. That reason expired once this build needed a
Forge round-trip for two recaptured figures. **That deferral was recorded as Stephen's call and
should not have been** — the reasoning was sound, the attribution was not his.
⁵ **App notes owe a PREREQUISITE before this column can move: fence captions.**
`sync-manual-examples.py` and `verify-example-corpus-identity.py` both pair a corpus file to
its printed listing by ```` ```{.spin2 caption="<name>.spin2"} ````, and **no app-note master
carries a single caption** — so identity reads RED (every file an orphan) and header adoption
cannot even be attempted. **At each app note's next adjustment or update, add the captions to
its printed fences.** Measured 2026-08-22: **31 of the 32 files are already byte-identical to
a printed fence**, so this is annotation only — no code moves, and it flips that note's
identity gate to GREEN. Per-note counts and the full rationale: `PUNCH-LIST.md` -> "App-note
example corpora have never been gated at all".

Two cautions for whoever does it. **Do not run `build-example-library.py` on an app note
before its captions exist** — dry-run against P2AN003 found ZERO of its six examples and would
have written an empty library over a good corpus; use `--repack` until then. And
`P2AN006/examples-library/isp_stack_check.spin2` is a shipped **utility object** carrying its
own hand-written header, not an example — it is why P2AN006 reads 4+1 rather than 5. **The
convention landed 2026-10-12 (P2AN006 v1.0.2):** a `## Not examples` section in
`examples-library/PURPOSES.md` names such files. `sync-manual-examples.py` skips them (no header,
printed as `SKIP`) and `verify-example-corpus-identity.py` neither compares them nor counts them
as orphans. Negative control: drop the declaration and the utility reads `ORPHAN-LIB` again.


¹⁵ **Adopted 2026-09-10 in the v1.18.0 wave, under the standing rule** — six documents took
every feature they still owed, because they were being released. Wiring done and gated; each
mark flips `🔧` → `✅` only when `release-manual` Phase 3e reads it off that document's returned
PDF.

What was wired: **cross-ref** added to `lua_filters` **before** `p2kb-platform-tables` in five
`request.json` (tables flattens each cell to a string, so a filter after it cannot see a
table-borne reference); I/O & Smart Pins already had it and owed only the audit footnote 1 left
open. **Rights + metadata single-source** needed the part `request.json` alone does not do — all
four templates (`getting-started`, `iosp`, `desilva`, and the shared `appnote`) bound **zero**
`\Doc*` macros, the same shape that shipped Assembly v3.1.6 with Title, Subject and Author
EMPTY; each now binds all seven, copying Streamer's proven block. Covers stopped hardcoding
version and date and read `\DocVersion` / `\DocDate`, which is what makes single-sourcing real:
this same wave had already found **two covers stuck on August** while their metadata said
September.

Copyright was sourced from **each document's own licence page**, never copied between them —
DeSilva carries a year RANGE (*2025-2026*) where the others carry 2026, and the metadata gate
compares the declared rights against that page. Five `metadata.version` values lost a leading
`v`, which the gate would never have found on page 1 (it prints *"Version 1.0.4"*).

**DeSilva's footnote-2 blocker was resolved rather than carried:** its `request.json` said
*"Discovering P2 Assembly"* / *"Build, Experiment, and Master the Propeller 2"* while its cover
said *"P2 Assembly Programming"* / *"A Human-Centered Approach to Parallel Processing"*. The
cover wins — confirmed on the **shipped v3.0.6 PDF's own page 1** and the public deliverables
index, where the `request.json` title appears nowhere a reader has ever seen.

The four app notes not in this wave keep `⏳`: the shared template is converted and ready for
them, but no release has rendered or audited them, and a row does not go green on a template.

¹⁰ **Getting Started + DeSilva — generated example headers adopted 2026-08-22, and this is the
one feature whose proof is NOT a rendered PDF.** `--adopt` writes only the `.spin2` files; it
never touches `opus-master`, and the identity gate compares the **body** once a file carries a
generated header. So the header exists solely in the archive a reader downloads, the printed
listing is unchanged, and **no re-render was needed or performed** — which is exactly why these
two could go first while their manuals stay unreleased.

Verified on the shipped artifacts instead: corpus identity GREEN (4/4 and 3/3, body-compared),
all 7 files compile clean on pnut-ts, the `.spin2` ASCII gate passes, and both `-src.zip`
archives were repacked and re-verified byte-identical to their corpora with the fleet still at
12/12 current.

**A defect caught before it spread.** The header's `Manual.....` line is derived from the
CHANGELOG H1, and the regex only matched `<Title> - Changelog`. This fleet writes three shapes —
`P2 Debug Window Manual: Change Log` (colon, two words) and `Changelog: Getting Started with the
Propeller 2` (title last) also occur — so Getting Started, Debug Window and IOSP silently fell
back to the **slug**. The first sync wrote `Manual..... p2-getting-started-guide` into files a
reader opens. Fixed in `sync-manual-examples.py` to match all three, re-synced, and XBYTE
regression-checked unchanged. Had it gone unnoticed, the slug would have shipped in 49 more
headers at the Debug Window / IOSP adoption.

¹¹ **I/O & Smart Pins — headers adopted in source 2026-08-22, ZIP DELIBERATELY NOT REPUBLISHED.**
Unlike the other three, IOSP's ASCII fixes changed the example BODIES (`µs`->`us`, `°`->` deg`,
`→`->`->`, `Ω`->`ohm` in comments), so the printed listings in `opus-master` changed with them.
The **shipped v1.0.9 PDF still prints the old characters.** Republishing the archive now would
hand a reader a file that disagrees with the book it came from, which is the one promise the
corpus makes. So `p2-io-and-smart-pins-user-guide-src.zip` is knowingly left stale and
`verify-published-zip-currency.py` reads **RED for this document by design** until IOSP renders.

At that render, in order: re-run `sync-manual-examples.py --check` (the header carries the
released version, so it needs a re-sync once the version bumps), then repack the ZIP, then
confirm currency GREEN. Everything else is done and gated: identity 15/15 body-compared, ASCII
clean, 15/15 compile.

Contrast Debug Window, adopted the same day and flipped to ✅: its 34 ASCII violations were all
in `figure-generators/` and `audit/verification-tests/` — internal tooling, never printed and
never shipped — so its example bodies never moved and its archive still matches the shipped
v1.1.3 PDF exactly.

¹² **PNut-Term-TS — rights were HALF-WIRED; FIXED 2026-08-22, before any render.** Found while
re-opening the guide for its visual pass. Its template `p2kb-pnut-term-ts.latex` bound **five** of
the seven `\Doc*` macros — Title, Subtitle, Version, Date, Author (`:23-27`) — and **neither
`\DocCopyright` nor `\DocLicense`**. `request.json` declared no `copyright`/`license` either.

That combination is exactly **F-319**: the platform's rights guard does not fire for a document
whose rights macros sit at their `\providecommand{}` defaults, so `pdfkeywords` is emitted anyway
and comes out as the literal `"; licensed under "` — which is what Assembly's first v3.1.7 render
produced. **This guide is F-319's first live victim, not merely a candidate.**

BOTH halves were fixed (the two-part rule, and here it was 5-of-7 rather than 0-of-7, which is
harder to spot):
1. added `\renewcommand{\DocCopyright}{$copyright$}` and `\renewcommand{\DocLicense}{$license$}`
   to the template beside the other five — now 7/7;
2. added to `request.json` metadata, sourced from **this guide's own** licence page
   (`opus-master/front-matter.md:102`) — it is the ONE document in the set that is **Iron Sheep
   ALONE**, no Parallax:
   `"copyright": "Copyright 2026 Iron Sheep Productions, LLC"`, `"license": "CC BY-SA 4.0"`.

**Verified before the render, not after:** `audit-pdf-metadata.py`'s own `norm_rights()` was run
over the declared string and the copyright page's `Copyright © 2026 Iron Sheep Productions, LLC.`
— both normalise to `copyright 2026 iron sheep productions, llc`, so check 6 (metadata rights
AGREE with the document's own copyright page) will pass. The artifact check still has to happen on
the returned PDF; this only rules out a mismatch that would have been guaranteed to fail.

**This does NOT close F-319.** The shared guard in `p2kb-platform-foundation.sty:332-350` is still
broken for every document that has not wired these two macros — the `⏳` rows in the Rights column
above. Adopting the guide out of the victim pool also removes it as a possible **negative control**
for F-319; the Layout Torture Test is the remaining candidate.

> **Superseded 2026-09-11 — F-319 is now CLOSED.** The Layout Torture Test ran as the negative
> control and **failed the 2026-09-10 fix**, exposing the real cause: the guard sat outside any
> `\makeatletter` region, so `@` was catcode 12 and `\@empty` meant `\@` + the letters `empty`.
> The completed fix (`\makeatletter` wrapper **plus** the `\edef`) is proven on returned PDFs in
> all four branches — unadopted emits no Keywords, and the two single-value branches, unreachable
> until now, each emit correctly. The `⏳` Rights rows above are no longer broken-on-render.

**All three features hold on v1.0.2, 2026-12-31** (21:30 build, 46pp; cover "December 2026", "Version 1.0.2"):
`audit-pdf-metadata.py --prior 1.0.1 --require-rights` is CLEAN, the rights name Iron Sheep Productions alone, and the
log has no unresolved reference. The external pointer in ⁶ now reads "Part IV", which the filter does not match either.

From here on `audit-pdf-metadata.py --require-rights` gates this guide's rights on every render.

⁷ **Streamer Guide, verified on the returned v1.1.0 PDF 2026-08-21 — not on staging, not on a clean compile log.** Page 1 reads the four expected lines exactly (title · subtitle · `August 2026` · `Version 1.1.0`), so the `\Doc*` macros resolved and the blank-cover failure mode did not fire. The info dictionary carries Title, Subject and Author, where v1.0.9 carried **none of the three**. `Subject` reads *"Comprehensive Reference for Propeller 2 Streamer Hardware"* — the intended change, since `request.json` and the cover had disagreed and the recorded rule is that the cover wins. Zero occurrences of `1.0.9` or `June 2026` across all 91 pages. Re-confirmed on the 2026-08-22 build that added rights (footnote 8): identical page and word counts, and **zero pages whose text differs** — the metadata change moved nothing.


⁹ **Assembly Reference — declared 2026-08-22 for v3.1.7, NOT yet proven.** All three land in one
`request.json` edit: `p2kb-platform-crossref` added second in `lua_filters` (the Streamer's adopted
ordering), and `copyright` + `license` added to `metadata`. The copyright string is sourced from
**this document's own** licence page — *Copyright 2025-2026 Iron Sheep Productions, LLC and Parallax
Inc.* — a year RANGE, unlike the Streamer's single 2026; the gate's check 6 compares metadata rights
against that page, so the range is what has to be declared. `version` also changed form, from
`"v3.1.6"` to `"3.1.7"`: the gate substring-matches the declared version against page 1's rendered
text, which prints *"Version 3.1.7"*, and a leading `v` would never be found there.
**Negative control run 2026-08-22** against the *released v3.1.6* PDF with the new `request.json`:
the gate reported `title-empty`, `subject-empty`, `author-empty`, `cover-version-missing`,
`stale-version`, `rights-declared-not-emitted` and `rights-missing` — it reads the artifact, not the
declaration, and it is armed.

**✅ PROVEN on the returned v3.1.7 PDF, 2026-08-22 (505pp).** `audit-pdf-metadata.py --prior 3.1.6
--require-rights` reads **CLEAN**, all seven declared fields verified in the artifact: Title *"P2
Assembly Language Reference Manual"*, Subject *"Complete PASM2 Instruction Set Documentation"*,
Author, and Keywords *"Copyright 2025-2026 Iron Sheep Productions, LLC and Parallax Inc.; licensed
under CC BY-SA 4.0"* — where v3.1.6 carried **none of the four**. Cover page 1 reads
`August 2026` / `Version 3.1.7`, and `3.1.6` appears **zero** times across all 505 pages.
Cross-ref filter live at **+87 internal links** (3142 → 3229).

**Adoption took TWO parts, and the first render proved it.** Declaring the keys in `request.json`
is only half: the manual's own `*-reference.latex` must bind pandoc variables to the platform
macros with seven `\renewcommand{\Doc*}` lines. Assembly's template instead hardcoded
`\title`/`\author`/`\date{December 2025}`, which are **inert** here because the foundation
populates the info dictionary from `\Doc*` and deliberately not from `\@title`/`\@author`. Render 1
came back with all four fields EMPTY and `Keywords` reading literally `"; licensed under "`.
**Any document adopting this must edit its template, not just its request.json.**

¹⁶ **Assembly Reference — ✅ under the AUGUST bar, re-opened 2026-09-10 because the bar moved.**
Footnote 9 is accurate about what it proved: the template binds all seven `\Doc*` macros and the
v3.1.7 info dictionary carried Title, Subject, Author and Keywords where v3.1.6 carried none. That
was the whole standard in August. The **September** wave raised it — *"covers stopped hardcoding
version and date and read `\DocVersion` / `\DocDate`, which is what makes single-sourcing real"* —
after finding two covers stuck on August while their metadata said September. Assembly was marked
✅ before that clause existed and was never re-swept against it, so it kept **two** version
locations: `metadata.version` **and** a literal `Version 3.1.8` on its own cover.

Nothing was rendering wrong — the two agreed at 3.1.8 — which is exactly why it survived a release.
A row that reads ✅ is not evidence; this was found by reading the covers of all 20 documents, not
the table. Assembly is the ONLY document in that state: Streamer, Single-Step Debugger and
PNut-Term-TS all read the macros already.

Converted 2026-09-10 in `opus-master/front-matter.md` (two lines; title and subtitle stay literal
on the cover by convention, as they do on every converted document). Costs no template deploy —
Assembly's `p2kb-pasm2-reference.latex` has bound `\DocVersion`/`\DocDate` since August and is
already in the manual store. Flips back to ✅ when `release-manual` Phase 3e reads
`September 2026` / `Version 3.1.8` off the returned v3.1.8 PDF.

¹⁷ **P2AN001 — all three PROVEN on the returned v1.0.5 PDF, 2026-09-10 23:37, and split out of the
shared app-note row because the three documents now diverge.** P2AN002 and P2AN004 are staged but
unrendered, and a row may not carry a ✅ its artifact has not earned.

**Metadata single-source + rights.** `audit-pdf-metadata.py` CLEAN, all seven declared fields
round-tripped: cover page 1 reads `September 2026` / `Version 1.0.5`, the info dictionary carries
Title, Subject and Author where v1.0.4 carried **none of the three**, and `Keywords` reads
*"Copyright 2026 Iron Sheep Productions, LLC and Parallax Inc.; licensed under CC BY-SA 4.0"*
where v1.0.4 carried no machine-readable rights at all.

**The first render is why this footnote exists.** At 23:02 the same document came back with the
cover reading `Version` and nothing after it, the date gone, and all four identity fields EMPTY —
because the Forge still held the OLD shared `p2kb-appnote-reference.latex`. The wave staged that
template ONCE, with P2AN002, and this note was built third. Footnote 9's rule proved itself again,
with a new edge: **adoption takes two parts, and the second part must physically reach the manual
store before any document that depends on it renders.** Staging a shared file with one manual
assumes the build order is followed; it is not a guarantee. Written up as Trap 3 in the
`prepare-manual` project overlay.

**Cross-ref filter — adopted, audited, and a correct NO-OP here; the negative half is the whole
result.** `p2kb-platform-crossref` sits between `figures` and `tables` in `request.json`. Measured
on the artifact: **4 link annotations, all URI** (two to the Parallax forum thread, two to the CC
licence) and **zero internal GOTO** — identical to the v1.0.4 render. All **4** prose `Chapter N`
occurrences name the *I/O & Smart Pins User Guide*, an external document, and the filter correctly
left **every one** plain. The note has no numbered chapters of its own — it is organised by Recipe
— so there is nothing here for the filter to link, and a link would have been a defect. Adoption
verified as behaving correctly, not as producing a number.

**Generated example headers stay ⏳, and the blocker is footnote 5's prerequisite: fence captions.**
This release did NOT take them, and that is a miss against footnote 5's own directive (*"at each app
note's next adjustment or update, add the captions"*) — v1.0.5 was such an update. Recorded rather
than glossed: the captions are reader-visible (the code-coloring filter emits them into the rendered
listing, `p2kb-platform-code-coloring.lua:510`), so they cannot be added to an already-rendered PDF
and would cost this note a second render cycle. 31 of the 32 app-note corpus files are already
byte-identical to a printed fence, so the work is annotation only. **Decision owed:** take captions
on P2AN001/002/004 now at the cost of re-rendering, or at the app notes' next content touch.

¹⁸ **App-note fence captions + generated example headers — the prerequisite taken 2026-09-10, on
Stephen's call: *"we can't miss things, we have the roster so we don't."*** Footnote 5 recorded
this as blocked and said to take it *"at each app note's next adjustment or update"*; the v1.18.0
wave was such an update for P2AN001/002/004, so it was taken here rather than carried.

**Captions.** 12 fences across the three notes now carry `caption="<file>.spin2"`. Each was matched
to its corpus file by **byte-identity of the fence body**, never by name or position — every one of
the 12 corpus files matched exactly one fence, with zero orphans on either side. Result:
`verify-example-corpus-identity.py` **GREEN** on all three (3/3, 6/6, 3/3, zero mismatched, zero
orphan, zero duplicate captions), and the prepare gate runner moved from *8 passed · 1 known-gap*
to **9 passed · 0 known-gap**. The KNOWN gap that printed on every app-note prepare is closed.

**Generated headers.** Adopted via `sync-manual-examples.py --adopt` against a new
`examples-library/PURPOSES.md` per note (the tool refuses to invent a Purpose). Headers carry
`Version.... v1.0.5 (2026-09-10)` — derived from the CHANGELOG, which is a *second* identity source
beside `request.json`; the two were checked and agree across all eight wave documents. ZIPs
repacked; `verify-published-zip-currency.py` **GREEN** 4/4, 7/7, 4/4, with `PURPOSES.md` correctly
excluded from the shipped archive.

**Two defects in the generated header itself, found by reading the first one produced and fixed in
`sync-manual-examples.py`:**
1. `Manual..... P2AN001` — the slug, not the title. All seven app-note changelogs use a **fourth**
   H1 shape, `# P2AN00N Changelog: <Title>`, matching neither pattern, so `doc_meta` fell back to
   the directory name. This is the *same failure* the loop was widened for in August (when Getting
   Started, Debug Window and IOSP silently fell back to their slugs) — the widening just did not
   reach far enough. An optional prefix before the keyword closes it. Verified across **all 17**
   documents: every title now derives correctly and none of the previously-working shapes moved.
2. `Appears in.  -- The Base Build` — a leading separator, because `where` was built as
   `chapter + " -- " + heading` and app notes have no `# Chapter N` headings at all. Now joins only
   the parts that exist.

**P2AN001 ✅ — PROVEN ON THE RETURNED PDF, 2026-09-11 00:00 (render 3).** The header half was
already proven off the repacked ZIP; the caption half is now proven on the page. All three captions
read in the artifact — `adc-single-pin-base.spin2` p7, `adc-three-pin.spin2` p11,
`adc-filter-cascade.spin2` p14 — and pages 7 and 14 were rendered and inspected: a small grey
right-aligned filename closing each listing inside its Spin2Block, code alignment and margins
unchanged. Still **20pp**, gates 8 PASS, cover and all seven metadata fields unmoved.

**The word-count delta was accounted rather than accepted**, and it is the reason to record this
at all: 6805 → 6803 looked like a *loss* while three captions had been added. A token-multiset
comparison against render 2 resolved it exactly — **+3 gained** (the captions), **−5 lost**, and
those five are one complete `continued from previous page` banner that a re-flowed listing no
longer needs. **Zero prose or code tokens moved in either direction.** A page-count check would
have read 20 = 20 and said nothing; the multiset is what proves no content left.

**P2AN002 · P2AN004 stay 🔧** — wired identically and staged, but neither has rendered. Each flips
on its own returned PDF.

**P2AN003 / P2AN005 / P2AN006 / P2AN007 kept ⏳ ⁵ deliberately** (all adopted since) — they were not in this wave, and
captioning them now would put their opus-master ahead of their published PDFs. They take it at
their own next update, exactly as footnote 5 directs.

¹⁹ **P2AN002 — all four PROVEN on the returned v1.0.4 PDF, 2026-09-11 00:01**, and split out for the
same reason P2AN001 was: the row's documents diverged. P2AN004 is staged and unrendered. Held on
v1.0.5 (cover "November 2026", "Version 1.0.5"; metadata gate, rights and example corpus green) and on
v1.0.6 (cover "December 2026", "Version 1.0.6"; the same gates green, all six captions read on the pages).

Unlike P2AN001, this note needed only ONE render. It carried the fixed app-note template, the
corrected `foundation.sty` and the fence captions in a single bundle, because P2AN001 paid for all
three first. That is what the wave order was supposed to buy and, on the second document, did.

**Metadata single-source + rights.** `audit-pdf-metadata.py` CLEAN, all seven declared fields
round-tripped: cover `September 2026` / `Version 1.0.4`, Title *"CORDIC for Real Work"*, Subject
*"Application Note P2AN002 - Hardware Math on the P2"*, Author, and Keywords carrying the full
rights string. v1.0.3 carried none of the four.

**Cross-ref filter - wired, and correctly silent.** Same result as P2AN001 and for the same
structural reason: the note is organised by Recipe, not by numbered chapter, so it holds no
self-reference for the filter to link. Verified rather than assumed.

**Captions + generated headers.** All six captions read on the artifact - pages 5, 5, 6, 7, 8, 10 -
and page 5 was rendered and inspected: two listings, each closing with its filename in small grey
right-aligned monospace inside its Spin2Block. `verify-example-corpus-identity.py` 6/6 GREEN,
`verify-published-zip-currency.py` 7/7 GREEN, headers reading `v1.0.4 (2026-09-10)`.

**Max overfull 0.62pt**, three orders of magnitude below the 20pt open-the-page threshold, and the
same box on both xelatex passes rather than two distinct ones.

²⁰ **P2AN004 — all four PROVEN on the returned v1.0.3 PDF, 2026-09-11 02:45**, completing the
app-note trio in the v1.18.0 wave. P2AN003/005/006/007 stay ⏳ ⁵ until their own updates. Held on
v1.0.4 (cover "November 2026", "Version 1.0.4"; metadata gate, rights and example corpus green) and on
v1.0.5, 2026-12-31 (cover "December 2026", "Version 1.0.5"; the same gates green, all three captions read on pp6, 9 and 13).

**Metadata single-source + rights.** `audit-pdf-metadata.py` CLEAN, all seven declared fields
round-tripped: cover `September 2026` / `Version 1.0.3`, Title, Subject, Author and Keywords
carrying rights, where v1.0.2 carried none of the four.

**Cross-ref filter — wired, correctly silent**, the same structural reason as P2AN001 and P2AN002:
the note is organised by Recipe, so it holds no self-reference to link.

**Captions + generated headers.** All three captions read on the artifact (pages 5, 7, 10);
corpus identity 3/3 GREEN, published-ZIP currency 4/4 GREEN.

**What this row cost, and why it earns a footnote rather than a tick.** Certification failed TWICE.
The margin gate found two prose spans crossing the right edge — and the PUBLISHED v1.0.2 measures
the same two spans at the same magnitudes, so they shipped in August and nothing looked. The first
repair then made one WORSE, 43.4pt → 65.3pt: replacing `%10001 (P_HIGH_TICKS), …` with a bare comma
list removed the short `%NNNNN ` tokens that had been TeX's breakpoints BETWEEN the long atoms.

Only measurement settled it. Against the page's own IBMPlexSans 10.9pt and the list item's 440.7pt
measure, no single atom forces an overfull — `P_HIGH_TICKS` 78.8pt, `P_COUNTER_TICKS` 105.5pt,
`P_COUNTER_PERIODS` 122.4pt, `P_QUADRATURE` 89.7pt, each 18-28% of the measure. The four together
are ~396pt of unbreakable text in a 440pt line, so every candidate break scores worse than running
over. **The defect was the CHAIN, not a long word** — and two passes of reasoning about it produced
a regression before one measurement produced the fix. Carry that: for a margin overflow, measure the
atoms against the measure before rewriting anything.

²¹ **Getting Started — all three PROVEN on the returned v1.0.4 PDF, 2026-09-11 03:01**, the first
MANUAL in the v1.18.0 wave to complete its row (the four before it were app notes and the Streamer
guide, which was already green).

**Metadata single-source + rights.** `audit-pdf-metadata.py` CLEAN, all seven declared fields
round-tripped: Title *"Getting Started with the Propeller 2"*, Subject, Author, and Keywords
carrying the full rights string, where v1.0.3 carried none of the four. Cover reads `September 2026`
/ `Version 1.0.4 — Community Review Edition` from `\DocDate` and `\DocVersion`.

**Cross-ref filter — MEASURED, and this one actually links.** Unlike the app notes, this guide is
organised in numbered chapters, so it has real self-references: the source carries 22 `Chapter N`
occurrences, three of which are the chapter headings themselves, leaving **19 reachable prose
references**. The generated `.tex` carries **19 hyperlinks**, and the artifact grew from
**64 `/Link` · 96 `/GoTo` to 84 · 116 — exactly +20**. Every reachable reference links.

**The instrument mattered, so record it.** PyMuPDF's `page.get_links()` reported **zero** internal
links on this PDF, before and after, which would have been read as "the filter did nothing" and
either blocked the flip or produced a false no-op verdict. The links are plainly there: `qpdf --qdf
--object-streams=disable` then counting `/Link` and `/GoTo` shows them, and that is the method the
earlier rows in this table used. **Use the qpdf count for link evidence; do not trust get_links()
here.**

**Two renders.** The first carried a cover defect this very conversion introduced —
`Version \DocVersion — …` set as *"1.0.4— …"*, because a TeX control sequence eats the space that
terminates it. See the `macro-eats-space` gate added to `audit-tex-artifacts.py` the same day; every
document still to convert will meet that hazard at the same line.

²² **DeSilva Tutorial — all three PROVEN on the returned v3.0.7 PDF, 2026-09-11 03:44.**
Footnote 2's blocker (its template declared no `\title`/`\author`, and cover vs `request.json`
disagreed on both title and subtitle) was resolved in the v1.18.0 wave, the cover winning; the
artifact now confirms it.

**Metadata single-source + rights.** `audit-pdf-metadata.py` CLEAN, all seven declared fields
round-tripped: Title *"P2 Assembly Programming"*, Subject *"A Human-Centered Approach to Parallel
Processing"* — both matching the cover, which is what footnote 2 required — and Keywords carrying
the **2025-2026 year RANGE** sourced from this manual's own licence page, not the 2026 the rest of
the set uses.

**Re-proven on v3.0.8, 2026-09-22.** All four columns hold on the returned PDF: the cover reads
`Version 3.0.8` from `\DocVersion` with nothing bumped but `request.json`, the seven metadata
fields and the 2025-2026 rights range round-trip again, and `validate-manual-release.py --phase
release` returned GREEN on **8 of 8** — this manual's set includes `zip-currency`, which Assembly's
does not, because it ships an example source ZIP. Worth recording for the next release: the
`pdf-margin-overflow` gate turned this release RED on its first render, at +54.2pt on p44, for an
overflow that existed in no source artifact — the source gates read fenced code and this was an
inline span. The gate reading the artifact is the only reason it was caught.

**Cross-ref filter — measured.** The generated `.tex` carries **28 `\hyperlink`** calls, every one
to a real chapter or appendix slug, and the artifact went **469 → 494 link annotations**. Recorded
honestly: there is a consistent offset of 3 between `.tex` calls and PDF annotations, present in the
previous render too, so it is structural rather than introduced here. I did not run it to ground, so
this is a measurement, not a one-to-one accounting.

**Three renders, and the two extra ones were for defects v3.0.6 had already shipped** — see the
roster PUBLISH line. Both are now gated: the margin overflow taught that a chain of long atoms, not
any single one, is what forces an overfull; and `LUT[S]` printing as `LUTS` produced the
`implicit-reference-link` check in `audit-tex-artifacts.py`.

²³ **I/O & Smart Pins — all four PROVEN on the returned v1.0.10 PDF, 2026-09-11 04:22.** This
also closes footnote 1, which had left the cross-ref column marked "wired but no visual audit
recorded — close it at its next release." Closed here, on the artifact.

**Metadata single-source + rights.** All seven declared fields round-tripped — and this document
is why `norm()` in `audit-pdf-metadata.py` now strips LaTeX escapes. Its first render shipped
`Title: "P2 I/O  Smart Pins User Guide"`: `request.json` reaches
`\renewcommand{\DocTitle}{$title$}` **verbatim**, so the bare `&` was an alignment tab and hyperref
swallowed it. The cover was always right; only the machine-readable field was mangled, which is
the F-300 class exactly. Escaping it in `request.json` is what fixes the PDF, and the gate had to
learn to compare the title rather than the escaping or the fix would have traded one false verdict
for another. **XBYTE will meet this** — "P2 Interpreters & Emulators Guide" — when it converts.

**Generated example headers** ✅, corpus identity 15/15 and published-ZIP currency 16/16 GREEN.

**This release is where F-423 was fixed and verified**, which is the part worth carrying forward.
`p2kb-platform-tables.lua` reserved a CONSTANT 0.93 of `\linewidth` for column bodies while
tabularray's colsep scales with the column count — an error of a computable size, 27.2pt at six
columns and 37.2pt at seven, reproduced to within half a point on three sites across two
documents. Appendix D's 7-column *All Output Modes at a Glance* was the one place it SHOWED,
crossing the right margin on four cells by 20.3-24.1pt; v1.0.9 measures the same four identically,
so it had been shipping. **Measured on this artifact: that page's maximum right edge went from
564.1pt to 540.2pt against a 540.0pt text block** — a 0.2pt justification rounding where there had
been 24.1pt of overhang. The table also reads better: *Clock generation*, *Voltage reference* and
*Audio, precision* no longer wrap.

**Every other document's tables change at their next render**, not before. Published PDFs are
untouched as published. Expect some tables that fit at `\small` under the old 0.93 to drop a tier,
because they genuinely did not fit.

²⁴ **Assembly Reference — metadata single-source CLOSED on the returned v3.1.8 PDF, 2026-09-11
08:27**, completing what footnote 16 re-opened. Its cover had kept literal `September 2026` /
`Version 3.1.8` strings because it earned its ✅ in August, under a bar that did not yet require
the cover to read `\DocDate` / `\DocVersion`. Converted 2026-09-11 and now proven: the artifact's
cover reads both from the macros, and all seven declared fields round-trip with the 2025-2026
rights range this manual takes from its own licence page. **Re-proven on v3.1.10, 2026-09-22**:
the cover reads `Version 3.1.10` with nothing bumped but `request.json`, and
`validate-manual-release.py --phase release` returned GREEN on 7 of 7 — `pdf-metadata`,
`pdf-margin-overflow`, `license-block`, `review-scaffolding`, `tex-artifacts`,
`render-overfulls` and `gate-arming`. The *Generated example headers* column stays `—`: this
manual ships no example source ZIP, so the feature has no surface here — a genuine
not-applicable, not a deferral.

**With this row closed, every document released in the v1.18.0 wave carries every feature
applicable to it.**

**This is also the 505-page confirmation F-423 needed.** Assembly is the first full-size document
rendered after the table-width fix landed; its tables re-flowed, the page count moved 505 → 506,
and `render-overfulls` and `pdf-margin-overflow` are both clean. A platform change that behaves on
a 20-page app note proves much less than one that behaves here.

**And it is where the `implicit-reference-link` gate learned its limits.** Added hours earlier
matching one- OR two-character targets, it blocked this release with **15 false positives** — every
one correct markup, because `\hyperlink{pa}{PA}`, `{pb}{PB}` and `{or}{OR}` are the PA and PB
registers and the OR instruction, each with its own page. "A real anchor is a slug" is simply false
for a manual whose subject has two-character names. Narrowed to single-character targets, it then
found a genuine defect on the same document: SKIP's operation line printed *"where Dn = 1"* because
pandoc matched a heading slugged `n`, linked the bracketed operand and swallowed the brackets — on
the page about per-bit behaviour. **A gate's first real corpus is what calibrates it**; this one
cost a 24-minute render to learn that.

¹³ **Single-Step Debugger — rights wired and VERIFIED ON THE ARTIFACT 2026-09-09.** Its template
`p2kb-ssdbg.latex` bound `\DocTitle`/`\DocVersion`/`\DocDate` and **not** `\DocCopyright`/`\DocLicense`
— the same half-wired shape found on PNut-Term-TS (¹²), and invisible from `request.json` alone
because the platform's `\providecommand` defaults them to empty and the build stays clean. Both
`\renewcommand`s added to the template and both values added to `request.json`
(**ISP + Parallax**, unlike PNut-Term-TS which is ISP alone). Confirmed by reading the returned
PDF's metadata, not by the declaration: `Keywords` = *"Copyright 2026 Iron Sheep Productions, LLC
and Parallax Inc.; licensed under CC BY-SA 4.0"*.

**Re-proven on v1.0.1, 2026-09-22.** The same `Keywords` string round-tripped, and the metadata
single-source held under the lightest possible test: the *only* edit to this release's directive
was `version` `1.0` → `1.0.1`, and the cover moved with it — nothing in the markdown names a
version. Gates 7 of 7. The *Generated example headers* column stays `—`: this manual ships no
example source ZIP, so the feature has no surface here.

¹⁴ **Single-Step Debugger — cross-ref filter adopted and AUDITED ON THE RENDER 2026-09-09.**
The audit *is* the adoption, so it was measured rather than assumed, before/after on the same
document: **NAMED internal links 127 → 147, +20** — and the source carries **exactly 20 reachable
prose `Chapter N` references** (32 occurrences, less 10 chapter headings, less 2 inside a raw-LaTeX
block), so every reachable one links. **0 links unresolved** (each resolves to a real page; a link
to nowhere is worse than no link) and **47 → 47 pages**, so nothing re-flowed.
**The negative half was checked too:** all 50 remaining `Chapter N` occurrences are chapter
headings and running heads — every one ends `N:` — and the filter correctly left every one of them
plain. **Known structural limit, not a defect:** the two references inside the Chapter 3 landmark
table do NOT link, because that table is a hand-authored `` ```{=latex} `` block and pandoc passes
raw LaTeX through untouched — no Lua filter can see inside it. Anything needing a live
cross-reference must live in markdown, not in a raw block.

⁸ **Rights metadata (F-316) — proven on the returned v1.1.0 PDF 2026-08-22.** The PDF's `Keywords` now reads *"Copyright 2026 Iron Sheep Productions, LLC and Parallax Inc.; licensed under CC BY-SA 4.0"*, where every published PDF in the set previously carried **no** machine-readable rights at all. Fed per document from its own `request.json` — never a platform constant, because 17 documents are ISP + Parallax and `pnut-term-ts-user-guide` is ISP alone. Gated from here on by `audit-pdf-metadata.py --require-rights`, which verifies each declared value ROUND-TRIPPED into the artifact rather than merely that something rights-shaped is present. XMP `dc:rights` is not yet emitted (needs `hyperxmp`; unconfirmed in the Forge's TeX Live) — `Keywords` is the carrier today.

³⁴ **Assembly Reference — silicon notes proven on the released v3.1.11 PDF, 2026-10-05** (20:05 build,
522pp, prior 509). **The first silicon-note index in the set.** 22 chips across GETCT, GETXACC (×2),
DEBUG_TIMESTAMP, RDFAST, SETQ/SETQ2, the six hub reads and writes, ALTD, AUGD and AUGS; Appendix J's
`## Silicon Notes` (`::: silicon-note-index`) renders 22 lines in document order, each "topic — chapter;
section — page N", with 44 link annotations on the page. `audit-pdf-silicon-notes.py` CLEAN: every entry's
page carries its chip and section, 22 entries = 22 notes in the source. That gate was built at this release
after the 05:19 build sent the WMLONG entry a page early (fixed in `content.sty`, 19:43 line).
`p2kb-platform-silicon-notes` sits before tables in `request.json`.

³⁵ **P2AN003 — all four proven on the released v1.0.3 PDF, 2026-11-06** (22:02 build, 20pp, prior 19). **Metadata single-source + rights:** `audit-pdf-metadata.py --require-rights` CLEAN; Title, Subject, Author and Keywords read from the artifact; cover "November 2026", "Version 1.0.3". **Cross-ref filter:** wired, and correctly silent: the note holds no self-reference to link (0 hyperlinks in the `.tex`), as for P2AN001/002/004. **Captions + generated headers:** all five captions read on pp6, 8, 10, 11 and 14, with p6 rendered and inspected; corpus identity GREEN and ZIP currency 6/6. Held on v1.0.4, 2026-12-31 (cover "December 2026", "Version 1.0.4"; the same gates green, all five captions read on pp7, 9, 11, 13 and 16).

³⁷ **P2AN005 — all four proven on the released v1.0.3 PDF, 2026-12-31** (13:32 build, 14pp, prior 12). **Metadata single-source + rights:** Title, Subject, Author and Keywords read from the artifact and agree with `request.json`; cover "December 2026", "Version 1.0.3"; the one `--prior 1.0.2` hit is the Revision History row. **Cross-ref filter:** wired, and correctly silent: the note has no numbered sections to link (0 internal links in the PDF). **Captions + generated headers:** all four captions read on pp5, 7, 9 and 11, with p9 inspected; corpus identity GREEN and ZIP currency 5/5.

³⁶ **AI Privacy Guide — three proven on the released v2.0.0 PDF, 2026-12-30** (13:23 build, 12pp). **Metadata single-source + rights:** Title, Subject, Author and Keywords read from the artifact and agree with `request.json`; cover "December 2026", "Version 2.0.0". `audit-pdf-metadata.py --prior 1.0` reports three lines naming version 1.0, all intended: the Revision History row and the *If You Used Version 1.0* section. **Cross-ref filter:** wired, and correctly silent: the guide has no chapters or numbered sections to link (0 cross-reference links in the `.tex`). No example library, so no generated headers.

³³ **I/O & Smart Pins — silicon notes proven on the released v1.0.11 PDF, 2026-10-05** (03:03 build, 397pp
= prior). Two chips (DAC-mode ADC feedback: OUT runs the ADC only with TT bit 0 set) render inline on p161
(§10.6) and p284 (§18.4), rendered and read; two notes, so no index. `p2kb-platform-silicon-notes` sits
before tables in `request.json`.

³² **DeSilva Tutorial — silicon notes proven on the released v3.0.9 PDF, 2026-10-05** (20:36 build, 171pp,
prior 168). One chip (the 64-bit `GETCT` in an idle cog group, Chapter 12) renders inline on p117, rendered
and read; one note, so no index (`pdf-silicon-notes` CLEAN). `p2kb-platform-silicon-notes` sits before
tables in `request.json`.

³¹ **XBYTE Guide — all four proven on the released v1.1.1 PDF, 2026-10-05** (02:41 build, 115pp, prior
114). **Metadata single-source + rights:** page 1 reads "October 2026", "Version 1.1.1" from `\DocDate`/
`\DocVersion`; the PDF carries Title "P2 Interpreters & Emulators Guide", Subject (the cover subtitle),
Author and Keywords "Copyright 2026 Iron Sheep Productions, LLC and Parallax Inc.; licensed under CC BY-SA
4.0" — all four were empty in v1.1.0 (pymupdf metadata of the tagged PDF). **Cross-ref filter:** 322 → 765
internal links; `.tex` sweep clean (no unresolved refs). **Silicon notes:** one chip (no-wait `RDFAST`,
§5.1) renders on p31; one note, so no index; the filter sits before tables in `request.json`. All four hold on
v1.1.3 (cover "December 2026", "Version 1.1.3"; metadata, rights and silicon-note gates green; the chip is on p31).

³⁰ **Streamer Guide — silicon notes proven on the released v1.1.3 PDF, 2026-10-04** (23:42 build, 91pp = prior).
Two `GETXACC` chips (E4 and E5) render inline on p43 (§10.6) and p75 (§17.1), rendered and read; two notes,
so no index. `p2kb-platform-silicon-notes` sits before tables in `request.json`.

²⁹ **Debug Window — all four proven on the released v1.1.4 PDF, 2026-10-04** (22:47 build, 169pp, prior
168). **Metadata single-source + rights:** the cover reads `\DocTitle`/`\DocSubtitle`/`\DocDate`/
`\DocVersion` (page 1: "October 2026", "Version 1.1.4"); the PDF carries Title, Subject (the cover's
subtitle, which won over the never-printed long form in `request.json`), Author and Keywords (copyright +
CC BY-SA 4.0); `pdf-metadata` gate PASS. **Cross-ref filter:** wired before tables; the source already
writes its 113 references as explicit `[Chapter N](#ch-N)` links, which the filter leaves alone, so internal
links went 600 → 601 (the one added PLOT paragraph's page); no mislink seen on the pages read. **Silicon
notes:** the ch14 `DEBUG_TIMESTAMP` chip renders on p136 (rendered and read); one note, so no index.

²⁹ **P2AN006 — all four proven on the released v1.0.2 PDF, 2026-10-12** (23:09 build, 14pp; prior 13).
Held on v1.0.3, 2026-12-31 (15:46 build, 16pp; cover "December 2026", "Version 1.0.3"; the same gates green,
all four captions read on pp7, 9, 11 and 12; ZIP currency 6/6).
- **Metadata single-source + rights:** the cover reads `\DocDate` / `\DocVersion` (page 1: "October
  2026", "Version 1.0.2"). `audit-pdf-metadata.py --require-rights --request` verified Title, Subject,
  Author, Keywords (copyright + licence) and page 1's date and version: CLEAN. With `--prior 1.0.1`
  it flags only the Revision History's own "v1.0.1 (August 2026)" line, which is history, as with
  P2AN007 (²⁷).
- **Cross-ref filter:** loaded (named in the compile log), and correctly silent: the source holds 0
  `Chapter N` / `Appendix X` references to link.
- **Captions + generated headers:** the four captions print under their listings (pp 7–10, text
  located). Corpus identity 4/4. The ZIP was repacked from the headed corpus: currency 6/6 GREEN.

Wired 2026-10-12 for v1.0.2 (the F-575 release) under the standing rule, and split out of the shared
app-note row. Following P2AN007's pattern:
- **Metadata single-source:** the cover reads `\DocDate` / `\DocVersion`, and `request.json`
  `metadata.version` is now the bare `1.0.2`.
- **Rights:** `copyright` + `license` are in `request.json` metadata.
- **Cross-ref filter:** `p2kb-platform-crossref` sits before `p2kb-platform-tables`.
- **Generated headers:** the four recipe fences are captioned; `PURPOSES.md` is written;
  `sync --check` is GREEN; corpus identity is 4/4, gated for real (no longer the app-note KNOWN gap);
  the utility object is declared not an example.

The prepare runner clears all 12 gates. Each feature flips to ✅ only after it is proven on the
returned PDF.

²⁸ **Silicon notes — column added 2026-10-04** (Stephen, choosing it over a coloured box: errata
"important and yet can't be distracting"). Seeded from detected state: a document owes the feature
once its source carries a silicon erratum at a point of use, and today only Debug Window does (ch14,
`DEBUG_TIMESTAMP`; 🔧 until its next PDF proves it). **Writing a document's first silicon note flips its
cell from — to ⏳**, and the owed work is the tag in the source plus `p2kb-platform-silicon-notes` in
`request.json` before the tables filter. The `::: silicon-note-index` appendix is part of the same
adoption only where the document carries three or more notes.

²⁷ **P2AN007 — all four proven on the released v1.0.2 PDF, 2026-10-04** (18:32 build, 16pp = prior), and
held on v1.0.3 and v1.0.4 (cover "November 2026", "Version 1.0.4"; metadata gate and example corpus green).
Held on v1.0.5, 2026-12-31 (13:46 build, 19pp; cover "December 2026", "Version 1.0.5"; the same gates green,
six captions under their listings, ZIP currency 7/7).
**Metadata single-source + rights:** the cover reads `\DocDate` / `\DocVersion` (page 1: "October 2026",
"Version 1.0.2"); `audit-pdf-metadata.py --require-rights --request` verified all seven declared fields —
Title, Subject, Author, Keywords (copyright + licence), page-1 date and version — CLEAN; v1.0.1 carried
none of the four PDF properties. (Run with `--prior 1.0.1` the gate flags the note's own revision-history
line "v1.0.1 (August 2026) — license restored …", which is history, not a stale identity string; the
release runner does not pass `--prior`.) **Cross-ref filter:** wired in `request.json` before
`p2kb-platform-tables`; correctly silent — the source holds no `Chapter N` / `Appendix X` reference to
link (0 matches), as for P2AN001/002/004. **Captions + generated headers:** six captions print under
their listings (e.g. `latest-wins-mailbox.spin2`, page 7, rendered and read); corpus identity 6/6;
published ZIP repacked from the headed corpus, currency 7/7 GREEN.

²⁶ **Architect's Guide — all three proven on the released v1.1.0 PDF, 2026-09-28** (16:51 build, 60pp).
**Metadata single-source:** the cover reads `\DocTitle`, `\DocDate`, `\DocVersion` from the template's
`request.json` bindings (`p2kb-architect-reference.latex:40–50`); `audit-pdf-metadata.py --require-rights
--request` verified Title, Subject and Author and page 1's date and version against `request.json`.
**Rights:** the same run verified Keywords carries both the copyright and the licence — CLEAN.
**Cross-ref filter:** `p2kb-platform-crossref` is in `request.json`; on the artifact every textual chapter
reference in the body is a working link to the right page — all 10 (Chapter 5→p19, 6→p26, 7→p31 ×4,
10→p41, 11→p43 ×2, 13→p49), plus the Appendix A/B references (→p53/p56). The row had read ⏳ since the
table was built; this release adopted all three rather than carry them.

²⁵ **P2 Errata — stood up 2026-09-25 («#357»), all four owed at its first release.** The workspace
was cloned from XBYTE, which has adopted none of the three metadata/rights/cross-ref features, so it
starts with XBYTE's hardcoded cover (title, subtitle, version, date typed in `front-matter.md` and
repeated in `request.json` metadata). v0.1.0 is a **community-review draft, not a release**, so the
standing rule's trigger has not fired. Owed at the first release: `\DocVersion`/`\DocDate` cover
binding, rights metadata, `p2kb-platform-crossref` in `request.json` (the chapters already use
`[Chapter 4](#ch-e4)`-style links), and generated example headers for the examples archive (not
yet built; its reader copies of the rigs are part of the same release).

**2026-09-26 (v0.2.0, Stephen: "let's please fix the PDF meta data now"):** **metadata single-source
+ rights WIRED** — the template binds `\DocTitle`/`\DocSubtitle`/`\DocVersion`/`\DocDate`/
`\DocAuthor`/`\DocCopyright`/`\DocLicense` from `request.json` (which gained `copyright` and
`license`), and the cover reads all four identity lines from `\Doc*`. Proven on the daemon render
`p2-errata-meta-v2`: `audit-pdf-metadata.py --require-rights` CLEAN, all seven declared fields
round-tripped (Title, Subject, Author, Keywords = copyright + CC BY-SA 4.0; date and version on
page 1). **PROVEN on the returned manual-store PDF, 2026-09-26 22:20** (outbound v0.2.0 build):
`audit-pdf-metadata.py --require-rights` CLEAN — Title *P2 Errata*, the subtitle as Subject, Author,
and Keywords *"Copyright 2026 Iron Sheep Productions, LLC and Parallax Inc.; licensed under CC BY-SA
4.0"*; the cover reads title, subtitle, `September 2026` and `Version 0.2.0` from `\Doc*`; every
page's text identical to the daemon proof render. **Generated
example headers ✅** — the examples archive exists (`examples-library/`, 12 programs, whole-program
archive mode), `sync-manual-examples.py --check` GREEN, the published zip byte-identical.
**Cross-ref 🔧** (2026-09-26, Stephen: "fix the cross reference filter now while doc is being
reviewed") — `p2kb-platform-crossref` taught *Erratum EN* → the `# Erratum EN:` heading (additive:
no other manual writes "Erratum E<n>"), wired into `request.json` ahead of the tables filter.
Daemon render `p2-errata-xref-v1`: **18 links = 18 prose references** in the assembled manual
(E4 7, E5 9, E3 1, E7 1; the CHANGELOG's mention is not in the PDF), margins CLEAN. **PROVEN on
the returned manual-store PDF, 2026-09-26 22:46**: the same 18 `\hyperlink{ch-eN}` targets, release
gates 8/8. **The row is complete** — all four features adopted at v0.2.0, ahead of the release.

---

## The features

### Metadata single-source — `\DocTitle` / `\DocSubtitle` / `\DocVersion` / `\DocDate` / `\DocAuthor`

**Mechanism:** `platform/templates/p2kb-platform-foundation.sty` (§ DOCUMENT METADATA).
**Finding:** F-300. **Proven:** interactive daemon, 2026-08-19, four round-trips.

Every identity string lives once, in the document's `request.json` metadata, and
reaches **both** the PDF info dictionary and the cover page from there. The macros
carry the **value**; the cover keeps its own **presentation** — which is how
PNut-Term-TS prints *"Version 0.9.0 — Tool Developer Review Draft"* from a stored
value of `0.9.0`.

**To adopt a document:**
1. In its `.latex` template, after `\usepackage{p2kb-platform-foundation}`, add the
   five `\renewcommand`s from the pandoc variables, then `\title{\DocTitle}`,
   `\author{\DocAuthor}`, `\date{\DocDate}`. **`\renewcommand`, not `\newcommand`** —
   the foundation has already `\providecommand`'d them.
2. In `opus-master/front-matter.md`, replace the cover's literal title / subtitle /
   date / version / publisher line with the macros. Keep any surrounding wording
   ("Version", a qualifier) in the cover.
3. Normalize `request.json` `metadata.version` to the **bare number** — the cover
   supplies the word "Version". **Escape LaTeX specials in every metadata value**
   (`"P2 Interpreters \\& Emulators Guide"`): the Forge passes metadata as pandoc
   `--variable`, inserted raw, so a bare `&` aborts xelatex at `\DocTitle` (XBYTE
   v1.1.1's first build, 2026-10-04). The prepare gate `request-metadata-latex`
   checks it.
4. Round-trip and **read the rendered PDF**: cover unchanged, and
   `pymupdf.open(pdf).metadata` carries title / author / subject.

**Two traps, both hit on the first conversion.** Removing a hand-placed `\\` from a
subtitle lets it re-break badly — constrain the measure (`minipage`) rather than
re-hardcoding the text. And a `minipage` sets its own first baseline, which silently
ate 9.5pt of the title-to-subtitle gap; measure the gap before and after rather than
eyeballing it.

An unconverted document is **safe**: the foundation `\providecommand`s all five
macros empty, so it writes exactly what it wrote before.

### Cross-reference filter — `p2kb-platform-crossref.lua`

**Mechanism + the mandatory filter ordering:** `CROSSREF-FILTER-ADOPTION.md`.
**Leak:** F-301.

Auto-links in-prose "Chapter N" / "Appendix X" / "§N.N" to their anchors. Adoption is
two steps and the second is not optional: add the filter to `request.json`
`lua_filters` **before `p2kb-platform-tables`**, then **visually audit** the rendered
PDF — every auto-link points where it should and nothing was wrongly linked.

### Generated example headers — `sync-manual-examples.py`

**Mechanism:** `PUNCH-LIST.md` (the example-header section).

Each example's header is generated from what the repo already knows, including where
in the manual the block sits. A document is adopted once its corpus files carry
generated headers (`--adopt` on first run).

### Silicon notes — `p2kb-platform-silicon-notes.lua`

**Mechanism:** the filter's header comment; macros in `p2kb-platform-content.sty`
(§ SILICON NOTE). **Fixture:** `platform/tests/silicon-notes-test.md`.

A silicon erratum is stated once, in the manual's own voice, at the point of use, as a plain
sentence led by a small graphite **Rev C** chip: no box, no erratum number, no pointer to an
unpublished source. Authoring: `[Rev C]{.silicon-note topic="few words naming the rule"}`
replaces "On Rev C silicon,". A manual with three or more notes adds an appendix (its own
heading and intro sentence) holding an empty `::: silicon-note-index` div, which the filter
fills with one pointer per note (topic → chapter; section → page). The appendix never
restates a rule.

**To adopt a document:** write the tag(s); add `p2kb-platform-silicon-notes` to
`request.json` `lua_filters` **before `p2kb-platform-tables`**; render and read each tagged
page, and the index if any. The escape pass protects the `]{.class …}` attribute block, so
a `topic` must not contain inline code.

---

## How this table is kept honest

- **`prepare-manual` reads it.** Every prepare, for the document being prepared, the
  skill surfaces each ⏳ in that document's row as work owed **this** release. That is
  the enforcement — a table nobody consults at the decision point is what produced
  F-301 and, in a different costume, «#250».
- **A new document gets a row when it enters the roster**, with every existing
  feature marked ⏳ or — .
- **A new feature gets a column when it lands**, seeded from *detected* state, not
  from what a document claims.
- **A column retires when it is ✅ or — everywhere**: drop it here and prune the
  matching `PLATFORM` line from the Freshness Ledger.
- **The roster's `Platform` column stays coarse** — "on the shared stack, yes/no" —
  and points here for per-feature state.
