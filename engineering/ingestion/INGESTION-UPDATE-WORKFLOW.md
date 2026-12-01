# Standard Ingestion Update Workflow

## Purpose
Systematic process to ensure all central analysis documents are updated after new information is ingested.

## When to Execute
- After receiving new clarifications from Chip Gracey (recorded as hints, to be proved by a bench run or a Parallax document revision)
- After extracting new source documents
- After completing cross-source analysis
- After any significant new findings

## Workflow Steps

### 1. Initial Assessment
- [ ] Identify what new information was obtained
- [ ] List affected knowledge areas
- [ ] Note source authority level (accepted bench result > Silicon Doc > CSV > Others; a designer's clarification is a hint and ranks nowhere until proved)

### 2. Update the maintained records
- [ ] `KNOWLEDGE-GAPS.md` — move answered rows to ANSWERED (source @ edition, `file:line`); add new gaps and
  expert questions (IDs are allocated by the register's owner)
- [ ] `SOURCE-ERRATA.md` — a document's own error, or one document against another (if Parallax fixed the
  document tomorrow, the entry would disappear)
- [ ] `engineering/operations/P2KB-CORRECTION-FINDINGS.md` — anything the served KB has wrong
- [ ] `central-analysis/FORMAL-SET-CONFLICT-SWEEP.md` — for a formal Parallax document, re-run the pairs of every
  topic it speaks to (the sweep's head names the tool and the keyword lists)
- [ ] `AUTHORITATIVE-SOURCES.md` (tier) · `DOCUMENT-LINEAGE.md` (edition, supersession) · `README.md` (dashboard row)

The 2025 central-analysis coverage matrices, gap lists and question lists this step once named were retired on
2026-12-01; `central-analysis/README.md` lists where each went.

### 3. Update Source Documents

#### For New Clarifications
- [ ] Create/update `/sources/chip-gracey-clarifications/[date].md`
- [ ] Update ingestion README with new source

#### For New Extractions
- [ ] Create narrative file in appropriate source directory
- [ ] Update source README
- [ ] Create cross-source connections

### 4. Cross-Reference Updates

#### Question Tracking
- [ ] Update questions marked as answered
- [ ] Cross-reference answer sources
- [ ] Update "who to ask" documents

#### Gap Analysis
- [ ] Review and update gap categories
- [ ] Adjust priority rankings
- [ ] Update recommended next steps

### 5. Documentation Quality

#### Verification Steps
- [ ] Ensure dates are updated
- [ ] Check percentage calculations
- [ ] Verify cross-references work
- [ ] Confirm no contradictions introduced

#### Consistency Checks
- [ ] Coverage percentages consistent across docs
- [ ] Terminology consistent
- [ ] Authority levels properly noted

### 6. Commit and Track

#### Git Operations
- [ ] Stage all updated files
- [ ] Create descriptive commit message
- [ ] Reference source of new information

#### Progress Tracking
- [ ] Update project dashboard if needed
- [ ] Note in sprint documentation
- [ ] Update roadmap if applicable

### Example
(The 2025-09-02 example that stood here updated files since retired; git history holds it.)

## Automation Opportunities

### Future Improvements
- Script to check all central docs for date staleness
- Automated coverage percentage calculator
- Cross-reference validator
- Gap tracker with automatic updates

## Best Practices

1. **Update the registers first** - every other document points at them
2. **Keep historical context** - Use strikethrough, don't delete
3. **Date everything** - Include update dates in documents
4. **Source attribution** - Always note where information came from
5. **Incremental updates** - Small, focused changes are better than wholesale rewrites

## Quality Checklist

Before considering update complete:
- [ ] All percentages add up correctly
- [ ] No conflicting information introduced
- [ ] Dates updated everywhere
- [ ] New findings properly attributed
- [ ] Cross-references still valid
- [ ] Commit message describes changes
- [ ] No documents forgotten

---

*This workflow ensures comprehensive, consistent updates across the P2 knowledge base whenever new information is ingested.*