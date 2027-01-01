# Workspace — PNut-Term-TS User Guide

Build-staging tree for the PNut-Term-TS User Guide. Source of truth is
`../../manuals/pnut-term-ts-user-guide/opus-master/`; this workspace assembles,
escapes, and stages CHANGED files to `../../outbound/pnut-term-ts-user-guide/`.

## Build flow

1. `./assemble-manual.sh` — concatenates `opus-master/front-matter.md` +
   `pnut-term-ts-body.md` into `PNut-Term-TS-User-Guide.md`.
2. `latex-escape-all.sh` — escape LaTeX characters.
3. Stage ONLY changed files to `outbound/` (Sacred Rule #6), then Stephen
   deploys to PDF Forge.

Normally run via the `prepare-manual` skill, not by hand.

## Wiring

- `request.json` names the guide's own template, `templates/p2kb-pnut-term-ts.latex`,
  over the shared `p2kb-platform-*` styles and filters. The version, date and rights
  are set in `request.json` only; the cover reads them from there.
- `assets/` holds the six screenshots and the Iron Sheep logo. The guide has no
  Parallax logo and no example programs.
