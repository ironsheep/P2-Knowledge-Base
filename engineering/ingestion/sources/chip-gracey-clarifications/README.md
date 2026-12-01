# Chip Gracey Clarifications

**Purpose**: Instruction clarifications direct from the P2 designer, held as hints  
**Authority**: none by itself - a hint that needs proving (a bench run, or a Parallax document revision); never cited as the source of a fact  
**Trust Level**: 🟡 hint (re-labelled 2026-11-27, see the record at the end of this file)

---

## 📁 Directory Contents

### Clarification Documents
- `chip-instruction-clarifications-2025-08-18.md` - Batch 1 (7 instructions)
- `chip-instruction-clarifications-2025-09-02.md` - Batch 2 (6 instructions)
- `chip-gracey-programming-patterns-2025-09-02.md` - Extended precision patterns

### Process Documentation
- `INGESTION-PROCESS.md` - How to handle new clarifications

---

## 📊 Instructions Clarified

### Batch 1 (2025-08-18)
1. MODC - Modify C flag
2. MODZ - Modify Z flag
3. MODCZ - Modify C and Z flags
4. SUMC - Sum with carry
5. SUMNC - Sum no carry
6. SUMZ - Sum with zero
7. SUMNZ - Sum no zero

### Batch 2 (2025-09-02)
1. INCMOD - Increment modulo
2. DECMOD - Decrement modulo
3. FRAC - Fractional multiply
4. ADDSX - Add with sign extension
5. SUBSX - Subtract with sign extension
6. CMPSX - Compare with sign extension

### Programming Patterns
- 64-bit arithmetic (signed/unsigned)
- 128-bit arithmetic (signed/unsigned)
- Extended precision patterns
- Critical: SX suffix only on FINAL word

---

## 🎯 What the hints concern

- 12 instructions, each with its own row in the trusted instruction CSV, and one Spin2 operator (FRAC), documented in
  Spin2 v55. Those documents are the sources; the hints are leads. No gap count is kept: a hint fills no gap.
- Extended precision patterns (multi-word ADD/SUB/CMP chains, SX suffix on the final word)
- Flag behaviour and instruction family relationships (ADD/SUB/CMP)

---

## 📝 Integration Status

- Both batches and the pattern set are recorded here, verbatim.
- Proof of the patterns: none yet. Each would need a bench run (EF) or a Parallax document passage.

---

## 🔗 Related Documents

- `engineering/ingestion/KNOWLEDGE-GAPS.md` - where each hint's open question is tracked (the 2025 instruction trackers were retired 2026-12-01)
- `/sources/silicon-doc/` - Silicon documentation
- `/sources/p2-instructions-csv/` - Timing data
- `/sources/pasm2-manual/` - DOCX with 219 tables

---

*These clarifications are hints on P2 instruction semantics: leads to prove, not authority.*

---

## Re-label record 2026-11-27

The trust ruling of 2026-11-25 says only a revision of a Parallax official document
carries documentary trust; Chip Gracey's clarifications are hints that would need
proving (a bench run, or a Parallax document revision). This folder carried them as
"ABSOLUTE - overrides all other sources / GREEN (Highest)". Re-labelled, content
unchanged:

- `README.md` header (Purpose, Authority, Trust Level) and its closing line.
- `INGESTION-PROCESS.md`: "Why These Are Special", the cross-source trust-level note,
  "Authority Level" (no longer overrides other sources, no tiebreaker), the commit
  message template and the closing line.
- `chip-gracey-programming-patterns-2025-09-02.md`: the Authority / Trust lines and the
  "authoritative patterns" sentence.
- Not changed: the clarification text itself in
  `chip-instruction-clarifications-2025-08-18.md`,
  `chip-instruction-clarifications-2025-09-02.md` and
  `chip-clarifications-2026-05-02.md` (verbatim record of what was received).

## Re-label record 2026-12-01

A second pass removed the counting that treated a hint as closing a gap, and named the Parallax document for each fact
the hints touch. Changed (our text only; every quoted clarification is unchanged):

- `README.md`: the "Gap Reduction" arithmetic (283 → 270) and the integration checklist are replaced by what the hints
  concern and where each is documented.
- `chip-instruction-clarifications-2025-08-18.md` and `…-2025-09-02.md`: the Context/Method lines and the "Status
  Impact" gap counts (176/165/159, from never-measured 2025 trackers) are replaced by where each item is documented:
  the twelve instructions' rows in the instruction CSV, and FRAC (a Spin2 operator) in Spin2 v55 `:2188-2191`.
- `chip-clarifications-2026-05-02.md`: each "Implication" line now names its Parallax passage. All five hold in the
  documents: Silicon Doc `:773`, `:353-358` and `:856`; Spin2 v55 `:273`, `:376-380`, `:2827-2862`.
- `INGESTION-PROCESS.md`: the Impact list, the batch template, the tracking metrics, the integration steps, the quality
  checklist and the commit template no longer count gap reduction or update instruction matrices. That makes them
  agree with its own step 5.
- `chip-gracey-programming-patterns-2025-09-02.md` (added the same day; the from-Chip study, finding S2, found it had
  been missed): the "CRITICAL NEW KNOWLEDGE" heading and its "often missing or incorrectly documented" claim are
  replaced by where Parallax documents the same chains, the PASM2 Manual's *Multi-Long ADD/SUB/CMP Operations*
  (`sources/pasm2-manual/complete-pasm2-manual-reference.md:97`), and Cross-References names that section. The
  patterns themselves are unchanged.
