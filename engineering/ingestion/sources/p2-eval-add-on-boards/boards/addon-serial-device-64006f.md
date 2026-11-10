# Serial Device Add-on Board (#64006F)

**Part:** #64006F · **Series:** P2 Eval Add-on Boards (#64006) · **Source:** Product Guide v2.0 (1/12/2021)
**Cross-edition:** identical in the 2020 #64006-ES set edition.

**Image:** `../assets/images-p2-eval-add-on-boards-2026-06-22/img-010.png` (twin microUSB photo). See `image-catalog.md`.

## Function
Two **microUSB-type** sockets, each with two activity LEDs — lets the Propeller 2 behave as up to **two
USB-type devices**, connecting to a USB host (computer or other USB-capable microcontroller). Two
user-controlled activity LEDs (**red + blue**) beside each microUSB socket.

## Pin map (I/O 0–7)
| I/O | Function |
|-----|----------|
| 0 | Blue LED, 1 kΩ series resistor. Assert high to light. |
| 1 | Red LED, 1 kΩ series resistor. Assert high to light. |
| 2 | Serial channel 1 : Data D− |
| 3 | Serial channel 1 : Data D+ |
| 4 | Serial channel 2 : Data D− |
| 5 | Serial channel 2 : Data D+ |
| 6 | Blue LED, 1 kΩ series resistor. Assert high to light. |
| 7 | Red LED, 1 kΩ series resistor. Assert high to light. |

> **Rev B 5V note — where the guide puts it.** The body note about the P2-ES Eval Board Rev B (shunt jumper across ACC HDR and 5V) sits in the **Serial Host** section only (`../p2-eval-add-on-boards-text.txt:113-115`; older edition `…-2020-edition-ocr-text.txt:70`). This Serial Device section carries no such note. The Revision History line for v1.1, in both editions, names the **Serial Device** board instead (`…-text.txt:405-407`; `…-ocr-text.txt:226`). The guide does not say which board the note was meant for; this extract does not decide it.
