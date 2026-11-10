# Document Production — Punch List archive, 2026-11-10

Swept from `engineering/document-production/PUNCH-LIST.md` at the contract-gaps sprint closeout
(pre-sweep commit 1475e74f). Five items whose headings read RESOLVED, copied verbatim. This file is
a record: it is never re-edited; a reopened item returns to the live list as a new item citing it.

---

## `sync-manual-examples.py`: a file's own Purpose line silently overrides its `PURPOSES.md` entry — RESOLVED 2026-10-01

**Resolution (same day, «#368»).** `PURPOSES.md` now wins when it has an entry
(`purposes.get(f.name) or existing_purpose(header)`; docstring says so), so a `PURPOSES.md` edit
takes effect on the next sync and `--check` reports a header that disagrees. Measured first across
every manual and app note with a `PURPOSES.md`: one drift only — the **XBYTE guide's**
`xbyte-growing-vm.spin2` header read "x shared ALU body, … x branch, and x cog" (a bad `a`→`x`
replacement) where `PURPOSES.md` had the right text. Re-synced: fixed in the repo. **The published
XBYTE ZIP still carries the bad header until XBYTE's next release** (its `zip-currency` gate will
say so). Every other corpus `--check` is unchanged (deSilva's three RED headers predate this and
clear at its next prepare, «#352»). The README/Appendix A tables that repeat each Purpose by hand
are still hand-synced — generating them from `PURPOSES.md` is a separate improvement, not done.

The original finding:

Found 2026-10-01 («#368», P2 Errata). `existing_purpose(header) or purposes.get(f.name)`
(`engineering/tools/sync-manual-examples.py`:503) takes the Purpose already in a file's header
first, so once a header exists, editing that file's `PURPOSES.md` line changes nothing — and the
`--check` gate still passes, since header and file agree. Yet the examples-library READMEs and
`PURPOSES.md` itself say Purpose is "kept in `PURPOSES.md`". Seen when the E7 spacing test's
`PURPOSES.md` line was corrected and its header kept the old text; worked around by deleting the
header's Purpose lines so the tool fell back to `PURPOSES.md`. Decide which is the source of truth
(make `PURPOSES.md` win when it has an entry, or say in the READMEs that the header wins), then
add a check that the two agree. Cross-manual: every manual with a `PURPOSES.md` is exposed.

## Shipped example `.spin2` files conflict with the Spin2 authoring gate — RESOLVED 2026-08-18

**Resolved by generating the header rather than exempting the file** (Stephen's call). The
collision was real: guide §4.2/§4.2.1 require a file header and licence footer on every
`.spin2`, and each example must also be byte-identical to the listing printed in its manual,
which ~20 lines of boilerplate cannot be. The way out was to stop hand-maintaining the half
that conflicts.

**The mechanism.** `engineering/tools/sync-manual-examples.py` generates each example's header
from what the repo already knows — manual, version, dates, and **where in the manual the block
sits, read back out of its enclosing heading**. The identity gate moves from *whole file* to
*file body*, so the reader promise is unchanged. `verify-example-corpus-identity.py` was
extended (not forked) to strip a generated wrapper before comparing; a file without one is
compared whole, exactly as before. `Purpose` is the only hand-authored field, kept in
`examples-library/PURPOSES.md`; the tool refuses to invent one.

Deriving the location is what settles the "isn't that hard to maintain?" worry: a chapter that
moves is absorbed by the next sync. This manual renumbered six chapters the same day, which is
precisely the case a typed citation gets wrong.

**Adoption is per-document, at each document's next release** — that is what keeps 12 published
corpora from being churned to fix one. Adopted so far: `p2-xbyte-programming-guide` (2026-08-18,
3 files). Streamer is next. Both gates are wired into `prepare-manual`'s overlay; un-adopted
documents print `INFO: ... has not adopted` and pass.

**Two things this surfaced,** both recorded below rather than folded in silently.

---

## IOSP joins two mutually exclusive smart-pin modes with `+` (two tables) — RESOLVED 2026-09-10

**Status:** ⏳ Open — found 2026-08-16 by «#220»'s class sweep, **deliberately not fixed** (IOSP is
out of the Sprint-2 release wave, and «#220» is scoped to the Streamer Guide).

Two IOSP tables read `P_PERIODS_HIGHS + P_PERIODS_TICKS`:
- `part-5-appendices/appendix-d-mode-comparison-charts.md:119` — *"Duty cycle | … | Both measurements needed"*
- `part-3-input-modes/chapter-15-period-frequency.md:19` — *"Duty cycle | … (or the time-window pair)"*

**Why it is a defect and not just loose typography.** These are two **mutually exclusive smart-pin
modes** in the `%SSSSS` field — `P_PERIODS_HIGHS` is `%10100`, `P_PERIODS_TICKS` is `%10011`
(`architecture/smart-pins/smart-pin-10100-*.yaml` / `-10011-*.yaml`). They cannot be combined at
all: `+` on them produces a third, wrong mode value. The cells *mean* "you need both measurements"
— run both, on two pins — and the surrounding words support that reading, but the `+` sits between
two mode constants in a table a reader scans for composable syntax.

**It is the same class as F-259**, whose rule now ships in the Streamer Guide §13.4 ("Combine
pin-mode constants with `|`, never `+`"): a reader taught that constants compose will read this as
composition. Here the honest fix is **not** `|` — these do not compose either. Use prose or "and"
so the cell stops looking like an expression.

**When worked:** re-check the whole IOSP mode-comparison appendix for the same shape, and confirm no
other manual pairs two mode constants with an operator. Ships with IOSP's next release; no bump is
owed for it alone.

> ✅ **RESOLVED 2026-09-10, shipping in IOSP v1.0.10** — exactly as this item said it would, bundled
> into the release the v1.18.0 content sweep was already preparing. Both cells now read
> *"`P_PERIODS_HIGHS` **and** `P_PERIODS_TICKS`, on two pins"* with the mutual exclusivity stated,
> so neither looks like an expression. Mode values re-verified live: `%10100` / `%10011` in
> `architecture/smart-pins/smart-pin-1010 0-*.yaml` and `-10011-*.yaml`.
>
> **The "confirm no other manual" half was run and it found one more hit — which turned out NOT to
> be a defect.** `p2-streamer-programming-guide/opus-master/streamer-body.md:1151` carries
> `mode := P_CHANNEL + P_OE`, but it sits inside an ```` ```antipattern ```` block, captioned
> *"Wrong — the carry lands in the next mode up"*. That is §13.4 **teaching** this exact rule with a
> correct/wrong pair, and `P_CHANNEL`/`P_OE`/`P_TT_01` really are one `$40` bit-field under three
> names. Fixing it would have deleted the lesson. Recorded here so the next sweep does not re-flag it.

---

## `fancyhdr` headheight is 12pt where the package needs 13.6pt (cross-manual, platform) — RESOLVED 2026-09-26

> **Verified 2026-09-26** (daemon runs `p2-errata-headheight-before` / `-after`, same markdown):
> 71 = 71 pages; every page's text identical; every body line at the identical position (all 71
> pages); the running head and its rule sit 1.6pt higher (rule y 36.0 → 34.4); the log's
> `\headheight is too small` warnings 208 → 0; overfull and margin gates unchanged. Every other
> manual takes the fixed `foundation.sty` on its next build (Platform Freshness Ledger line).

> **2026-09-26:** the carve-out's expiry ("the next deliberate `platform/` change") was reached by
> two filter changes that day (pagination: `Erratum EN`; tables: EEEE header) and missed at the
> time; caught in the P2 Errata compile-log audit (208 warnings). Fix: `headheight=14pt` on the
> platform `geometry` line. Verification: P2 Errata rendered before and after on the daemon, every
> page's text and position compared; result recorded here when it lands.

**Found 2026-09-21** during the Streamer Guide v1.1.2 prepare, by reading the compile log rather than
trusting its exit code. The v1.1.1 build's log carries the warning **267 times** — once per page that
sets a header:

```
Package fancyhdr Warning: \headheight is too small (12.0pt):
(fancyhdr)                Make it at least 13.59999pt, for example:
(fancyhdr)                \setlength{\headheight}{13.59999pt}.
(fancyhdr)                You might also make \topmargin smaller to compensate:
(fancyhdr)                \addtolength{\topmargin}{-1.59999pt}.
```

The build succeeds and the PDF renders, so this has been shipping quietly. It was on **no punch list**
— the first thing to establish is whether it is cosmetic (fancyhdr reserving less box than it draws
into, usually invisible) or whether a header is actually clipping on some page. Read a rendered page,
do not reason about it from the log.

**Why it was NOT fixed inside the v1.1.2 content release.** The fix is one line in a **shared**
platform `.sty`, and it moves page geometry (`\headheight` up, `\topmargin` compensated down) for
**every manual at once**. Changing shared geometry unverified, in the middle of a content-correctness
release, is the shape of change that damages a working thing. It needs its own render and its own
before/after page comparison.

**Expiry (this is a carve-out, not a deferral):** the next deliberate `platform/` change, or the next
platform-verification render, whichever comes first. At that point: raise `\headheight`, compensate
`\topmargin`, render one manual, compare page count and header placement before/after, then re-stage
the platform to the manual store (which will re-hash and re-deploy it to every manual on their next
build).

---

## Pending platform decision — teach the cross-ref filter to treat `SoftBreak` as `Space` — RESOLVED 2026-08-23

> **✅ APPROVED (Stephen) AND LANDED 2026-08-23, same day it was surfaced.** The filter accepts a
> Space **or** a SoftBreak between the keyword and its number. **Proven by a before/after
> round-trip on the interactive daemon, measured on the artifact, not asserted:**
> `crossref-softbreak-v1` (before) linked **3 of 6** — every line-wrapped reference dead;
> `crossref-softbreak-v2` (after) linked **6 of 6**, each to the correct target, while **both
> negative controls** (`Chapter 99` plain, `Chapter 98` wrapped — headings that do not exist)
> **stayed plain text**. That second half is the one that matters: the new branch still honours
> the target-must-exist rule. Compile log clean; rendered page inspected and **visually
> unchanged**.
>
> **Whole-corpus re-sweep at landing: ZERO wrapped-reference sites in any manual or app note** —
> a pure no-op today, no re-render debt for any document. It is preventive, not corrective.
> **Adoption remains per manual at each one's next release** (Stephen's direction); nothing is
> re-rendered for this.
>
> **The fixture is TRACKED so the proof outlives the run:**
> `engineering/document-production/platform/tests/crossref-softbreak-test.md`, with its README
> giving the eight cases, the expected 6-link result, and how to re-run it. The daemon runs
> themselves (`interactive-testing/test-runs/crossref-softbreak-v{1,2}_*/`) are **git-ignored
> and expire in 7 days** — which is exactly why the fixture was promoted out of there. A
> platform change is permanent; the evidence it works has to be at least as durable.

*Original entry retained below for the record.*

**Status:** ~~⏳ Open~~ — **Stephen's call, never put to him.** Recommendation raised 2026-08-23 during
the PNut-Term-TS User Guide's cross-ref adoption; recorded until now only in footnote ⁶ of
`PLATFORM-FEATURE-ADOPTION.md`, which is prose nobody re-reads. **That is why it is here** — a
pending *platform* decision needs a home in a list, not a footnote inside a per-feature matrix.

**The mechanism.** `p2kb-platform-crossref.lua` matches `Chapter` + *Space* + number. When an author's
source wraps a reference across a line —

```
...configures 8N1 exclusively (Chapter
7), and 300 baud is...
```

— pandoc emits `Str "(Chapter"` · **SoftBreak** · `Str "7),"`. A SoftBreak is not a Space, so the
reference is invisible to the filter and simply does not link.

**Why it matters more than one missed link.** **The failure is SILENT** — nothing in the build reports
a reference that failed to link. The PNut-Term-TS guide rendered 26 of 27 and the miss was found only
because the adoption audit counted them. Any adopting manual can lose links this way, invisibly, and
the trigger is *source line-wrapping* — something an author cannot see and has no reason to think about.

**Not a filter bug.** The filter matched what it was told to match; the source shape changed. Fixed in
that manual by reflowing the paragraph, which then read 27 of 27.

**Cost of doing it: measured, and it is zero.** All four adopted manuals were swept for the pattern —
**zero occurrences elsewhere**, so the change is a **no-op for every adopted document today** and
carries **no re-render debt**. It was deliberately not smuggled into a manual's release, because a
platform change belongs with a platform decision.

**The ask:** approve the filter change, then it lands on its own and any future adopter is robust to
rewrapping.
