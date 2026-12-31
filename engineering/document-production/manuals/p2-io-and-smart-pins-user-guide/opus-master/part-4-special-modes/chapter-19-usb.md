# Chapter 19: USB Host/Device {#ch19}

This chapter covers the USB smart pin mode P_USB_PAIR (%11011). The P2 provides hardware-assisted USB through smart pins, handling the differential signaling and timing while software manages the USB protocol stack.


## 19.1 USB Overview

### What the Smart Pin Provides

The USB mode handles the physical layer:

- Differential signaling (D+/D-)
- USB line state detection (J, K, SE0), with SE1 reported as an error
- The 1.5 kΩ and 15 kΩ resistors that USB signaling requires
- Bit-level timing for USB 1.1 speeds
- Output driver control

### What Software Must Provide

The USB protocol stack:

- Packet formatting and parsing
- Endpoint management
- Device enumeration
- Class-specific protocols (HID, CDC, Mass Storage, etc.)

### Complexity Warning

USB is a complex protocol. Building a complete USB stack from scratch requires:

- Deep understanding of USB specification
- Significant development time
- Extensive testing with various devices

**Recommendation:** Use existing USB libraries from Parallax or the P2 community rather than implementing from scratch.


## 19.2 Pin Configuration

### Pin Pair Requirement

USB requires an even/odd consecutive pin pair:

| Pin | Function |
|-----|----------|
| Even (e.g., 8) | DM (D-) |
| Odd (e.g., 9) | DP (D+) |

Valid pairs: 0/1, 2/3, 4/5, ..., 56/57, 58/59, 60/61, 62/63

### Basic Configuration

```spin2
CON
  USB_DM = 8                                    ' D- on even pin
  USB_DP = 9                                    ' D+ on odd pin (DM+1)
  USB_BOTH = USB_DM ADDPINS 1

PUB configure_usb_pins() | baud
  ' Configure BOTH pins of the pair with identical WRPIN D data
  PINFLOAT(USB_BOTH)
  WRPIN(USB_BOTH, P_USB_PAIR | P_OE)
  ' WXPIN on the LOWER pin sets USB mode + baud:
  '   D[15]=1 host / 0 device, D[14]=1 full-speed / 0 low-speed
  '   D[13:0]=baud fraction
  baud := (12_000_000 FRAC clkfreq) >> 16       ' full-speed 12 Mbps
  WXPIN(USB_DM, $4000 | baud)                   ' device, full-speed
  PINHIGH(USB_BOTH)
```

### Output Control

| WRPIN D Bit | Function |
|-------------|----------|
| D = %1_11011_0 | Output drive enabled (normal operation) |
| D = %0_11011_0 | Output drive disabled (sniffer mode) |

**Sniffer Mode:** Disables output drive to passively monitor USB traffic without affecting the bus.


## 19.3 USB Signaling

### Line States

USB uses differential signaling with specific line states:

| State | D+ | D- | Meaning |
|-------|----|----|---------|
| J | High | Low | Idle level (Full Speed) |
| K | Low | High | Opposite of J (Full Speed) |
| SE0 | Low | Low | End of Packet, Reset, Disconnect |
| SE1 | High | High | Invalid (error condition) |

J and K do not stand for 1 and 0. USB carries data as changes between them (NRZI coding), and the smart pin does the coding in both directions.

**Note:** J and K meanings swap for Low Speed vs Full Speed, because USB uses complementary (mirrored) line signaling. (This is a signaling-polarity difference tied to the speed setting, not a way to reassign the physical DP/DM pins.)

### USB Speeds

| Speed | Bit Rate | Supported |
|-------|----------|-----------|
| Low Speed (LS) | 1.5 Mbps | Yes |
| Full Speed (FS) | 12 Mbps | Yes |
| High Speed (HS) | 480 Mbps | No |

The P2 USB mode supports USB 1.1 speeds only.


## 19.4 Register Usage

### Overview

The USB mode uses the smart pin registers for configuration and data:

