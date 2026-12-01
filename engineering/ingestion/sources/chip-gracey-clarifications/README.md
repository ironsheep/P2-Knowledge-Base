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

## 🎯 Impact

### Gap Reduction
- Started with 283 missing instruction semantics
- Batch 1: Reduced by 7
- Batch 2: Reduced by 6
- Current gap: 270 instructions

### Critical Knowledge
- Extended precision patterns (game changer!)
- Flag behavior understanding
- Instruction family relationships (ADD/SUB/CMP)

---

## 📝 Integration Status

### Completed
- ✅ Both batches documented
- ✅ Programming patterns extracted
- ✅ Ingestion process defined

### Pending
- ⬜ Update central instruction repository
- ⬜ Cross-reference with other sources
- ⬜ Generate code examples
- ⬜ Test all patterns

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