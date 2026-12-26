# P2 Streamer Programming Guide — Punch List

Outstanding work items for the Streamer Guide. Sweep completed items into a dated
archive section at closeout.

> **2026-06-19 — v1.0.1 content-fix cycle in progress** (grounding audit
> `audit/streamer-grounding-audit-2026-06-19.md`; plan
> `engineering/history/sprints/streamer-grounding-audit-fix-plan-2026-06-19.md`). That cycle
> covers **content only** (code-compile sweep, pin/DAC table transposition, semantics,
> LOW polish) and a single Forge render to verify those fixes landed.
> **The visual review below — diagram render-audit, Tier-3 candidates, emoji
> render-watch — is DEFERRED PAST v1.0.1 as a separate visual pass (Stephen, 2026-06-19).**
> The "after next Forge build" trigger does NOT mean the v1.0.1 build.

---

## Tier-3 diagrams (candidates — awaiting per-item approval)

Proposed during the 2026-06-01 diagram pass; Tier 1+2 (7 diagrams) were built.
These three are nice-to-haves the user may approve a couple of after reviewing the
first diagram build. Build only the ones explicitly approved.

> **Diagram items below carved out of the v1.1.2 pass (2026-09-21), with an expiry.** That pass drained 43 correctness findings including nine CRITICALs, three of them worked examples that could not run. New figures are enhancement rather than defect, and three of them would need their own visual-verification cycle that only Stephen can run — which would gate the correctness fixes behind an enhancement. **Expires at:** the next render of this manual for a reason other than correctness drainage, or the next batched diagram-authoring pass across manuals, whichever comes first.

- [ ] **§12.1 Pin-group selection windows** — a 0–63 pin ruler showing the eight `%ppp` 32-pin windows, including the wrap-around cases (`%101`–`%111`). The wrap-around table is genuinely confusing; a picture fixes it. *(bit-ruler / range diagram)*
- [ ] **§11.1–11.2 DAC routing examples** — mono / stereo / differential channel-to-pin routing as small block diagrams illustrating the `%dddd` field. *(flow / block)*
- [ ] **§16.1 SPI streamer + smart-pin timing** — data bits (streamer) aligned to clock transitions (smart pin) with the `WAITXFI` sync point. *(wsig waveform)*

---

## Diagram audit (pending — after next Forge build)

The 7 Tier-1+2 diagrams (Figs 2.1, 2.2, 3.1, 4.1, 7.1, 10.1, 15.1) are first-draft
TikZ, not yet rendered-audited. After the next PDF build, audit each rendered figure
with the standard image-tools technique (alignment, label legibility, no overlap,
technical correctness):

- [ ] Fig 2.1 Streamer data path — check no node overlap; arrow routing to DAC/Goertzel
- [ ] Fig 2.2 Data-flow paths — source→route→destination edges legible
- [ ] Fig 3.1 NCO rollover — sawtooth + advance ticks align to the 2³¹ line
- [ ] Fig 4.1 Command word — field widths/labels; `$FFFF` perpetual note
- [ ] Fig 7.1 RGB formats — segment proportions match bit counts (8/2222/332/565/888)
- [ ] Fig 10.1 DDS/Goertzel — multiply-accumulate branch reads clearly
- [ ] Fig 15.1 VGA timing — HSYNC low only during the sync segment; segment labels

---

## Other open items (carried from the content audit)

- [ ] **Designer-sourced statements with no Parallax line (provenance audit, 2026-11-27).** Found by
  `engineering/ingestion/central-analysis/DESIGNER-PROVENANCE-AUDIT.md` §7 (rows PL-8 … PL-10); Chip
  Gracey's forum posts and clarifications are hints, not sources (ruling 2026-11-25). (a)
  `streamer-body.md:1653` — the 16, 68 and 8-line blanking figures are forum observations with no
  Parallax line or bench result; (b) `:1657` — the audio-blanking sentence rests on the HDMI
  specification, which is not a captured source; (c) `:806` — the Goertzel SINC2 note is the Silicon
  Doc's own dated note (`silicon-doc-text.txt:1704-1705`), so attribute it there; `CHANGELOG.md:92`
  disagrees with the body and `:188` carries the retired "Designer-authoritative" label. For the next
  documentation pass (documentation work suspended 2026-10-15).

- [ ] **RE-AUDIT AGAINST HEAD — KB v1.27.1 (pushed 2026-12-26).** Sites located, by search and not by a full read:
  `X_WRITE_ON` and D[23] said to enable WRFAST (`opus-master/streamer-body.md:632`, `:1153`, `:1157`), where the
  bit turns on the automatic WFBYTE/WFWORD/WFLONG writes and the program executes WRFAST beforehand; and no
  word on `SETLUTS`: with LUT sharing on, a paired cog's write can make the streamer repeat a sample in the LUT
  modes (EF-438). Also changed in the KB: join `X_ALT_ON` with `|`, never `+`.

- [ ] **RE-AUDIT AGAINST HEAD — KB v1.27.0 (pushed 2026-12-25).** 832 KB files changed, this guide's
  declared sources among them: nine files in `architecture/streamer/`. Flagged by `release-yamls` §8;
  sites not yet located. The v1.26.0 flag below still applies.

- [ ] **RE-AUDIT AGAINST HEAD — KB v1.26.0 (pushed 2026-11-10).** The contract-gaps release changed
  what this guide teaches on: NCO video-rate values and the HDMI 720p row, pin-base alignment (body and
  the constants appendix), the `pin<<17` split and `X_ALT_ON` in 8-bit modes, the `%a` order wording,
  the terminating count `$FFFE`, GETXACC's DTMF context and "magnitude", and Goertzel input pins set
  raw with DIR low. Every site is a row in `engineering/history/sprints/P2KB-CONTRACT-GAPS-MANUAL-REACH.md`
  (Manual = Streamer Programming Guide). Flagged by `release-yamls` §8 at the v1.26.0 publish: not
  re-rendered or re-audited here. This is the drift signal `document-audit` drains on this guide's
  next pass, after documentation work resumes (suspended 2026-10-15).

- [x] **Emoji markers (⚠️ 💡 🔧)** — POLICY RESOLVED 2026-06-03: `voice-guide.md` §3 ("Enhancement Markers") explicitly prescribes these; they are by-design and family-consistent with the live PASM2 manual. Build-render watch remains: confirm they render on the Forge build; fallback = symbol mapping (`\warningmarker = \blacktriangle`) if they box.
