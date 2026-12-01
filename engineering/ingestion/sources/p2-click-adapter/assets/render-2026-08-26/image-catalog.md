# Image catalog — P2 mikroBUS Adapter (#64008) Rev A schematic, 1 p.

Source: `sources/p2-click-adapter/64008-RevA-P2-Click-Adapter-SCHEMATIC-OS.pdf` (title block: "P2 mikroBUS Adapter",
Part Number 64008, Revision A, Last Update 10 Aug 2020).
The PDF holds **0 image XObjects** (the sheet is vector art with its text converted to curves; see the audit of record,
`p2-click-adapter-complete-extraction-audit.md`), so there is nothing to extract. The four files in this folder are
**renders** of the page made with `pdftoppm` on 2026-08-26 and committed with that ingestion. This catalog was written
2026-12-01; each file was viewed with the Read tool for it.

Reading status: **R** = viewed with the Read tool on this file. A reading here is the viewer's own and is not a witness;
the witness column names the independent record. Every pin reading below is the reading of record in
`p2-click-adapter-netlist.md`, which was made from these renders (200 dpi whole-sheet read, then the 600 dpi crop).

Totals over 4 files: **4 READ**, 0 unconfirmed, 0 decorative, 0 NOT READ.

| File | px | Class | What it shows | Reading | Witness / status |
|---|---|---|---|---|---|
| `sheet-full-200dpi.png` | 2339 x 1654 | schematic page render | The whole sheet: title "P2 mikroBUS Adapter"; "P2 EVAL Edge expansion socket (Dual)" with J100 and J101 (each "2x6 Socket"); "MikroE MikroBUS Socket" with J102 and J103; the orange note "If this adapter is plugged into the P2-EVAL top edge, then P2 MISO/MOSI are aligned with the mikroBUS MISO/MOSI"; title block (Parallax Inc., Part Number 64008, Revision A, Last Update 10 Aug 2020 (MM), CC BY-SA 4.0) | R | **READ.** The only render that shows J101 pins 11 and 12 (`5V_B`, `VIO_3V3_B`) and the title block; netlist J101 table and title-block rows. The four J101 no-connect marks (pins 7-10) are legible here |
| `crop-J100-p2-header-a-600dpi.png` | 1200 x 800 | crop | J100, header A: 1 Vss, 2 Vss, 3 IO+0, 4 IO+1, 5 IO+2, 6 IO+3, 7 IO+4, 8 IO+5, 9 IO+6, 10 IO+7, 11 5V_A, 12 VIO_3V3_A | R | **READ.** Agrees with `sheet-full-200dpi.png` and the netlist J100 table |
| `crop-J101-p2-header-b-600dpi.png` | 1200 x 750 | crop | Bottom of J100 (pins 11, 12) and J101, header B, pins 1-10: 1 Vss, 2 Vss, 3 IO+8, 4 IO+9, 5 IO+10, 6 IO+11, 7-10 no-connect (X) | R | **READ** for pins 1-10. The crop stops at pin 10; J101 pins 11 and 12 are read from `sheet-full-200dpi.png` only (one render) |
| `crop-J102-J103-mikrobus-600dpi.png` | 1500 x 800 | crop | J102: 8 AN IO+6, 7 RST IO+7, 6 CS IO+8, 5 SCK IO+9, 4 MISO IO+10, 3 MOSI IO+11, 2 +3.3V VIO_3V3_A, 1 GND Vss. J103: 8 PWM IO+5, 7 INT IO+4, 6 RX IO+3, 5 TX IO+2, 4 SCL IO+1, 3 SDA IO+0, 2 +5V 5V_A, 1 GND Vss | R | **READ.** Agrees with `sheet-full-200dpi.png` and the netlist J102 / J103 tables. TX and RX are net names only (G-022, Q-010) |

Consumer: `p2-click-adapter-netlist.md` (the reading of record) and, through it, the served
`hardware/addon-click-adapter.yaml` and `architecture/click_module_integration.yaml`. No file name in this folder is
referenced from `deliverables/`.
