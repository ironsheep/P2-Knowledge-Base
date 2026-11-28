# silicon-doc — reviewer-comment harvest (pass 6, leg 3)

**Source:** `word/comments.xml` of `Parallax Propeller 2 Documentation v35 - Rev B_C Silicon.docx`
**Harvested:** 2026-08-26 · **27 comments**, each paired to its anchor via the
`commentRangeStart`/`commentRangeEnd` ids in `word/document.xml`.

## Why this document's comments are unusual

Most harvested review threads are community feedback. **This one contains the designer.**
Chip Gracey answers in the `KNOWN SILICON BUGS` thread. His reply is a hint (ruling 2026-11-25:
only a revision of a Parallax document carries documentary trust), so it does not change the
tier of what is said there. Everything here stays an upstream lead — credible, never citable, and
never promoted to a published number. *(Re-labelled 2026-11-27; the original text said his reply
"changes the tier"; see the record at the end.)*

**Two forum URLs appear in the comments (ids 8 and 12). Neither was fetched** — this project does
not probe `forums.parallax.com`. Those leads are recorded by description only.

## Routed

| Comment | Author | Anchor | Routed to |
|---|---|---|---|
| **[0]–[4]** | Wuerfel21 + **Chip Gracey** | `KNOWN SILICON BUGS` | **E-015** (section omits the RDFAST corruption bug; the omission is argued from the document's text, the designer's reply is a hint) + **Q-009** (mechanism — no document or bench result yet closes it; Chip is who to ask, his answer a hint) |
| **[21]**, [22] | Bart Grantham | the `S/#/PTRx` operand list | **E-012** — list omits RDLUT/WRLUT, contradicted by the document's own encoding table |
| **[15]**, [16] | Christof Eberspaecher | *"In every mode… three %ppp bits"* | **E-013** — false by the document's own four-pin-block text |
| **[25]** | Nicolas Benezan | the boot *"steps"* | **E-014** (microSD boot omitted) + **G-026** (the selecting pin condition is NOT established) |
| **[24]** | Anonymous | *"IN is raised"* | **G-023** — trigger polarity, A-low vs A-high; bench-testable |
| **[12]** | Wuerfel21 | SETS/SETD/SETR pipeline delay | **G-024** — one-NOP dual-port hazard; forum thread NOT fetched |
| **[11]** | rayslogic | `BITC 0,bitindex` | **G-025** — claimed break for bitindex > 31 since ADDPINS |

## Recorded, not routed

Each of these is real feedback that does not produce a register entry — listed so the absence is
visible rather than silent.

| Comment | Author | Why not routed |
|---|---|---|
| [6] | Bart Grantham | *"Was there more to this sentence after this comma?"* — editorial; anchored to a bare `,`. A genuine copy defect, too small to carry a register ID. |
| [7] | Ethan Childerhose | *"I agree"* — a reply, no claim. |
| [9] | Raymond Allen | Explains `%`, `x`, `{wc}` notation — correct, and already covered by the document's own field legend (`silicon-doc-text.txt:180-190`). |
| [10] | Jacob Jones | *"Add tab between index,' and #table"* — a whitespace/typography note on an example. **Worth noting for us specifically:** the DOCX extraction preserves those tabs, so our capture is not affected. |
| [13] | Raymond Allen | *"the regular behavior of `_RET_` with regular instructions is not described here anywhere"* — a documentation-completeness complaint about the source. Plausible, but establishing *"described nowhere"* requires reading the whole document for a negative, which was not done in this pass. **Deliberately not filed as an erratum on an unverified negative.** |
| [14] | Christof Eberspaecher | `rdfast #0,#bytecodes ?!` — questions an operand form in an example; the extracted `cell-02.txt` shows `rdfast #0,bytecodes`. Needs a `pnut-ts` probe to settle, not done here. |
| [17], [19], [20] | Nicolas Benezan | Clarity complaints about nibble-swap ordering and long-alignment wording. Editorial; no factual claim to test. |
| [5] | Anonymous | Distinguishes *field* from *operand* — a terminology observation, correct and non-controversial. |
| [8] | Wuerfel21 | Forum link about hubexec below `$400`. **URL not fetched.** No claim stated in the comment itself. |
| [18] | Anonymous | *"fix this"* — no content. |
| [23] | rayslogic | *"Think this requires that X.[15..0] is set to 1… This whole section needs more explaining"* — hedged (*"think"*), and the author does not state what the correct behaviour is. Not actionable as written. |
| [26] | **Stephen Moraco** | Proposes documenting the checksum responses (`'.'` valid, `'!'` failed, code not loaded/run). A content-addition request to Parallax rather than a defect in what is written. |

## Discipline applied

- **Designer vs community.** Chip Gracey's *"Yes"* is a hint. What makes E-015 an erratum is the
  document's own text (the section lists known silicon bugs and omits this one), with the accepted bench
  results EF-073 (EF-INDEX.md:114) and EF-074 (EF-INDEX.md:115) measuring the RDFAST readiness hazard. Wuerfel21's original report, alone, was an
  upstream lead, and so is the reply.
- **No negative asserted without reading for it.** [13] claims something is described *nowhere*;
  that is a whole-document negative and was not verified, so it is not filed.
- **No forum figure promoted.** Two threads referenced, neither fetched, nothing quantitative taken.
- **Every comment accounted for.** 7 routed, 20 recorded-not-routed, 27 total.

## Re-label record 2026-11-27

The trust ruling of 2026-11-25 says only a revision of a Parallax official document carries
documentary trust; Chip Gracey's clarifications, forum posts and comments are hints that would need
proving (a bench run, or a Parallax document revision). Three statements above had treated his reply
(comments [0]-[4]) as changing a tier or making an erratum: the opening paragraph, the E-015/Q-009
routing row, and the *Designer vs community* discipline note. They are re-written. The comments
themselves, their anchors, authors and the routing are unchanged.