| Register | Function |
|----------|----------|
| X | USB configuration, set via WXPIN on the lower (even) pin: D[15]=1 host / 0 device, D[14]=1 full-speed / 0 low-speed, D[13:0]=baud rate as a 16-bit fraction of sysclk (target_Hz / clkfreq × $10000) |
| Y | Line-state and packet output, set via WYPIN to both pins (see table below) |
| Z | Receiver data + 16-bit status word, read via RDPIN/RQPIN on the lower pin (see bit layout below) |

**The lower (even/DM) pin does the work** — it takes the WXPIN and WYPIN values and returns the status word to RDPIN/RQPIN. The upper (odd/DP) pin contributes its IN flag, which paces transmission. It ignores the value of a WYPIN but is acknowledged by it, so **each WYPIN goes to both pins at once**: the lower pin takes the byte and the upper pin's IN is lowered. WXPIN **must** be issued on the lower pin to establish host/device, speed, and baud rate *before* raising DIR. (Source: *Parallax Propeller 2 Documentation v35 - Rev B/C*, USB host/device mode.)

#### Baud Rate — Worked Example

The baud field is a 16-bit fraction of the system clock whose top two bits must be zero, so **the bit rate must stay below ¼ of `clkfreq`**. That is a hardware constraint, not a convention — it falls straight out of the field's width. (Source: *P2 Hardware Manual*, 2022/11/01, §*USB Host/Device (%11011)*.)

For 12 Mbps (full-speed) at this chapter's 200 MHz clock:

```formula
baud_fraction = 12,000,000 / 200,000,000 × $10000 = $0F5C
```

Selecting host + full-speed (D[15]=1, D[14]=1, i.e. $C000) gives a WXPIN value of **$CF5C** (`$C000 | $0F5C`).

The arithmetic is the same at any clock: divide the target bit rate by `clkfreq`, multiply by $10000, and confirm the result still fits in 14 bits.

::: caution
**Clearing the ÷4 rule is not the same as having enough clock.** The ¼-`clkfreq` ceiling is the only sysclk dependency any Parallax source states for this mode, and full speed clears it on every clock above 48 MHz. But that is a bound on the *baud generator* — it says nothing about how reliably the line itself signals at that rate, and no published source settles what full-speed work needs in practice. So treat a low clock as untested rather than as supported: run with real margin (this chapter uses 200 MHz throughout), and if a design must go slower, prove the link on hardware before depending on it.
:::

#### Y Register — Line States and Packet Output (WYPIN)

Write these with WYPIN to both pins to drive a line state or start a packet:

| WYPIN D | Action |
|---------|--------|
| 0 | Output IDLE (host: a 15 kΩ pull-down on each pin; device: a 1.5 kΩ pull-up on one pin, the other floating) |
| 1 | Output SE0 (drive both DP and DM low) |
| 2 | Output K (drive the K state) |
| 3 | Output J (J state — like IDLE, but actively driven) |
| 4 | Output EOP (end-of-packet: SE0, SE0, J, then IDLE) |
| $80 | SOP — start-of-packet, then bytes, with automatic EOP when the buffer empties |

#### Z Register — Receiver Status Word

RDPIN/RQPIN on the lower pin returns a 16-bit status word (with `RDPIN ... WC`, the error flag also lands in C):

| Bit(s) | Meaning |
|--------|---------|
| [15:8] | Last byte received |
| [7] | Byte toggle — cleared on SOP, toggles on each byte received (use it to detect a *new* byte) |
| [6] | Error — cleared on SOP; set on bit-unstuff error, EOP with SE0 > 3 bits, or SE1 |
| [5] | EOP received — cleared on SOP, or after 7 bit periods of J or K |
| [4] | SOP received — cleared on EOP, or after 7 bit periods of J or K |
| [3] | Steady state — set after 7 bit periods of no change on J, K or SE0; cleared on any change. Normal on an idle bus, not an error |
| [2] | SE0 in (RESET) |
| [1] | K in (RESUME) |
| [0] | J in (IDLE) |

