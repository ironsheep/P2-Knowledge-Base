# Workspace: Privacy Guide for P2 Developers Using Claude Code

Production workspace. The text is written in `../../manuals/ai-privacy-guide/opus-master/`; sources, voice and the
release checks are in `../../manuals/ai-privacy-guide/creation-guide.md`.

| File | Purpose |
|---|---|
| `assemble-manual.sh` | Joins `front-matter.md` and `ai-privacy-guide-body.md` into the file below |
| `Claude-Code-Privacy-Guide-for-P2-Developers.md` | Assembled copy. Generated: never edit it |
| `templates/p2kb-privacy-guide.latex` | Main template: shared platform layers plus the ISP cover |
| `assets/SteveFinalLogoV5-m-200x269.png` | Iron Sheep mark for the cover |
| `request.json` | PDF Forge request |

The output name `Claude-Code-Privacy-Guide-for-P2-Developers.pdf` is linked from five published pages. It is released
to `deliverables/developer-docs/ai-development/`.

## Build

```bash
./assemble-manual.sh
../../../tools/conversion/latex-escape-all.sh \
    Claude-Code-Privacy-Guide-for-P2-Developers.md \
    ../../outbound/ai-privacy-guide/Claude-Code-Privacy-Guide-for-P2-Developers.md
```

Then stage `request.json`, and the template or mark only when they changed. Outbound is flat.

## Version 1.0 files

The source of the PDF published in September 2025 is in git history only, at `ff3abb51`, as
`claude-code-privacy-guide-for-p2-developers.md` in this folder. Its name differs from the assembled copy's only in
capitals, and a disk that ignores case can hold just one of them.

Kept for history; nothing here builds from them:

- `ai-privacy-guide.md`, `ai-implementation-strategy.md` and their `-escaped` copies: two drafts that were never published
- `templates/p2kb-presentation.latex`, `templates/p2kb-foundation.sty`, `templates/README.md`, `found/`,
  `TEMPLATE-THEORY-OF-OPERATIONS.md`: their template and its notes
