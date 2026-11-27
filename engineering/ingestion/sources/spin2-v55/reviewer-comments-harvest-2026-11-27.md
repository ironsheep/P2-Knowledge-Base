# spin2-v55 — reviewer-comment harvest

**Source:** `word/comments.xml` of `Parallax Spin2 Documentation v55.docx`
**Harvested:** 2026-11-27 · **10 comments** (`<w:comment>` elements: 10; `commentRangeStart` ids 0-9: 10; `commentReference` ids 0-9: 10), each paired to its anchor through the `commentRangeStart` / `commentRangeEnd` ids in `word/document.xml`. Line numbers cite `spin2-v55-text-2026-11-27.txt`. Every comment has one routing line below; the routed count is 10.

## What kind of comments these are

Reviewer notes left in the Google-Docs export, 2020-2025. Eight are by two reviewers (Jonathan Titus, Stephen Moraco), one by Pruzis S, one by **Chip Gracey** (id 3, a reply to Stephen Moraco's id 2). Chip Gracey's comment is a hint: it is never the source of a fact. Where a comment makes a claim that a compile can test, the claim was compiled with pnut-ts (v1.55.12) in a scratch directory, and the compile, not the comment, is what is recorded. Nothing here is a Parallax-accepted statement: the document the comments sit in is v55, and none of them was folded into its text as a revision.

## Routed

| Id | Author, date | Anchor (new-capture line) | Comment | Routed to |
|---:|---|---|---|---|
| 0 | Pruzis S, 2024-09-08 | table 24 r5 c2 `Get 'digit' character` (`:1816`; the anchor is an unrelated operator-example row) | Decimal constants in CON constant expressions are read as signed 32-bit before evaluation: `4294967295 ($FFFF_FFFF) / 32` is not 134217727; a float+ROUND workaround loses precision; asks the guide to say floats are double internally | **gap** `G-041` (no document states it). Answered by our own compile: pnut-ts v1.55.12 gives `4294967295 / 32` = `$00000000`, `$FFFF_FFFF / 32` = `$00000000`, `-1 / 32` = `$00000000`, `4294967295 +/ 32` = `$07FFFFFF`, `ROUND(4294967295.0 / 32.0)` = `$08000000`. The "double internally" presumption does not hold: the float result `$08000000` is what a single-precision 4294967295.0 gives, and the document's own example comment says `IEEE-754 single-precision float values` (`ex-021`). No document conflict (`:718` says only that math is 32-bit, signed and unsigned operators), so not an erratum |
| 1 | Stephen Moraco, 2025-02-15 | heading `REPEAT` (`:2776`) | "missing the `repeat with` examples?!" | **no action**: an editorial request to the document's authors. The `REPEAT <count> WITH <variable>` form is in the section's syntax list (`:2786`) and used in the document's code examples (`:3010`, `:3024`); the comment asks for examples in the section, which is a wish, not a claim to test |
| 2 | Stephen Moraco, 2025-04-19 | heading `IN-LINE PASM CODE` (`:2823`) | "Should this now cover ORGH as well? Also, does ORGH support any arguments when starting inline PASM?" | **no action**: answered in the document text. `:2825` and `:2829` give both `ORG {start{, limit}}` and `ORGH` as the start of in-line code; `:376-380` describe inline ORGH. On arguments: our compile of an inline `orgh $400` fails (`Expected end of line (m281)`) and a bare `orgh` compiles |
| 3 | **Chip Gracey**, 2025-04-21 | same anchor as id 2 | "The inline ORGH does not accept any values after the ORGH. One tricky thing is that the inline ORG/ORGH must be indented at the scope level you wish it to occur." | **no action, hint only.** Its two claims are in the document (indentation: `:2838`, `ORG/ORGH must be indented to the intended scope level`) and, for ORGH's arguments, reproduced by our compile (id 2), so nothing rests on the comment |
| 4 | Stephen Moraco, 2025-04-10 | `ORG, ORGH` in the note at `:2879` | "aren't ORG and ORGH used to start inline pasm code? I'm confused... Maybe review this whole sentence?" | **no action**: wording, not a defect. The note (`The directives ORG, ORGH, ALIGNW, ALIGNL, and FILE are not allowed within in-line PASM code`) is right as the compiler has it: in one in-line block our compile rejects a second `org` (`ORG not allowed within inline assembly code`), an `orgh` (`ORGH not allowed within inline assembly code`) and an `alignl` (`ALIGNW/ALIGNL not allowed within inline assembly code`); `file` is rejected with `Expected instruction, directive, BYTE/WORD/LONG, or END`. The sentence means "after the block has started" |
| 5 | Stephen Moraco, 2024-03-06 | heading `FIELD POINTERS` (`:3061`) | "Can we add a bold summary of the field pointer forms as we see in the method pointer narrative?" | **no action**: an editorial request to Parallax; no claim |
| 6 | Stephen Moraco, 2025-01-21 | `ALT keyword` in the DEBUG packed-data paragraph (`:4568`) | "what is ending order vs. starting order (what actually happens?)" | **gap** `G-042`: the paragraph says ALT reorders "bits, double-bits, or nibbles, within each byte sent ... end-to-end", and gives no table of the permutation. Answer needs the host (DEBUG window) side; no compiler or document settles it |
| 7 | Stephen Moraco, 2025-01-21 | `LONGS_16BIT` row of the packed-data table (`:4598`) | "Does ALT apply [to] 16bit values (says 8bit values)" | **gap** `G-042` (same row): the paragraph names bits, double-bits and nibbles within a byte; whether ALT does anything to `LONGS_8BIT`, `LONGS_16BIT`, `WORDS_8BIT` and the byte/word sizes is not stated |
| 8 | Jonathan Titus, 2020-09-15 | `P_TT_00 (default)` in the smart-pin mode table (`:4919`) | "I'm still confused by the %TT settings ... For example, I have an NCO frequency smart pin and %TT is set at %11, but I have no idea why this works for the selected mode." | **no action**: a request to the author for more explanation, with an example; no claim stated to test |
| 9 | Jonathan Titus, 2020-09-15 | `Smart Pin Modes` row of table 99 (`:4939`) | "In this section would it help to indicate how many physical pins each Smart Pin mode uses?" | **no action**: an editorial suggestion to Parallax |

## Gap proposals, as filed

Filed 2026-11-27 as **G-041** and **G-042** (`KNOWLEDGE-GAPS.md`, both `OPEN`). G-041 is held open,
not answered: a scratch compile is an indicator until it is recorded as a compile proof (`CP-NNN`).

- **`G-041`** (comment 0), proposed as a row opened and answered together. *Question:* how does Spin2 read a decimal literal above `$7FFF_FFFF` inside a CON constant expression? *Answer:* as a signed 32-bit value before the expression is evaluated, so `4294967295 / 32` is 0; `+/` is the unsigned divide. *Evidence:* pnut-ts v1.55.12 compile of one scratch file with a `-l` listing (the `CON_INT` values quoted in the table above). No Parallax document states it (`grep` of `spin2-v55-text-2026-11-27.txt` for `4294967295`, `signed 32`, `unsigned` finds only the DEBUG output-format tables and the operator rows). Comment 0 is a hint; the compile is the evidence. Whether the served KB says the opposite was not compared in this pass (the YAML is not read here).
- **`G-042`** (comments 6 and 7). *Question:* what exactly does the ALT keyword do to packed data, and to which packed-data modes does it apply (bits, double-bits and nibbles within a byte are named; 8-bit and 16-bit modes are not)? *Source read:* `:4561-4570` and the table at `:4573-` (`LONGS_16BIT` at `:4598`). *Why open:* the document says "reordered end-to-end" with no permutation table; the DEBUG host (not the compiler) does the reordering, and no run of a packed-data window is held. Left open.

## Erratum and correction candidates

None. No comment shows a Parallax statement wrong, and none shows a served-KB value wrong (the KB was not read). Comment 4 is the nearest: the compile proves the note correct.

## Discipline applied

- **Designer vs hint.** Chip Gracey's comment (id 3) restates what the document already says and what our compile shows; no routed line depends on it.
- **No negative asserted unread.** "Missing examples" (id 1) was checked against the section and the document's other `with` examples before it was routed.
- **Every comment accounted for.** 10 comments, 10 routing lines: gap 3 comments (ids 0, 6, 7, to 2 proposals), no action 7 comments (ids 1, 2, 3, 4, 5, 8, 9), erratum 0, correction 0.
