# Whole-set audit: the eleven programs of the last sitting

2026-12-22, by a fresh reader who wrote and reviewed none of them. Read-only, before the run. **PASS: 0 MAJOR, 4 MINOR.**
Nothing here ran on silicon.

It rests on targeted reads and searches of the eleven sources, not on a full read of each. The reader checked pins, end
paths, clock line, compile, DEBUG data, legs and headers in every program. The rules on what a leg may be, what may be
gated, coverage and twins were not derived again: they rest on the per-program reviews (`BV-28.md` to `BV-38.md`).

## Findings

| # | Finding | Done |
|---|---|---|
| 1 | BV-35's 10 s limit is the tightest of the set; the runner's timeout also covers the flash banner and the download. | Its manifest line has 30 s. The program is unchanged. |
| 2 | The plan's §3 gave BV-28's waits as up to about two minutes; its header says about 62 s, 110 s at worst. | Plan corrected. |
| 3 | The review files of BV-29, 32, 33, 34 and 36 do not name the final build. | The table below names all eleven. |
| 4 | The last, small edits to BV-29, 33, 34 and 36 were re-read by the arbiter only. | Known, and stated in each review file. Accepted. |

## The set

- **Wire:** only BV-35 configures or drives P0 or P2. No program configures or drives P1 or P3. BV-38 reads P0 to P31 and
  checks P4 to P7 only.
- **Undriven lanes:** BV-29 and BV-36 capture P6 and P7 undriven and judge single lanes, so those two cannot void a reading.
- **Independence:** every load follows a reset, after which all cogs are disabled and the I/O pins float (SD:240). No
  program was seen to rely on what another left. BV-30, which changes the clock, runs last and ends at 200 MHz.
- **End:** every path prints the line count, then `=== END ===` last. The runner has no limit on silence, only the timeout.
- **Rows:** BV-28: VO-J-197, 201, 202, 203, 213. BV-29: 198, 210. BV-30: 199. BV-31: 200. BV-32: 063, 206. BV-33: 204.
  BV-34: 205. BV-35: 207, 211. BV-36: 209. BV-37: 212. BV-38: 208. Eighteen rows, each in one program, both legs judged
  and printed.

## Final builds (`pnut-ts -d` 1.55.13; each 1 DEBUG record, 3 bytes of DEBUG data)

| Program | `.bin` bytes | md5 |
|---|---|---|
| BV-28 | 24,127 | `1a7a845e300bafde86a793b97ca1faf6` |
| BV-29 | 22,711 | `5b63fe0c6dc70df2f363968457ecab30` |
| BV-30 | 24,687 | `ca8938997f721a11738fbac642e25117` |
| BV-31 | 19,255 | `eb52c9a9a48e5f9b02745d3420b0c879` |
| BV-32 | 20,339 | `010b8e7530d2d7c623b3d82784c048d4` |
| BV-33 | 24,123 | `4c5a69ab9a573cbb057cc3243bcb65c7` |
| BV-34 | 18,167 | `60c0313304fa022ea11723b5970367a9` |
| BV-35 | 19,035 | `9cd4e3944b14fb49470e1ed94cc4f8cd` |
| BV-36 | 16,899 | `04c4d11af74414749ec1ef7869244985` |
| BV-37 | 18,131 | `98431f00389cc6b1cf7c5887f4fda920` |
| BV-38 | 16,791 | `6ece5e5b2ab2bb01652a35d2646eaad5` |

The arbiter built all eleven again through the runner, with a stub for the terminal: each is byte-identical to the build
beside its source. The manifests ran each line once; a failed wire gate stopped the run, a hung line did not, and `--from`
resumed. The runner's own suite passes 183 of 183 under `bash` and `bash --posix`.

Not checked: silicon; a full read of any program, most PASM2 engine timing with it; cited SD and EF text except SD:240; what
the board's flash image does with the pins before each download.
