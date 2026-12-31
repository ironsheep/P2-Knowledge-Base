# Platform filter test fixtures

Small, purpose-built documents that prove a **platform filter** behaves as claimed.
They are not publications and never ship — each one exists so a platform change can be
re-verified later by someone who was not there when it was made.

**Why they live here and not in `pdf-forge/interactive-testing/`.** That whole tree is
git-ignored working space with a 7-day retention, so a proof staged there evaporates. A
platform change is permanent; the evidence that it works has to be at least as durable as
the change. The fixture is tracked; the *run output* stays disposable.

**Every fixture must carry negative controls.** A test that only shows the new behaviour
working cannot tell you whether the filter started matching things it should not. The
negative control is the half that makes the result mean something.

---

## `crossref-softbreak-test.md` — `p2kb-platform-crossref.lua`

**Proves:** a cross-reference that straddles a **line break in the author's source** still
links, and that making it link did not make the filter link references whose target does
not exist.

**Background.** The filter matched `Chapter` + *Space* + number. When the source wraps
between the keyword and its number, pandoc emits `Str "(Chapter"` · **SoftBreak** ·
`Str "7),"` — and a SoftBreak is not a Space, so the reference silently did not link.
**Nothing in the build reports a reference that failed to link**, so this is only ever
caught by counting links in the rendered PDF. Fixed 2026-08-23 to accept either separator.

**The eight cases** (all on page 1, each tagged with a unique `CASE-` marker):

| Case | Expect |
|---|---|
| `CASE-CONTROL-SPACE` · `(Chapter 2)` | **link** — ordinary-space control, must not regress |
| `CASE-FIX-WRAP` · `(Chapter`⏎`3)` | **link** — the fix |
| `CASE-NEG-PLAIN` · `Chapter 99` | **plain** — no such chapter |
| `CASE-NEG-WRAP` · `Chapter`⏎`98` | **plain** — negative control for the *new* branch |
| `CASE-APPX-SPACE` / `CASE-APPX-WRAP` | **link** both |
| `CASE-SECT-SPACE` / `CASE-SECT-WRAP` | **link** both |

**Expected result: 6 body links on the case page.** Before the fix it was 3.

### Re-running it

Escape it, stage it, and submit it to the interactive daemon (see the `forge-test` skill —
it owns the daemon lifecycle; ask the user to start the daemon first):

```bash
engineering/tools/conversion/latex-escape-all.sh \
  engineering/document-production/platform/tests/crossref-softbreak-test.md \
  engineering/pdf-forge/interactive-testing/test-documents/Crossref-SoftBreak-Test.md
```

Request: template `p2kb-pnut-term-ts.latex`, filters in production order
(`figures, crossref, tables, mnemonic-bold, code-coloring, pagination`), pandoc args
`--top-level-division=chapter --toc --toc-depth=2`.

**Read the result off the ARTIFACT, not the success flag.** Links are emitted as
`\hyperlink` → **named** destinations, so count *all* link kinds, not just `LINK_GOTO`
(counting only GoTo reports zero and looks like a total failure):

```python
import pymupdf                      # /opt/pdf-tools/venv/bin/python
doc = pymupdf.open("<run>/full-doc/output.pdf")
pg  = next(p for p in doc if "CASE-CONTROL-SPACE" in p.get_text())
print(len(pg.get_links()))          # expect 6
```

Cross-check `output.tex` for `\hyperlink{...}` on each case — the `.tex` shows plainly
which cases linked and which stayed prose.

---

## `silicon-notes-test.md` — `p2kb-platform-silicon-notes.lua`

**Proves:** every `[Rev C]{.silicon-note topic="..."}` span becomes the graphite chip with
a link target wherever it sits, the `::: silicon-note-index` div lists each note once in
document order, and nothing else is tagged or indexed.

