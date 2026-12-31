# P2 Streamer Programming Guide — Punch List

Outstanding work items for the Streamer Guide. Sweep completed items into a dated
archive at closeout.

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

## Completed items

Archived in `engineering/history/sprints/`:

- `2026-12-15-p2-streamer-programming-guide-PUNCH-LIST-archive.md`
- `2026-12-31-p2-streamer-programming-guide-PUNCH-LIST-archive.md`: the three re-audits against the KB and the
  designer-sourced statements (done in v1.1.5), the emoji markers, and the diagram audit (every figure read on the
  v1.1.5 pages, 2026-12-31: no overlap, labels legible, HSYNC low only in the sync segment).