### IN Flag — Per-Pin Semantics

The two pins carry **different** IN meanings:

- **Upper (odd / DP) pin** — IN is low from the enable until the first write. After that it rises whenever the **two-level output buffer has room for another byte**. Read it with TESTP or PINREAD; a WYPIN to both pins lowers it again.
- **Lower (even / DM) pin** — IN rises on any **change in receiver status**; read the 16-bit status word with RDPIN/RQPIN.

After a lower-pin status change, IN will not rise again until acknowledged with one of WRPIN/WXPIN/WYPIN/RDPIN/AKPIN — so always acknowledge before waiting for the next event, or the event is missed.

### Sending a Packet

1. `WYPIN #$80` to both pins to emit SOP. Issue it without waiting for IN: IN is still low if this is the first write after the enable, and after an earlier packet has ended the buffer is empty.
2. Wait for the **upper pin's IN to be high**, then `WYPIN byte` to both pins to buffer the next byte. Repeat for each byte.
3. Stop sending bytes and the transmitter appends EOP automatically.
4. The packet is over when bit 2 (SE0 in) of the lower pin's status word goes high. The next WYPIN after that starts a new packet.

```spin2
PUB send_packet(data_ptr, count)
  ' SOP needs no wait: nothing written yet, or last packet over
  WYPIN(USB_BOTH, $80)                          ' SOP
  REPEAT count
    usb_write(BYTE[data_ptr++])
  ORG                                           ' EOP has begun when
.wait         rqpin     pr0, #USB_DM            ' status bit 2, SE0 in,
              testb     pr0, #2         wc      ' goes high
        if_nc jmp       #.wait
  END

PRI usb_write(value)
  REPEAT UNTIL PINREAD(USB_DP)                  ' Buffer has room
  WYPIN(USB_BOTH, value)                        ' Lower pin takes it,
                                                ' upper pin's IN drops
```

Writing only the lower pin breaks this pacing. The upper pin's IN would stay high from the first byte on, and every later wait would pass at once whether or not there was room.

After the first write, the wait applies to state changes as well as bytes, because all output is paced by the baud generator and a new state takes effect at the next bit period. The listing shows the order of operations. At full speed a byte lasts 8 bit periods, 133 clocks at 200 MHz, so a working driver does all of this in PASM2. The last wait is already in PASM2 because SE0 lasts only two bit periods, 33 clocks, and a slower loop could miss it and never end.

### Transmitter and Receiver Are Independent

TX and RX have separate state machines; only the baud generator is shared. Note that the **receiver also sees all local transmit output** — the pin's own transmitted bytes appear in the RX status stream, so software must account for that loopback.

::: caution
**The P2 chip has the USB signaling resistors built in; an FPGA-emulated P2 does not.** Only on an FPGA board are they fitted externally. See Appendix G (FPGA Board Differences) for the specifics.
:::

