# Privacy Guide for P2 Developers: creation guide

## Purpose and reader

A P2 developer who is about to use Claude Code on a private project and wants to know what is exposed. The reader
knows Spin2 and may be new to AI tools. The guide helps them set a project up safely in one sitting.

## Sources

Every statement about Claude Code or Anthropic comes from one of these pages, read at the time of writing:

| Subject | Page |
|---|---|
| Training, retention, telemetry, cloud sessions | <https://code.claude.com/docs/en/data-usage> |
| Permission prompts, folder boundary, trust | <https://code.claude.com/docs/en/security> |
| Starting mode, Manual mode | <https://code.claude.com/docs/en/permission-modes> |
| Deny rules and what they miss | <https://code.claude.com/docs/en/permissions> |
| Local transcripts, `claude purge` | <https://code.claude.com/docs/en/claude-directory> |
| Auto memory | <https://code.claude.com/docs/en/memory> |
| Feedback, safety review, ownership (personal accounts) | <https://www.anthropic.com/legal/consumer-terms> |
| Retention detail (personal accounts) | <https://privacy.anthropic.com/en/articles/10023548-how-long-do-you-store-my-data> |

P2 code and P2 statements follow the P2 Knowledge Base `.yaml` files. The list of build outputs that hold a
secret was tested with `pnut-ts` v1.55.13 on 2026-12-28 (options `-l -a -i -C -O -F`); `.map` did not hold it.

## Code listings

Max code columns (K): 76

## At every release

1. Read the pages again and compare every product statement. Do not work from memory or from the last version.
2. Move the date in *What Anthropic Does with It*.
3. Keep product facts in that section where possible, and link rather than copy detail that changes often.
4. Compile the printed programs.

## Voice

Friendly, plain, and calm, addressed to "you". Say what to do, then why.

- State the risk once, at its real size. No alarm, and no reassurance the sources don't give.
- Never promise complete safety. Every protection is described with what it does not cover.
- No claims about what "most developers" do.
- Checklists for actions, tables for comparisons, prose for reasons.
- House rules R1 to R4 in `engineering/standards/documentation-standards/documentation-voices-catalog.md` apply.
