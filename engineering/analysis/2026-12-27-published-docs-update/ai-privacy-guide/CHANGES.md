# Privacy Guide for P2 Developers: v1.0 to v2.0.0

A full rewrite, so there is no side-by-side PDF: every line would be marked. The released PDF is
`deliverables/developer-docs/ai-development/Claude-Code-Privacy-Guide-for-P2-Developers.pdf` (12 pages, A4). The new one
is `ai-privacy-guide-updated.pdf` here (12 pages, Letter). "Source" is the released guide's source line.

Product statements come from Anthropic's pages, downloaded 2026-12-28; `manuals/ai-privacy-guide/creation-guide.md`
lists which page supports what. A second reader checked every statement against them.

## Statements that were wrong

| # | Released guide | Now |
|---|---|---|
| 1 | Claude Code cannot access your local files (source 185) | It runs on your computer and reads the project folder without asking. In auto mode, the usual starting mode, it can read outside the folder too |
| 2 | "No usage tracking or analytics" (23) | Usage metrics and, for some accounts, error reports are sent unless turned off. The settings are given |
| 3 | Training is off by default (40, FAQ) | It depends on the account and its setting. Anthropic's pages state no default, so the reader is told to look |
| 4 | "No permanent record"; conversations expire (47-50) | 30 days, or up to 5 years; a plain-text copy on your own computer as well |
| 5 | Share only the snippets you choose | You choose a folder, not snippets. The advice is rebuilt around that |
| 6 | "Most developers keep this OFF" | Removed: no source |
| 7 | Serial smart pin code: arguments reversed, synchronous mode (229-231) | `WRPIN(TX_PIN, P_ASYNC_TX \| P_OE)`; the listing compiles. It now holds one deliberate fault, which the text explains |

A short section, *If You Used Version 1.0*, tells earlier readers not to rely on items 1 to 4.

## New

| # | What | Why |
|---|---|---|
| 8 | Setup steps: account, folder, Manual mode, rules in `.claude/settings.json`, and what the rules do not cover | The protections that exist today |
| 9 | A separate `secrets.spin2` holding dummy values; the real one stays outside Claude's folder | Blocking the file is not enough: see 10 |
| 10 | **Build output holds the secret.** Tested with `pnut-ts` v1.55.13: a password from a separate object is readable in `.bin`, `.lst`, `.binary`, `.obj`, `.flash`, `__pre.spin2` and `.pnut-cache` | Specific to P2 work, and easy to miss |
| 11 | Git history keeps old secrets and removed code | Claude can read it without asking |
| 12 | What to do if something confidential was already shared | The released answer was "start a new conversation" |
| 13 | Copyright and license page | The released PDF had none |

## Kept, in shorter form

Ask the general question, stubs for confidential parts, the three examples, checklists, FAQ and quick reference card.
Dropped: the first-week schedule, monthly review, community list and conclusion, which said nothing about privacy that
the rest does not.

## For you to know

- It now uses the Iron Sheep cover, as the PNut-Term-TS guide does, because it is an Iron Sheep-only document.
- The file name is unchanged, since five published pages link to it.
- It needs a recheck against Anthropic's pages at each release; the creation guide says how.
- All four printed listings compile. Nothing was run on hardware.
