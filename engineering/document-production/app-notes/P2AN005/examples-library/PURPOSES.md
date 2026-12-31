# Example purposes — P2AN005

One line per shipped example. `sync-manual-examples.py` reads these into the
generated header's `Purpose....` field; it will not invent one. ASCII only —
the header is `.spin2` source, and the authoring guide's rule is absolute.

- `two-task-round-robin.spin2` — Blink two LEDs at two independent rates from one cog, with one task started and the other run inline
- `cooperative-yield.spin2` — Keep a second job responsive during a long computation by yielding on a fixed cadence
- `halt-resume-flow.spin2` — A producer that halts itself while its ring is full and a consumer that wakes it, with a synchronized start
- `task-dashboard.spin2` — Take a census of every task slot, then shut the workers down cleanly with a shared flag
