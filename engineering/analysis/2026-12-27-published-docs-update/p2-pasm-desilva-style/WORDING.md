# deSilva tutorial: three mistakes fixed in released text

These are the only changes kept from the voicing audit of 2026-12-28. The other 64 were put back as released.

## Chapter 6, Coming Up Next

**1. Before:** - Rotate points in three instructions

**After:** - Rotate points in four instructions

## Chapter 7, Coming Up Next

**2. Before:** CORDIC is unique to the Propeller 2 - most microcontrollers would need extensive software libraries to do what you just did in three instructions!

**After:** On a microcontroller with no CORDIC hardware, you'd be calling a software library to do what you just did in a handful of instructions!

## Chapter 13, LUT with the Streamer

**3. Before:** The streamer configuration for LUT reading is covered in detail in the Video and Audio manuals - but the key point is that your LUT becomes a 512-sample waveform buffer that plays automatically.

**After:** The streamer configuration for LUT reading is covered in detail in the *P2 Streamer Programming Guide* - but the key point is that your LUT becomes a 512-sample waveform buffer that plays automatically.