::: caution
**Transmit pacing tightens as the system clock rises.** Beyond the basic IN-flag handshake above, community USB drivers report that at higher `clkfreq` the transmit buffer must not be re-fed too soon, or bit-stuffed bits can be dropped — the safe inter-byte spacing scales with the system clock. Both the host driver (OBEX #4198) and the device driver (OBEX #4727) insert sysclk-proportional delays between output bytes to stay reliable. This is a community-observed behaviour; the exact mechanism is not described in the current silicon documentation, so tune the per-clock delay against the actual clock rather than treating any single value as a published figure.
:::


## 19.5 Host vs Device Mode

### Device Mode

As a USB device, the P2:

- Waits for host to initiate communication
- Responds to USB requests
- Provides endpoints for data transfer
- Simpler to implement than host mode

**Common device classes:**

- CDC (Virtual COM Port)
- HID (Keyboard, Mouse, Gamepad)
- Mass Storage

### Host Mode

As a USB host, the P2:

- Initiates all communication
- Enumerates and configures devices
- Must handle all connected device types

Bus power is a board responsibility, not a P2 one. A host port supplies 5V on VBUS, which the P2 cannot source — its I/O operates at 3.3V. The external supply and its current limiting are covered in §19.8.

**Host implementation is significantly more complex than device mode.**


## 19.6 Using USB Libraries

### Recommended Approach

Rather than implementing USB from scratch, use existing libraries:

**Parallax OBEX (Object Exchange)** — two community drivers are the natural starting points, one for each role:

- **USBnew** (OBEX #4198, by Wuerfel_21) — a USB **host** / HID-input driver: with the P2 acting as host, it reads keyboards, mice, and gamepads.
- **USB Human-Interface-Device Driver** (OBEX #4727, by Chris Gadd) — a USB **device** driver: the P2 presents itself as a HID peripheral to a host.

These are the community implementations to study and build from; review each against the application's requirements and test it before relying on it.

**P2 Forums:**

- Community-developed USB stacks
- Example implementations
- Troubleshooting support

### Example: Using a USB Library

```spin2
' This is pseudocode showing typical USB library usage
' Actual syntax depends on the specific library

OBJ
  usb : "usb_cdc"                               ' USB CDC library

PUB main()
  usb.start(USB_DM, USB_DP)                     ' Initialize USB

  REPEAT
    IF usb.rx_check()                           ' Data available?
      process_data(usb.rx())                    ' Read and process

    IF have_data_to_send()
      usb.tx(output_data)                       ' Send data
```


## 19.7 Basic USB Configuration Example

### Pin Setup

```{.spin2 caption="ch19-usb-device-config.spin2"}
CON
  _clkfreq = 200_000_000
  USB_DM = 8                          ' D-: an even pin
  USB_BOTH = USB_DM ADDPINS 1         ' D- and D+, the next pin up

  FULL_SPEED_HZ = 12_000_000
  FULL_SPEED_DEVICE = $4000           ' X: bit 15 = 0, device;
                                      ' bit 14 = 1, full speed
  STATUS_MASK = $FFFF                 ' The status word is 16 bits

PUB main()
  configure_usb()
  repeat
    if PINREAD(USB_DM)                ' The status has changed
      DEBUG("USB status: ", UHEX_(RDPIN(USB_DM) & STATUS_MASK))

PUB configure_usb() | baud
  PINFLOAT(USB_BOTH)                  ' Reset both pins
  WRPIN(USB_BOTH, P_USB_PAIR | P_OE)

  ' Mode and baud go to the lower pin only. The baud is a 16-bit
  ' fraction of the system clock.
  baud := (FULL_SPEED_HZ FRAC clkfreq) >> 16
  WXPIN(USB_DM, FULL_SPEED_DEVICE | baud)
  PINHIGH(USB_BOTH)                   ' Enable the pair
```

Once the pair is enabled in device mode, its built-in 1.5 kΩ pull-up tells a host that a device is attached, and the status words show the host's activity. The program answers nothing, so the host will not enumerate it. DEBUG output is far slower than the bus, and many status changes pass unseen between two reports.

### PASM2 Configuration

```pasm2
DAT           org

              ' Reset USB pins
              dirl      #USB_DM
              dirl      #USB_DP

              ' Configure USB mode on both pins (identical D data)
              wrpin     usb_mode, #USB_DM
              wrpin     usb_mode, #USB_DP
              ' Set USB mode + baud on lower pin only
              wxpin     usb_cfg, #USB_DM

              ' Enable USB pair
              dirh      #USB_DM
              dirh      #USB_DP

              ' Monitor for USB events
.loop
              testp     #USB_DM wc              ' Check IN flag
        if_c  call      #handle_usb_event

              jmp       #.loop

handle_usb_event
              rdpin     usb_data, #USB_DM       ' Read USB data/status
              ' Process USB event...
              ret

usb_mode      long      P_USB_PAIR | P_OE
usb_cfg       long      $4000 | ($10000 * 12 / 200)  ' device FS @ 200MHz
usb_data      res       1
```


## 19.8 Hardware Considerations

### External Components

USB host mode requires:

- 5V power supply for VBUS
- Current limiting for protection

The 15 kΩ pull-downs a host needs on D+ and D- are built into the smart pins and act in host IDLE. No external ones are fitted.

**Where the 5V comes from on a P2 Edge board.** The Edge breakout boards do carry 5V to the I/O headers, which is worth being precise about because it is easy to read as the P2 supplying it. It is not: each 8-pin accessory header provides two grounds, a Vxx pin carrying 3.3V from that group's LDO regulator, and *optionally* 5V passed **straight through from the board's power jack**. Two consequences for a host design:

- **Two headers have no 5V routed at all — P24–P31 and P56–P63.** A host built on a pin pair in either of those banks must take VBUS from elsewhere on the board.
- **The header 5V is the input supply, not a port rail.** It arrives unregulated by the board and with no current limit, so the current limiting listed above remains the design's responsibility.

*(P2 Edge Mini Breakout Board #64019, P2 Edge Breakout Board #64029, and P2 Edge Module Breadboard #64020 product guides. On the Breadboard the header 5V is additionally gated by the ACC ON/OFF shunt.)*

USB device mode requires neither resistors nor level shifting on D+/D-:

- The 1.5 kΩ pull-up on D+ (Full Speed) or D- (Low Speed) is built in, and D[14] of the WXPIN value selects which pin gets it
- The P2's I/O is 3.3V, which matches USB low/full-speed signaling (only VBUS is 5V)

### Pin Selection

Choose USB pins based on:

- Physical proximity to USB connector
- Trace length matching for differential pair
- Isolation from noisy digital signals


## 19.9 Limitations

### What P2 USB Cannot Do

- USB 2.0 High Speed (480 Mbps)
- USB 3.x SuperSpeed
- Isochronous transfers with guaranteed timing (challenging)

### Clock Requirements

The baud field is a 16-bit fraction of `clkfreq` with its top two bits forced to zero, so the bit rate must stay below `clkfreq`/4 — full speed (12 Mbps) therefore needs a clock above 48 MHz. That ceiling is the only sysclk dependency the P2 documentation states; how much *more* clock reliable full-speed signaling wants is not published. See §19.4.

### Software Requirements

Implementing USB requires:

- Precise timing for packet handling
- State machine for USB protocol
- Buffer management for endpoints
- Error handling and recovery

**Development time:** Expect weeks to months for a robust USB implementation.


## 19.10 Quick Reference

### Mode Constant

| Constant | Value | Description |
|----------|-------|-------------|
| P_USB_PAIR | %11011 | USB differential pair mode |

### Pin Requirements

- Even/odd consecutive pins
- Even pin = DM (D-)
- Odd pin = DP (D+)
- Both pins must be enabled (DIRH)

### Configuration Pattern

```spin2
both := even_pin ADDPINS 1                ' DM and DP
PINFLOAT(both)
WRPIN(both, P_USB_PAIR | P_OE)            ' Identical D data
' Device, full-speed: lower pin only
WXPIN(even_pin, $4000 | ((12_000_000 FRAC clkfreq) >> 16))
PINHIGH(both)                             ' Enable DM and DP
```

### Key Points

- Smart pin handles physical layer signaling
- Software must implement full USB protocol stack
- Use existing libraries when possible
- WXPIN goes to the lower pin, WYPIN to both pins
- The USB signaling resistors are built in
- Supports USB 1.1 Full Speed and Low Speed only
- Bit rate must stay below `clkfreq`/4 — full speed needs a clock above 48 MHz (§19.4)
- OUT signals are overridden by USB mode
- Limited official documentation - community resources essential

```{=latex}
\enlargethispage{3\baselineskip}
```

### Resources

- Parallax P2 Forums: forums.parallax.com
- Parallax OBEX: obex.parallax.com
- USB Specification: usb.org
- P2 USB implementation examples from community members


*This chapter covered the USB smart pin mode. For a complete mode reference, see Appendix F.*
