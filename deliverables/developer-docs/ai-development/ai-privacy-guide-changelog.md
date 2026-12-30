# Privacy Guide for P2 Developers Changelog

## v2.0.0 (2026-12-30)

**Rewritten: what leaves your computer, and how to set up a private P2 project.**

If you set up a project from version 1.0, read *Set Up Before You Start* again.

### Added

- **Project setup**: the folder, Manual mode, and rules that block files from Claude, with what they don't cover
- **Secrets in Spin2**: a separate object with dummy values, and why build output and git history hold secrets too
- **If something confidential was already shared**: what to replace, what to delete, and where
- **Links** to Anthropic's own pages for every term the guide summarizes
- **Copyright and license** page, with the revision history

### Changed

- **Working with confidential code**: three ways to work, by how much of the project is private
- **Checklists**: what to check before you start, while you work, and when you finish

### Fixed

- **File access**: Claude Code runs on your computer and reads the files in your project folder
- **Training**: depends on your account and its model-improvement setting, which you should check
- **Usage data**: metrics and error reports are sent unless you turn them off
- **Retention**: 30 days or up to 5 years by account and setting, plus a plain-text copy on your computer
- **The serial smart pin example** uses `P_ASYNC_TX`, with the pin as the first argument

## v1.0 (September 2025): Initial release

Privacy guidance for P2 developers who use Claude Code: what to share, what to keep back, and how to ask.