| Case | Expect |
|---|---|
| `CASE-POS-PARA` / `-MID` / `-QUOTE` / `-LIST` | **chip** — paragraph start, mid-paragraph, blockquote, bullet |
| `CASE-EDGE-TABLE` | **chip** — a table cell keeps its tag (silicon-notes runs before tables) |
| `CASE-EDGE-NOTOPIC` | **chip**, index shows the section title, log carries one WARNING |
| `CASE-NEG-OTHERSPAN` | **plain** — a span of another class |
| `CASE-NEG-BRACES` | **literal** `{.notattr}` — prose braces are still escaped |
| `CASE-INDEX` | **six** entries, each linked |

**Expected result:** 6 `\SiliconNoteAnchor` and 6 `\hyperlink{silicon-note-N}` in
`output.tex`; exactly one WARNING (no topic) in the compile log; 12 links on the index page
(6 topic links + 6 `\pageref`s). First proven 2026-10-04, run `silicon-notes-v2`.

Request: template `p2kb-debugwin.latex` (with `p2kb-debugwin-local.sty` and the two
platform `.sty`), filters `figures, silicon-notes, tables, mnemonic-bold, code-coloring,
pagination`, pandoc args `--top-level-division=chapter --toc --toc-depth=2`.

---

## `mnemonic-english-test.md` — `p2kb-platform-mnemonic-bold.lua` (or, and, not, long, call, push, skip, debug)

**Proves:** these words stay lowercase as ordinary English ("data or instruction", "long data",
"debug interrupt", "call depth"), in paragraphs, lists and tables, while a named instruction ("the or
instruction", "debug()") still uppercases and the author's own capitals are left as written.

| Case | Expect |
|---|---|
| `CASE-OR/AND/NOT/LONG/CALL/PUSH/SKIP/DEBUG/LIST/TABLE-n` | **lowercase**, as in the source |
| `CASE-NEG-1` | **OR**, **AND** and **NOT** instruction; the joining "and" stays lowercase |
| `CASE-NEG-2` | **CALL** and **PUSH** instruction; "the long directive" and "the debug instruction" stay lowercase, as they did before ("the" in front is taken as English for these two) |
| `CASE-NEG-3/4` | **DEBUG()**; **SKIP**, **SHL**, **MOV**, **DRVH** |
| `CASE-UPPER-1` | unchanged |
| `CASE-OPTION-1` | **lowercase**: a word right after `--` is a command option, and programs reject it in capitals |
| `CASE-OPTION-NEG-1` | **DEBUG()**, x - **LONG**, -**LONG**, **RDLONG** x, y |

Read each `CASE-` line in `output.tex`. First proven 2026-12-29, run `mnemonic-english-v1`; with
the option cases 2026-12-30, run `mnemonic-english-v2`: all as expected. Request: as for the skip fixture below.

---

## `mnemonic-skip-test.md` — `p2kb-platform-mnemonic-bold.lua` (the word "skip")

**Proves:** a lowercase "skip" reads as English in the noun phrase "skip pattern(s)" and as a verb
after a subject or modal ("patterns skip", "may skip"), while the instruction cases still uppercase
and an author's own uppercase "SKIP pattern" is left as written.

| Case | Expect |
|---|---|
| `CASE-NOUN-1/2` · "skip pattern(s)" | **lowercase** — the fix |
| `CASE-VERB-1/2` · "patterns skip", "may skip" | **lowercase** — the fix |
| `CASE-CTL-1/2` · "can skip the", "to skip over" | **lowercase** — English before the change; must not regress |
| `CASE-NEG-1/2/3` · "Use skip with", "The skip instruction", "skipf, skip works" | **SKIP** — still the instruction |
| `CASE-UPPER-1` · "The SKIP pattern" | **SKIP** — as written |

**Expected result:** read each `CASE-` line in `output.tex`. First proven 2026-10-05, run
`mnemonic-skip-v1`: all ten as expected. Same request as the silicon-notes fixture.
