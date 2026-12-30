# The P2 Architect's Guide: changes from v1.1.1 to v1.1.2

Page numbers are the updated PDF's. `.yaml` paths are under `deliverables/ai/P2/`.

| # | Pages | Section | What changed | Why |
|---|---|---|---|---|
| 1 | 1 | Cover | Version 1.1.2, December 2026 | New version |
| 2 | 8 | Conventions | Two notes about code removed: the guide has no code | The page above says so |
| 3 | 12 | Voltage, pins, and the physical budget | The pins that do care where they land: P58 to P63, streamer groups, streamer DAC channels | `architecture/boot-rom/_index.yaml`, `architecture/streamer/pin-selection.yaml`, `dac-routing.yaml` |
| 4 | 16, 26, 53 | LUT sharing | Only within the cog pairs 0–1, 2–3, 4–5 and 6–7, by writing into the partner's LUT | `architecture/lookup_ram.yaml` |
| 5 | 18, 20, 21, 32, 58 | Atomic hub access | True of an aligned long. Page 21 covers all three sizes: a byte always, a word or a long when aligned, with `ALIGNW` and `ALIGNL` | `architecture/hub.yaml`; your review, 2026-12-28 |
| 6 | 20, 32 | The latest-wins mailbox | The producer never waits: it keeps its newest command and offers it again on its next pass | `language/spin2/patterns/implementation/spin2_latest_wins_mailbox.yaml` |
| 7 | 22, 54, 56, 58 | GALS | An analogy only: every cog runs from one system clock | `architecture/decomposition/rate-adaptation.yaml` |
| 8 | 22, 23, 25, 27, 36, 39, 46, 49, 57 | Text throughout | "call" and "skip" printed as CALL and SKIP, as if they were instructions: reworded | Seen on the pages |
| 9 | 23, 26 | Memory in each cog | 512 longs of register RAM (496 for code and data) and 512 more of LUT | `architecture/decomposition/resource-budget.yaml`, `architecture/lookup_ram.yaml` |
| 10 | 28 | Observability | What `debug()` costs: the cog waits; 16 KB of hub RAM, two pins and a lock are taken; a build without debug has none of it. Each observer costs a cog | `language/spin2/debug-commands/debug-strategy-guide.yaml`, `language/spin2/statements/debug.yaml` |
| 11 | 32, 33, 46 | The robot's budget | The I²C buses use pins, not smart pins | `architecture/decomposition/worked-derivation-robot-dog.yaml` |
| 12 | 33 | CORDIC row | Each cog has its own turn, every 8 clocks | `architecture/cordic.yaml` |
| 13 | 33 | Figure 7.1 | Redrawn: arrow labels no longer cover each other, arrows stop at the boxes, and "(anti-corruption edge)" is no longer hidden | Seen on the pages |
| 14 | 34 | A second application | Frames move through a pool in hub RAM, and sharing or copying them decides how many slots it needs. The released text calls hub bandwidth the limit | `architecture/decomposition/data-flow-contracts.yaml`; another `.yaml` file disagrees (F-844) |
| 15 | 57 | Glossary, Data-flow contract | Fan-out publication added to the list | `architecture/decomposition/data-flow-contracts.yaml` |
| 16 | 59 | Where to Next | *Spin2 Language Documentation* (Parallax, v55) is the published name; DEBUG windows open on your computer | The document itself |
| 17 | throughout | Wording | Plainer wording: three headings now say what their sections are about (pages 19, 38, 39), and about 107 passages lose lead-ins that only announce a point, denials of things nobody claimed, and figures of speech. The method and the facts are the same. One page shorter. Every passage in the chapters is in `WORDING.md`, before and after; the Preface (page 7) loses two sentences | Your review, 2026-12-28 |

Page 19 "timing- dependent" and page 23 "cog- local" also lose a stray space.

Found and not changed:

- The imaging sensor's 1,300 frames a second comes from the author's own project, so there is no `.yaml` file to check it against.

The guide ships no program files, and nothing was run on hardware.
