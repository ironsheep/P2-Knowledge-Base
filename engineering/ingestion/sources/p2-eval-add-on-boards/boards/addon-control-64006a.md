# Control Add-on Board (#64006A)

**Part:** #64006A · **Series:** P2 Eval Add-on Boards (#64006) · **Source:** Product Guide v2.0 (1/12/2021), p.2
**Cross-edition:** identical wording in the older #64006-ES set edition (pin map + function unchanged). **Re-extracted 2026-11-10** (see *Re-extraction* below).

**Images:** `../assets/images-p2-eval-add-on-boards-2026-06-22/img-004.png` (labeled photo — buttons 4–7, LEDs 0–3, silk "CONTROL"; **corroborates the pin map**), `img-003.png` (secondary). See `image-catalog.md`.

## Function (verbatim, v2.0 p.2 — `../p2-eval-add-on-boards-text.txt:57-69`)
> The Control accessory board includes four push-buttons and four blue LEDs.
>
> The push-buttons allow simple digital input control of other circuits or processes. Each active-high push-button has a 470 Ω series resistor to allow the I/O pin to be driven low while the button is asserted.
>
> The LEDs are active-high and positioned next to each button. Each LED is controlled by its own independent I/O pin for flexibility.

The older edition carries the same three paragraphs word for word (`../p2-eval-add-on-boards-2020-edition-ocr-text.txt:43-47`).

**What the guide does and does not state.**
- States: each button is **active-high** (asserted = pressed); each button has a **470 Ω series resistor**; the stated purpose of that resistor is **to allow the I/O pin to be driven low while the button is asserted** — i.e. the P2 may drive the pin low as an output while the button is pressed, with the resistor limiting the current.
- Does **not** state: what the pin reads while the button is **released** (no pull-down, pull-up or float statement in either edition). Parallax's Rev A schematic of the set answers it (next section).

## Circuit (Accessory Set schematic Rev A, sheet 6 "Control"; read 2026-12-22)
- Buttons: IO+4..IO+7, each through one 470 Ω element of RN602 to a tactile switch (S601..S604) whose other side is VIO_3V3. Nothing else is on the pin, so **a released button leaves the pin undriven**: a program gives it a defined level with a weak low drive.
- LEDs: IO+0..IO+3, each through one 470 Ω element of RN601 to a blue LED (D601..D604), then ground.
- File, title block and scope: `../p2-eval-add-on-boards-complete-extraction-audit.md`, *Third source*.

## Pin map (I/O pin offsets 0–7 on the board's 2×6 header block — `../p2-eval-add-on-boards-text.txt:72-86`)
| I/O | Function (verbatim) |
|-----|---------------------|
| 0 | Blue LED with 470 Ω series resistor. Assert high to light. Use PWM for brightness control. |
| 1 | Blue LED with 470 Ω series resistor. Assert high to light. Use PWM for brightness control. |
| 2 | Blue LED with 470 Ω series resistor. Assert high to light. Use PWM for brightness control. |
| 3 | Blue LED with 470 Ω series resistor. Assert high to light. Use PWM for brightness control. |
| 4 | Tactile push switch with 470 Ω series resistor, active high. |
| 5 | Tactile push switch with 470 Ω series resistor, active high. |
| 6 | Tactile push switch with 470 Ω series resistor, active high. |
| 7 | Tactile push switch with 470 Ω series resistor, active high. |

## Re-extraction (2026-11-10)
The 2026-06-22 capture paraphrased the button sentence as *"so the I/O pin **is driven low** while the button is asserted"*, which turns the guide's permission (the pin **may be driven** low) into a statement of the pin's level, and made the guide appear to contradict its own "active-high". Re-read against the v2.0 text layer, the rendered v2.0 page 2, the older edition's forced-OCR text and pages 2–3, and `img-004.png`. The Function section now quotes the guide verbatim. The pin map was unchanged in substance and is now verbatim too. The prior capture is archived locally at `../archive/addon-control-64006a.2026-06-22-capture.md` (git history also holds it).

## Notes
Shared form factor / power / mounting in the overview (`../complete-p2-eval-add-on-boards-reference.md`).
