---
manual_slug: ai-privacy-guide
doc_class: behavior                        # describes a third-party tool; grounds against Anthropic's pages, not the KB
code_line_budget_K: 76
last_published_tag: ai-privacy-guide-v2.0.0   # baseline for Dimension #15 (released 2026-12-30, 12pp); v1.0 (September 2025) has no tag
guide_paths:
  creation_guide: ./creation-guide.md
  voice_guide: ./creation-guide.md         # voice and sources share one short guide
authoritative_sources: see ./creation-guide.md
high_risk_tables:
  - "Training and Retention: one row per account type; each cell is a term a reader will rely on"
  - "Usage Data: what is sent, and the variable that turns each off"
fragile_areas:
  - "Every statement about Claude Code or Anthropic. The product and its terms change; recheck all of them at each release and move the 'checked in' date"
  - "Do not state a default for the model-improvement setting: Anthropic's pages give none. Tell the reader to look"
  - "Deny rules: always say what they do not cover (grep -r, scripts, MCP servers)"
  - "ISP-only document: ISP cover, no Parallax mark, no P2 Knowledge Base banner"
---

# Privacy Guide for P2 Developers: descriptor

The published PDF is `Claude-Code-Privacy-Guide-for-P2-Developers.pdf` in
`deliverables/developer-docs/ai-development/`, not in `deliverables/documents/DOCs/`. Five pages link to that
path, so the file name must not change.

There is no example library. The guide prints four short listings; compile each at a release (the second needs the first
beside it, saved as `secrets.spin2`).
