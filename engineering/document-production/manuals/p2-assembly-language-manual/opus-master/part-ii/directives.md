# Assembler Directives

```{=latex}
\renewcommand{\thefigure}{D.\arabic{figure}}\setcounter{figure}{0}
```

Assembler directives control the assembly process itself. Unlike instructions that generate executable code, directives guide the assembler in organizing memory, reserving space, and verifying code constraints. Directives execute at assembly time, not runtime.

The P2 assembler provides 17 directives organized into eight functional categories: origin control, memory definition, size verification, variable-length data, alignment, code replication, space management, and inline assembly control.



## Origin Control Directives

Origin directives set the memory address where subsequent code or data will be assembled. The P2 distinguishes between cog RAM (0-$1FF), LUT RAM ($200-$3FF), and hub RAM addresses.

### The $ Symbol (Current Origin)

Within DAT blocks, the `$` symbol represents the current origin address:

- **In cog mode** (after ORG): `$` returns the current cog address in longs (0-$3FF)
- **In hub mode** (after ORGH): `$` returns the current hub address in bytes

```pasm2
DAT
        ORG     0
        ' $ = 0 (cog address 0)
        NOP
        ' $ = 1 (cog address 1)

        ORGH    $400
        ' $ = $400 (hub address $400)
        BYTE    0
        ' $ = $401 (hub address $401)
```

### Cog/LUT Memory Regions

| Address Range | Memory | Notes |
|---------------|--------|-------|
| $000 - $1EF | Cog RAM | General purpose registers |
| $1F0 - $1F7 | Cog RAM | Dual-purpose registers (IJMP/IRET 1-3, PA, PB) |
| $1F8 - $1FF | Cog RAM | Special-purpose registers (PTRA, PTRB, DIRA/B, OUTA/B, INA/B) |
| $200 - $3FF | LUT RAM | Lookup table / additional code space |

::: dirheader
### ORG {#org}
Set Origin

Sets assembly origin to a specific cog/LUT RAM address.
:::

Set the assembly origin to a specific cog or LUT RAM address. All subsequent instructions assemble starting from this address.

#### Syntax
```pasm2
        ORG                     ' Reset to cog address 0, limit $1F8
        ORG     address         ' Set cog address, default limit
        ORG     address, limit  ' Set cog address and limit
```

#### Parameters
| Parameter | Range | Description |
|-----------|-------|-------------|
| address | 0 to $3FF | Starting cog/LUT address (in longs; cog $000-$1FF, LUT $200-$3FF) |
| limit | 0 to $400 | Maximum address for FIT checking (optional) |

#### Auto-Limit Behavior

1. **Without parameters** (`ORG`):
   - Sets cog address to 0
   - Sets limit to $1F8 (standard cog RAM limit, before special registers)

2. **With address only** (`ORG address`):
   - Sets cog address to specified value
   - Auto-calculates limit:
     - If address < $200: limit = $200 (end of cog RAM, including the special registers)
     - If address >= $200: limit = $400 (LUT RAM boundary)

3. **With address and limit** (`ORG address, limit`):
   - Sets cog address and limit to specified values

#### Usage
Use ORG to position code or data at specific cog/LUT RAM addresses. This is used for creating interrupt vectors, placing time-critical code at optimal locations, organizing cog memory layout, or positioning code in LUT RAM.

#### Example
```pasm2
        ORG     0               ' Start at cog address 0
entry   jmp     #main           ' First instruction at address 0
main    jmp     #main           ' Program code

        ORGF    $100            ' Zero-fill up to cog address $100
table   long    1, 2, 3         ' Loads at cog address $100

        ORG     $200            ' Assemble for LUT RAM; loads nothing
lut_code
        MOV     PA, #0          ' LUT address $200
        RET                     ' LUT address $201
        FIT     $400            ' Verify fits in LUT
```

ORG sets only the address the code is assembled for; it moves and loads nothing. Code or data placed at a higher cog address needs `ORG 0` first and [ORGF](#orgf) up to that address, or a SETQ+RDLONG load. Code assembled at `ORG $200` is copied to LUT RAM with SETQ2+RDLONG before it is called, as in the split cog/LUT example under [FIT](#fit).

#### Restrictions

| Restriction | Error Message |
|-------------|--------------|
| Inside inline assembly | `ORG not allowed within inline assembly code` |
| Inside DITTO block | `ORG not allowed within a DITTO block` |
| Address > $400 | `Cog address exceeds $400 limit` |
| Cannot precede with symbol | `This directive cannot be preceded by a symbol` |

#### Notes
- ORG affects cog/LUT RAM addresses (range 0-$3FF)
- For hub RAM addresses, use ORGH
- To fill gaps between addresses with zeros, use ORGF
- ORG sets the address counter without generating any bytes
- A file's first DAT block starts in hub mode; a later DAT block continues in the mode the previous one left, so each block states its mode with ORG or ORGH

**Pitfall:** The default limit depends on the form: $1F8 after a bare ORG, $200 after `ORG 0`. Code that must stay below the special registers after an explicit address needs an explicit limit, such as `ORG 0, $1F8`.

#### Related Directives
- [ORGH](#orgh) — Set hub RAM origin
- [ORGF](#orgf) — Set origin with zero-fill
- [FIT](#fit) — Verify code fits within address limit



::: dirheader
### ORGF {#orgf}
Set Origin With Fill

Advances to specified address, filling with zeros.
:::

Set origin with fill—advance to specified address, filling intervening space with zeros. Unlike ORG which only sets the address counter, ORGF fills the gap between the current address and the target address with zero bytes.

#### Syntax
```pasm2
        ORGF    address
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| address | Target cog address to advance to (0-$3FF: cog $000-$1FF, LUT $200-$3FF; cog mode only), filling intervening space with zeros |

#### Usage
Use ORGF for contiguous binary output with guaranteed zero-filled gaps. ORGF starts data structures at exact addresses while maintaining a complete memory image. Used for interrupt vector tables, memory-mapped structures, and fixed-layout binary formats.

#### Example
```pasm2
DAT
        ORG     0
entry   jmp     #main
        ' ... some code ...
main    jmp     #main

        ORGF    $100            ' Fill with zeros up to address $100
table   long    1, 2, 3         ' Table starts exactly at $100

        ' Create fixed-size code block
        ORG     0
block_start
        ' ... code ...
        ORGF    block_start + 64   ' Ensure block is exactly 64 longs
block_end
```

#### Restrictions

| Restriction | Error Message |
|-------------|--------------|
| In ORGH mode | `ORGF is not allowed in ORGH mode` |
| Target < current | `Origin already exceeds target` |
| Target > limit | `Cog address exceeds limit` |
| Cannot precede with symbol | `This directive cannot be preceded by a symbol` |

#### Notes
- ORGF fills the gap with zero bytes/longs to reach the target address
- ORGF is only valid in cog mode (after ORG), not in hub mode
- Generates assembly error if target address is less than current address
- ORG only changes the address counter without filling
- Useful for creating fixed-layout binary structures
- Used for interrupt vector tables and memory-mapped structures
- No RES line precedes ORGF: RES adds nothing to the hub image, so the code after ORGF would load that many registers too low

**Pitfall:** ORGF only works in cog mode. Attempting to use ORGF after ORGH produces an error. For hub address gaps, use explicit BYTE or LONG declarations with zero values.

#### Related Directives
- [ORG](#org) — Set origin without fill
- [ORGH](#orgh) — Set hub RAM origin
- [FIT](#fit) — Verify code fits
- [RES](#res) — Reserve space without initialization



::: dirheader
### ORGH {#orgh}
Set Hub Origin

Sets assembly origin to a hub RAM address.
:::

Set the assembly origin to a hub RAM address. All subsequent code and data assemble for hub execution starting at the specified address.

#### Syntax
```pasm2
        ORGH                    ' Reset to current hub position (or $400)
        ORGH    address         ' Set hub address
        ORGH    address, limit  ' Set hub address and limit
```

#### Parameters
| Parameter | Range | Description |
|-----------|-------|-------------|
| address | $400 to $100000 (Spin2+PASM); 0 to $100000 (PASM-only) | Starting hub address (in bytes) |
| limit | address to $100000 | Maximum address for FIT checking (optional) |

#### Behavior by Context

1. **Without parameters** (`ORGH`):
   - In Spin2 objects: Sets hub address to $400 (after interpreter); §2.7.1 gives what this means for `##hubsymbol`
   - In PASM-only objects: Sets hub address to current object position
   - Sets limit to $100000 (1MB)

2. **With address only** (`ORGH address`):
   - Sets hub address to specified value
   - In PASM-only mode: Pads with zeros to reach the address
   - In Spin2 objects: The address is only the assembly origin, and the code and data are not loaded there; hub-exec code uses relative addressing (LOC gives data addresses)
   - Sets limit to $100000

3. **With address and limit** (`ORGH address, limit`):
   - Sets hub address and limit to specified values

#### Address Constraints

| Context | Minimum | Maximum |
|---------|---------|---------|
| Spin2 objects | $400 | $100000 |
| PASM-only objects | 0 | $100000 |

#### Usage
Use ORGH when switching from cog-exec code to hub-exec code, or when defining data that resides in hub RAM. A file's first DAT block starts in hub mode; later blocks continue in the previous mode. Use ORGH to explicitly set hub addresses or to switch back to hub mode after using ORG.

#### Example

This fragment is for a PASM-only file, where the origins are the load addresses.

```pasm2
        ORGH    $400            ' Start at hub address $400
        ' Hub-exec code here

        ORGH                    ' Continue at the current hub address

        ORGH    $1000           ' Start at hub address $1000
hubData LONG    $DEADBEEF       ' Hub address $1000
        LONG    $CAFEBABE       ' Hub address $1004

        ORGH    $2000, $2800    ' Hub from $2000 to $2800 limit
        BYTE    0[1024]         ' 1KB of data
        FIT     $2800           ' Verify fits within limit
```

#### Mode Switching

A DAT block can switch between cog and hub modes multiple times:

```pasm2
DAT
        ORGH                    ' Hub mode: bytecode tables
dispatch_table
        WORD    @routine1
        WORD    @routine2
        ALIGNL

        ORG     0               ' cog mode: a cog image
routine1
        MOV     PA, #1
        RET
routine2
        MOV     PA, #2
        RET

        ORGH                    ' Back to hub mode
hub_data
        LONG    $12345678
```

#### Restrictions

| Restriction | Error Message |
|-------------|--------------|
| Inside inline assembly | `ORGH not allowed within inline assembly code` |
| Inside DITTO block | `ORGH not allowed within a DITTO block` |
| Address < $400 (Spin2) | `Hub address below $400 limit` |
| Address > $100000 | `Hub address exceeds $100000 ceiling` |
| Address decrease (PASM) | `Hub address cannot decrease` |
| Limit < address | `Hub address exceeds limit` |
| Cannot precede with symbol | `This directive cannot be preceded by a symbol` |

#### Notes
- ORGH sets hub RAM addresses for hub-exec code and hub data
- Default address is $400 if not specified (in Spin2 objects)
- Hub-exec code executes directly from hub RAM without loading into cog
- After ORGH, use ORG to switch to cog RAM addresses

**Tip:** In a Spin2 method and in a PASM-only file, `@label` gives the hub address of any label, regardless of whether that label is in cog or hub mode. In a Spin2 object's DAT block it gives the offset from the start of the object (§2.7.1).

#### Related Directives
- [ORG](#org) — Set cog RAM origin
- [ORGF](#orgf) — Set origin with fill
- [FIT](#fit) — Verify code fits within limit



## Memory Definition Directives

Memory definition directives allocate and initialize data in memory. Each directive specifies the size of data elements (byte, word, or long) and their initial values.

::: dirheader
### BYTE {#byte}
Declare Byte Data

Stores 8-bit values at the current address.
:::

Declare byte data in memory. Stores 8-bit values at the current address.

#### Syntax
```pasm2
[label] BYTE    value[, value...]
[label] BYTE    value[count]
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| value | 8-bit value or string literal |
| count | Repetition count (creates *count* copies of *value*) |

#### Usage
Use BYTE to define individual bytes, byte arrays, or strings. Each value occupies 1 byte, unless a size word precedes it. Strings are stored as individual bytes in sequence. BYTE provides no automatic alignment—data appears at the current address.

The repetition syntax `value[count]` creates multiple copies of the same value, useful for initializing buffers or padding.

#### Example
```pasm2
text    byte    "Hello P2", 0   ' String with null terminator
data    byte    $FF, $00, $55   ' Hex values
nums    byte    1, 2, 3, 4, 5   ' Decimal values
zeros   byte    0[256]          ' 256 zero bytes (buffer initialization)
pattern byte    $AA[16], $55[16] ' Alternating pattern: 16 $AA, then 16 $55
```

#### Notes
- Each value occupies 1 byte; a size word before a value changes the size of that one value (see [Inline Type Mixing](#inline-type-mixing))
- Strings are stored as individual bytes without alignment
- No automatic alignment—use ALIGNW or ALIGNL if needed
- Values outside 0-255 range (including negative values) are accepted and truncated to 8 bits
- The `[count]` syntax repeats the preceding value, useful for buffer initialization

#### Related Directives
- [WORD](#word) — Declare 16-bit word data
- [LONG](#long) — Declare 32-bit long data
- [BYTEFIT](#bytefit) — Declare byte data with range validation
- [RES](#res) — Reserve uninitialized space



::: dirheader
### LONG {#long}
Declare Long Data

Stores 32-bit values at the current address.
:::

Declare long data in memory. Stores 32-bit values at the current address.

#### Syntax
```pasm2
[label] LONG    value[, value...]
[label] LONG    value[count]
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| value | 32-bit value, expression, or address reference |
| count | Repetition count (creates *count* copies of *value*) |

#### Usage
Use LONG to define 32-bit integers, addresses, or any data requiring full 32-bit precision. Each value occupies 4 bytes, unless a size word precedes it. No automatic alignment—data packs sequentially; use ALIGNL before LONG if alignment is needed for optimal access efficiency.

The repetition syntax `value[count]` creates multiple copies of the same value, useful for initializing register buffers or lookup tables.

#### Example
```pasm2
counter long    0               ' Single long
table   long    $1234_5678      ' Hex value with underscores for readability
ptrs    long    @buf_head, @buf_tail  ' Object offsets in a Spin2 object
buffer  long    0[32]           ' 32 zero longs (128 bytes)
rates   long    160_000_000[8]  ' Eight entries, same value
```

#### Notes
- Each value occupies 4 bytes; a size word before a value changes the size of that one value
- In a Spin2 object, `@label` in LONG data is the label's offset from the start of the object; in a PASM-only file it is the hub address (§2.7.1)
- No automatic alignment—data packs sequentially; use ALIGNL if alignment needed
- Supports full 32-bit range (0 to $FFFFFFFF); negative values are accepted as two's complement
- Standard size for P2 registers and instructions
- The `[count]` syntax repeats the preceding value

#### Related Directives
- [BYTE](#byte) — Declare 8-bit byte data
- [WORD](#word) — Declare 16-bit word data
- [ALIGNL](#alignl) — Force long alignment
- [RES](#res) — Reserve uninitialized longs



::: dirheader
### WORD {#word}
Declare Word Data

Stores 16-bit values at the current address.
:::

Declare word data in memory. Stores 16-bit values at the current address.

#### Syntax
```pasm2
[label] WORD    value[, value...]
[label] WORD    value[count]
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| value | 16-bit value or expression |
| count | Repetition count (creates *count* copies of *value*) |

#### Usage
Use WORD to define 16-bit integers or data elements. Each value occupies 2 bytes, unless a size word precedes it. Data packs sequentially without automatic alignment—use ALIGNW if word alignment is needed for efficient access.

The repetition syntax `value[count]` creates multiple copies of the same value, useful for initializing tables or buffers.

#### Example
```pasm2
counts  word    1000, 2000, 3000    ' Decimal values
addr    word    @buffer             ' Offset or address (lower 16 bits)
zeros   word    0[64]               ' 64 zero words (128 bytes)
sine    word    $8000[256]          ' Init sine table with midpoints
```

#### Notes
- Each value occupies 2 bytes; a size word before a value changes the size of that one value
- In a Spin2 object, `@label` in WORD data is the label's offset from the start of the object; in a PASM-only file it is the hub address (§2.7.1)
- No automatic alignment—data packs sequentially; use ALIGNW if alignment needed
- Range: 0 to 65535 (unsigned)
- Values outside this range (including negative values) are accepted and truncated to 16 bits
- The `[count]` syntax repeats the preceding value

#### Related Directives
- [BYTE](#byte) — Declare 8-bit byte data
- [LONG](#long) — Declare 32-bit long data
- [WORDFIT](#wordfit) — Declare word data with range validation
- [ALIGNW](#alignw) — Force word alignment



::: dirheader
### FILE {#file}
Include Binary File

Includes raw binary file data at the current address.
:::

Include the contents of a binary file at the current assembly address. The raw bytes from the specified file are inserted directly into the assembled output.

#### Syntax
```pasm2
[label] FILE    "filename"
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| filename | Filename enclosed in double quotes (no path separators allowed) |

#### Filename Requirements

The filename must not contain path separator characters. The following characters are invalid in filenames:

| Character | Description |
|-----------|-------------|
| `/` | Forward slash |
| `:` | Colon |
| `*` | Asterisk |
| `?` | Question mark |
| `<` | Less than |
| `>` | Greater than |
| `|` | Pipe |

The compiler searches for the file in the following order:

1. **Current directory** — The directory containing the source file
2. **Library directory** — The compiler's built-in library location
3. **Include directories** — Directories specified via compiler options†

† *Include directory support varies by compiler. PNut_ts supports `-I` options; other P2 compilers may have different or no include directory mechanisms.*

#### Usage
Use FILE to embed binary resources directly into the program—font data, lookup tables, images, audio samples, or any pre-computed binary content. The file is read at assembly time and its raw bytes are inserted at the current address. A label preceding FILE becomes a byte pointer to the start of the included data.

FILE is only allowed in DAT blocks, not in inline PASM code within PUB or PRI methods.

#### Example
```pasm2
DAT
' Include a font file for VGA text display
font_data   file    "8x8_font.bin"      ' 2KB font bitmap
font_end                                 ' Label marks end for size calc

' Include pre-computed sine table
sine_table  file    "sine_256.dat"      ' 256-entry sine lookup

' Include raw image data
splash      file    "logo.raw"          ' Splash screen bitmap

' Calculate included file size at assembly time
            long    @font_end - @font_data  ' Store font size in bytes
```

#### Example: Text File Inclusion
```pasm2
DAT
' Include text file for display
text_data   file    "message.txt"
text_end

PUB ShowText() | ptr, len
    ptr := @text_data
    len := @text_end - @text_data
    ' Process text bytes...
```

#### Notes
- FILE reads the file at assembly time—the file must exist during compilation
- File contents are included as raw bytes without modification
- A label before FILE provides a byte-addressable pointer to the data
- Place a label after the FILE directive to calculate the included file's size
- FILE is only allowed in DAT blocks (not in inline PASM code)
- Filename case-matching follows the host OS filesystem (case-insensitive on Windows; case-sensitive on Linux and case-sensitive macOS volumes)
- Common uses: fonts, lookup tables, images, audio samples, pre-computed data

#### Related Directives
- [BYTE](#byte) — Declare individual byte data
- [LONG](#long) — Declare long data
- [ORGH](#orgh) — Set hub origin (FILE data resides in hub RAM)



### Inline Type Mixing {#inline-type-mixing}

BYTE, WORD, and LONG declarations can be mixed within a single data block to create packed data structures. The size word that begins a line sets the size of its values. A size word inside the line applies only to the one value after it, and the values that follow return to the line's size. In `byte 1, word 500, 600`, the value 600 is a byte and is truncated to $58.

#### Example: Protocol Packet Header
```pasm2
DAT
' Packet header: 1-byte type, 2-byte length, 4-byte timestamp
packet_hdr
        byte    $01             ' Packet type (1 byte)
        word    $0100           ' Length field (2 bytes)
        long    0               ' Timestamp placeholder (4 bytes)
```

#### Example: Mixed Data Block
```pasm2
DAT
' Sensor configuration block with mixed sizes
sensor_cfg
        byte    $42             ' Sensor ID
        byte    $03             ' Channel count
        word    1000            ' Sample rate (Hz)
        long    @callback       ' Callback offset (see LONG notes)
        byte    "SENS", 0       ' Name string with terminator
```

#### Notes
- Data elements pack contiguously regardless of size
- No automatic padding is inserted between different-sized elements
- Use ALIGNW or ALIGNL when subsequent access requires alignment
- This technique is useful for protocol buffers, hardware register layouts, and memory-mapped structures

For Spin2-declared structures (STRUCT) accessed from PASM2, refer to the *Spin2 Language Documentation* for structure memory layout and the SIZEOF() operator.



## Size Verification Directives

Size verification directives provide compile-time checking that values fit within specified bit ranges. These directives generate assembly errors when constraints are violated, catching overflow errors before runtime.

::: dirheader
### BYTEFIT {#bytefit}
Declare Byte Data With Range Validation

Stores byte values with compile-time range checking.
:::

Declare byte data with compile-time range validation. Works identically to BYTE for storage, but generates an assembly error if any value exceeds the valid byte range. This catches potential truncation errors during compilation.

#### Syntax
```pasm2
[label] BYTEFIT  value [, value...]
[label] BYTEFIT  value[count]
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| value | Constant value or expression that must fit in byte range |
| count | Repetition count (creates *count* copies of *value*) |

#### Valid Range

| Representation | Minimum | Maximum |
|----------------|---------|---------|
| Hexadecimal | -$80 | $FF |
| Decimal (signed) | -128 | 127 |
| Decimal (unsigned) | 0 | 255 |

The combined range allows both signed (-128 to +127) and unsigned (0 to 255) byte values.

#### Usage
Use BYTEFIT instead of BYTE for compile-time verification that values fit in 8 bits. BYTEFIT catches overflow errors during assembly rather than silently truncating values. Useful when values come from calculations or changeable constants.

#### Example
```pasm2
DAT
' Valid BYTEFIT values
byteData    BYTEFIT   -$80              ' Minimum signed value: -128
            BYTEFIT   $FF               ' Maximum unsigned value: 255
            BYTEFIT   0, 100, 200, 255  ' Multiple values
            BYTEFIT   -128, -1, 0, 127  ' Signed values
            BYTEFIT   0[100]            ' 100 bytes of value 0

' Lookup table with validation
gammaTable  BYTEFIT   0, 1, 2, 3, 4, 5, 7, 9, 12, 15
            BYTEFIT   18, 22, 27, 32, 38, 44, 51, 58

' The following would cause compile errors:
'           BYTEFIT   256               ' ERROR: 256 > 255
'           BYTEFIT   -129              ' ERROR: -129 < -128
```

#### Error Message
When values exceed the valid range, the compiler produces:
```
BYTEFIT values must range from -$80 to $FF
```

#### Notes
- Compile-time validation only—no runtime overhead
- Storage is identical to BYTE (8 bits per value)
- Unlike BYTE, does not silently truncate out-of-range values
- Useful for lookup tables, configuration data, and calculated offsets
- Allowed in DAT blocks and inline PASM

#### Related Directives
- [WORDFIT](#wordfit) — Declare word data with range validation
- [BYTE](#byte) — Declare byte data (no range checking)



::: dirheader
### WORDFIT {#wordfit}
Declare Word Data With Range Validation

Stores word values with compile-time range checking.
:::

Declare word data with compile-time range validation. Works identically to WORD for storage, but generates an assembly error if any value exceeds the valid word range. This catches potential truncation errors during compilation.

#### Syntax
```pasm2
[label] WORDFIT  value [, value...]
[label] WORDFIT  value[count]
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| value | Constant value or expression that must fit in word range |
| count | Repetition count (creates *count* copies of *value*) |

#### Valid Range

| Representation | Minimum | Maximum |
|----------------|---------|---------|
| Hexadecimal | -$8000 | $FFFF |
| Decimal (signed) | -32768 | 32767 |
| Decimal (unsigned) | 0 | 65535 |

The combined range allows both signed (-32768 to +32767) and unsigned (0 to 65535) word values.

#### Usage
Use WORDFIT instead of WORD for compile-time verification that values fit in 16 bits. WORDFIT catches overflow errors during assembly rather than silently truncating values. Useful when values come from calculations or changeable constants.

#### Example
```pasm2
DAT
' Valid WORDFIT values
wordData    WORDFIT   -$8000            ' Minimum signed value: -32768
            WORDFIT   $FFFF             ' Maximum unsigned value: 65535
            WORDFIT   1000, 30000       ' Multiple values
            WORDFIT   -32768, 0, 32767  ' Signed values
            WORDFIT   $ABCD[50]         ' 50 words of value $ABCD

' ADC calibration values
adcOffsets  WORDFIT   -1024, -512, 0, 512, 1024
adcGains    WORDFIT   32768, 33000, 32500, 32768

' The following would cause compile errors:
'           WORDFIT   65536             ' ERROR: 65536 > 65535
'           WORDFIT   -32769            ' ERROR: -32769 < -32768
```

#### Error Message
When values exceed the valid range, the compiler produces:
```
WORDFIT values must range from -$8000 to $FFFF
```

#### Notes
- Compile-time validation only—no runtime overhead
- Storage is identical to WORD (16 bits per value)
- Unlike WORD, does not silently truncate out-of-range values
- Useful for lookup tables, calibration data, and calculated offsets
- Allowed in DAT blocks and inline PASM

#### Related Directives
- [BYTEFIT](#bytefit) — Declare byte data with range validation
- [WORD](#word) — Declare word data (no range checking)



## Variable-Length Data Directives

Variable-length data directives emit values in the 1-to-4-byte format read by RFVAR and RFVARS. They suit a table of mostly small integers read in order by cog code.

::: dirheader
### FVAR and FVARS {#fvar}
Declare Variable-Length Data Values

Emits the next value in the 1-to-4-byte form read by RFVAR or RFVARS.
:::

Per-item size overrides for DAT data. FVAR emits the next value in the unsigned form read by [RFVAR](#rfvar); FVARS emits it in the signed form read by [RFVARS](#rfvars). Each follows a BYTE, WORD, or LONG and applies only to the one value after it.

#### Syntax
```pasm2
[label] size  [value,] FVAR value [, FVARS value...]
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| size | BYTE, WORD, or LONG; the size of the line's other values |
| value | Integer expression: a constant defined anywhere, or an earlier label |

#### Valid Range

| Override | Minimum | Maximum | Rule |
|----------|---------|---------|------|
| FVAR | 0 | $1FFF_FFFF | Bits 31..29 must be 0 |
| FVARS | -$1000_0000 | $0FFF_FFFF | Bits 31..28 must all be equal |

#### Encoding

The shortest encoding that holds the value is emitted, least-significant group first. In bytes 1 to 3, bit 7 set means another byte follows and bit 7 clear ends the value; bits 6..0 carry value bits. A fourth byte is always the last and carries all 8 of its bits.

| Bytes | Value Bits | FVAR Range | FVARS Range |
|:-----:|:----------:|:----------:|:-----------:|
| 1 | 7 | 0 to 127 | -64 to 63 |
| 2 | 14 | 128 to 16,383 | -8,192 to 8,191 |
| 3 | 21 | 16,384 to 2,097,151 | -1,048,576 to 1,048,575 |
| 4 | 29 | 2,097,152 to $1FFF_FFFF | -268,435,456 to 268,435,455 |

| Declaration | Bytes Emitted |
|-------------|---------------|
| FVAR 127 | $7F |
| FVAR 128 | $80 $01 |
| FVAR 300 | $AC $02 |
| FVAR 70_000 | $F0 $A2 $04 |
| FVAR $1FFF_FFFF | $FF $FF $FF $FF |
| FVARS -1 | $7F |
| FVARS 64 | $C0 $00 |
| FVARS -300 | $D4 $7D |
| FVARS -$1000_0000 | $80 $80 $80 $80 |

#### Example
```pasm2
DAT
' Every variable-length item needs its own FVAR or FVARS
table   byte    FVAR 300, FVAR 70_000          ' AC 02  F0 A2 04
deltas  byte    FVARS 1000, FVARS -3, FVARS 0  ' E8 07  7D  00
mixed   byte    1, FVAR 300, 2, FVARS -300, 3  ' 01  AC 02  02  D4 7D  03
```

#### Error Messages
A value outside its range produces:
```
FVAR/FVARS data is too big
```

A label defined later in the file produces:
```
Undefined symbol
```

#### Notes
- The emitted length is 1 to 4 bytes whatever the line's size, with no padding between data items
- In an ORG section, an instruction after the data starts on the next long, with zero bytes filling the gap
- A label on the line takes the line's declared type
- There is no [count] repeat, and floats are rejected
- Signed values are sized by their signed range, so FVARS 100 takes 2 bytes
- An FVAR item in a LONG line still emits 1 to 4 bytes, and long data after it is not realigned

**Pitfall:** The override does not persist. In `byte FVAR 300, 400`, the second value is a plain byte, and 400 is emitted as $90, truncated. Write `byte FVAR 300, FVAR 400`.

**Pitfall:** Nothing marks a stream as signed or unsigned. A value whose top value bit is 1 reads differently under RFVAR and RFVARS, with no error: $40 is 64 to RFVAR and -64 to RFVARS. FVAR pairs with RFVAR, and FVARS pairs with RFVARS.

#### Related Directives
- [BYTE](#byte) — Declare byte data
- [BYTEFIT](#bytefit) — Declare byte data with range validation

#### Related Instructions
- [RFVAR](#rfvar) — Read unsigned variable-length value from FIFO
- [RFVARS](#rfvars) — Read signed variable-length value from FIFO



## Alignment Directives

Alignment directives insert padding bytes to align the next data or instruction to specified boundaries. Use them when code requires data to begin on a word or long boundary.

::: dirheader
### ALIGNL {#alignl}
Align To Long Boundary

Inserts padding bytes for 4-byte alignment.
:::

Align to long boundary (4-byte alignment). Inserts zero bytes as needed to align the next data or instruction to a long boundary.

#### Syntax
```pasm2
DAT
  code_and_data_statements
  ALIGNL
  data_statements
```

**Result:** The next data element is long-aligned in hub RAM by emitting up to three bytes (each $00) prior.

- *code_and_data_statements* are leading program code and/or data.
- *data_statements* begin long-aligned in hub RAM.

#### Explanation

ALIGNL aligns the next data element to the beginning of the next long of hub RAM. ALIGNL is important to use when code requires certain data to begin on a long boundary (for access convenience and speed).

ALIGNL is only allowed in DAT blocks, not in in-line PASM.

#### Example

The following creates a data table of a byte ($11), a word ($BBAA), and a long ($44332211) meant for access from hub RAM.

```pasm2
DAT
    T1      byte    $11
    T2      word    $BBAA
            long    $44332211
```

This data is emitted into the hub memory image as shown below. The actual starting address depends on preceding code and data; the relative layout remains constant. The L#, W#, and B# labels denote contiguous long, word, and byte boundaries. Note that P2 is little-endian, so the word $BBAA stores as bytes $AA, $BB and the long $44332211 stores as bytes $11, $22, $33, $44 in memory order.

```{=latex}
\AlignLBeforeDiagram
```

::: {.figurecaption #fig:alignl-before}
Memory Layout Before ALIGNL
:::

Notice how each data element packs immediately after the previous one without any automatic padding or alignment. The word at T2 starts at byte offset 1 (misaligned), and the long starts at byte offset 3 (also misaligned). If the code that is meant to access Table T2 expects it to align with a long boundary (i.e. for convenient long-sized access or pointer alignment), the ALIGNL directive achieves this, as follows.

```pasm2
DAT
    T1      byte    $11

            ALIGNL
    T2      word    $BBAA
            long    $44332211
```

In comparison, this data will be emitted as follows:

```{=latex}
\AlignLAfterDiagram
```

::: {.figurecaption #fig:alignl-after}
Memory Layout After ALIGNL
:::

In this case, the ALIGNL directive causes three zero ($00) bytes to emit after Table T1 to pad and align the start of Table T2 to the boundary of L1. After T2, the word and long pack sequentially—the long at offset 6 is still misaligned. To long-align the long as well, another ALIGNL would be needed before it.

#### Notes
- Inserts 0-3 bytes of padding as needed to reach next 4-byte boundary
- No effect if already on a long boundary
- A word or long that crosses a hub long boundary is not atomic: another cog can read it half old and half new. Longs shared between cogs stay long-aligned or are guarded by a lock. For words, `ALIGNW` is enough.

#### Related Directives
- [ALIGNW](#alignw) — Align to word boundary
- [LONG](#long) — Declare long data
- [ORG](#org) — Set origin address



::: dirheader
### ALIGNW {#alignw}
Align To Word Boundary

Inserts padding bytes for 2-byte alignment.
:::

Align to word boundary (2-byte alignment). Inserts zero bytes as needed to align the next data or instruction to a word boundary.

#### Syntax
```pasm2
DAT
  code_and_data_statements
  ALIGNW
  data_statements
```

**Result:** The next data element is word-aligned in hub RAM by emitting zero or one byte ($00) prior.

- *code_and_data_statements* are leading program code and/or data.
- *data_statements* begin word-aligned in hub RAM.

#### Explanation

ALIGNW aligns the next data element to the beginning of the next word of hub RAM. ALIGNW is important to use when code requires certain data to begin on a word boundary (for access convenience and speed).

ALIGNW is only allowed in DAT blocks, not in in-line PASM.

#### Example

The following creates a data table of a byte ($11), two bytes ($AA, $BB), and a long ($44332211) meant for access from hub RAM.

```pasm2
DAT
    T1      byte    $11
    T2      byte    $AA, $BB
            long    $44332211
```

This data is emitted into the hub memory image as shown below. The actual starting address depends on preceding code and data; the relative layout remains constant. The L#, W#, and B# labels denote contiguous long, word, and byte boundaries. Note that P2 is little-endian, so the long $44332211 stores as bytes $11, $22, $33, $44 in memory order.

```{=latex}
\AlignWBeforeDiagram
```

::: {.figurecaption #fig:alignw-before}
Memory Layout Before ALIGNW
:::

Notice how each data element, regardless of size, is packed right next to the data before it. If the code that is meant to access Table T2 expects it to align with a word boundary (i.e. for convenient word-sized access), the ALIGNW directive achieves this, as follows.

```pasm2
DAT
    T1      byte    $11

            ALIGNW
    T2      byte    $AA, $BB
            long    $44332211
```

In comparison, this data will be emitted as follows:

```{=latex}
\AlignWAfterDiagram
```

::: {.figurecaption #fig:alignw-after}
Memory Layout After ALIGNW
:::

In this case, the ALIGNW directive causes one zero ($00) byte to emit after Table T1 to pad and align the start of Table T2 to the boundary of W1. This allows T2 to be accessed as a word-aligned address. Note that the long after T2 packs sequentially at offset 4—it happens to be long-aligned here only because T2 is exactly 2 bytes; this is coincidental, not automatic.

#### Notes
- Inserts 0-1 bytes of padding as needed to reach next 2-byte boundary
- Use when 16-bit data must begin on a word boundary
- No effect if already on a word boundary
- Word alignment keeps a word within one hub long, but a long can still cross a long boundary. A value that crosses one is not atomic: another cog can read it half old and half new. Longs shared between cogs stay long-aligned or are guarded by a lock.

#### Related Directives
- [ALIGNL](#alignl) — Align to long boundary
- [WORD](#word) — Declare word data
- [ORG](#org) — Set origin address



## Code Replication Directive

The code replication directive generates multiple copies of instruction or data blocks at compile time. Unlike runtime repetition (REP instruction), code replication expands during assembly, producing distinct instruction copies with optional iteration-based variation.

::: dirheader
### DITTO {#ditto}
Replicate Code/Data Block

Repeats a block of code or data with iteration index access.
:::

Replicate a block of instructions or data a specified number of times at compile time. The special `$$` symbol provides access to the current iteration index within the block.

#### Syntax
```pasm2
DAT
        DITTO   count           ' Start block, repeat count times
        ' ... code or data ...
        DITTO   END             ' End block
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| count | Number of iterations (0 or more); zero skips the block entirely |
| `$$` | Special symbol evaluating to current iteration index (0 to count-1) |

#### Usage
Use DITTO to generate repetitive code or data patterns without manual duplication. The `$$` symbol allows each iteration to produce different values based on the iteration index. DITTO works in DAT blocks and in inline PASM.

#### Example
```pasm2
{Spin2_v50}                     ' Required: must be the first line

CON
  NumChannels = 8
  BasePin = 16
  PinMode = 0                   ' WRPIN mode value
  PinX = 0                      ' WXPIN X value

DAT
        ORG     0

' Initialize 8 consecutive pins using DITTO
        DITTO   NumChannels
        DRVH    #BasePin + $$   ' Drive pins 16, 17, 18, ... 23 high
        DITTO   END

' Multi-instruction block per iteration
        DITTO   NumChannels
        WRPIN   ##PinMode, #BasePin + $$
        WXPIN   ##PinX, #BasePin + $$
        DRVL    #BasePin + $$
        DITTO   END

        JMP     #$              ' End of the code

' Generate indexed data table, placed after the code
        DITTO   4
        LONG    $$ * 100        ' Produces: 0, 100, 200, 300
        DITTO   END
```

#### Zero Count Behavior

When count is 0, the entire block is skipped with no output generated:

```pasm2
{Spin2_v50}

CON
  MotorCount = 0                ' No motors in this build

DAT
        DITTO   MotorCount      ' Block skipped entirely
        ' ... motor init code ...
        DITTO   END
```

#### Restrictions

| Restriction | Error Message |
|-------------|--------------|
| ORG inside DITTO | `ORG not allowed within a DITTO block` |
| ORGH inside DITTO | `ORGH not allowed within a DITTO block` |
| `$$` outside DITTO | `"$$" (DITTO index) is only allowed within a DITTO block, inside a DAT block` |
| DITTO inside DITTO | `Expected END` |
| Negative count | `DITTO count must be a positive integer or zero` |
| Missing END | `Expected DITTO END` |

#### Notes
- No symbols (labels) are allowed within the block, because symbols cannot be redefined; to branch within the block, use `$`-relative addressing: `TJZ x, #$+5` in cog or LUT code, where `$` counts instructions, and `TJZ x, #$+5*4` in ORGH code, where `$` is a byte address
- Labels may appear on the DITTO and DITTO END lines themselves
- Requires Spin2 v50 or later, via the {Spin2_v50} version directive at the start of the source file (first line, before any CON/DAT) — examples omitting it will not compile
- Works in cog, LUT, and ORGH (hub) modes
- `$$` can be used in any expression: `$$ * 2`, `1 << $$`, `BasePin + $$`
- Replication occurs at compile time—no runtime overhead
- Use constants for count to enable configuration: `DITTO NumChannels`
- Each iteration generates its own instructions/data with `$$` evaluated fresh

#### Related Directives
- REP instruction — Hardware-assisted runtime instruction repeat
- [ORG](#org) — Set origin address (not allowed inside DITTO)
- [ORGH](#orgh) — Set hub origin (not allowed inside DITTO)



## Space Management Directives

Space management directives control memory allocation and verify size constraints. FIT verifies that code fits within specified address limits, while RES reserves cog/LUT RAM space without initialization.

::: dirheader
### FIT {#fit}
Verify Code Fits

Generates error if current address exceeds limit.
:::

Verify at compile time that the current address has not exceeded a specified limit. FIT is a safety check that produces an error if code or data is too large.

#### Syntax
```pasm2
        FIT     limit           ' Verify current address <= limit
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| limit | Maximum address (in longs for cog mode, bytes for hub mode) |

#### Behavior by Mode

**In cog mode (after ORG):**

- `limit` is a long address (0 to $400)
- Error: `Cog address exceeds FIT limit`

**In hub mode (after ORGH):**

- `limit` is a byte address
- Error: `Hub address exceeds FIT limit`

#### Common Limit Values

| Limit | Meaning |
|-------|---------|
| `$1F0` | Below the dual-purpose registers ($1F0-$1F7) |
| `$1F8` | Below the fixed special registers (bare ORG limit) |
| `$200` | Full cog RAM |
| `$400` | Cog + LUT RAM |
| `496` | Decimal equivalent of $1F0 |

#### Usage
Use FIT to verify that code does not exceed available space. A cog started from hub RAM with COGINIT loads 504 longs ($000-$1F7), so code loaded that way is checked with `FIT $1F8`. FIT generates an assembly error if the current address exceeds the specified limit, catching size overflow during assembly rather than at runtime.

FIT does nothing if the limit is not exceeded—it is purely a compile-time check.

#### Example: Standard Cog Program
```pasm2
DAT
        ORG     0

entry   NOP                     ' ... main code ...
        JMP     #entry

vars    RES     10

        FIT     $1F0            ' Ensure user area only
```

#### Example: Split Cog/LUT Program

This example is for a PASM-only file, where `##@lut_code` is the hub address of the LUT code.

```pasm2
DAT
        ORG     0

        ' cog code: copy the LUT code into LUT RAM, then call it
        SETQ2   #lut_end - $200 - 1
        RDLONG  0, ##@lut_code
        MOV     PA, #1
        CALL    #lut_routine
        JMP     #$

        FIT     $1F8            ' Stay within the COGINIT load

        ORG     $200            ' LUT code
lut_code

lut_routine
        MOV     PB, #2
        RET
lut_end

        FIT     $400            ' Must fit in LUT
```

#### Example: Hub Data Table
```pasm2
DAT
        ORGH    $400

sinTable
        LONG    0[256]          ' Sine lookup table

        FIT     $800            ' Table must not exceed $800
```

#### Example: Calculated Limits
```pasm2
CON
  OVERLAY_END = $300

DAT
        ORG     0
        ' ... overlay code ...
        FIT     OVERLAY_END     ' Must fit before overlay area
```

#### Restrictions

| Restriction | Error |
|-------------|-------|
| Cannot have a preceding label | `This directive cannot be preceded by a symbol` |
| Address exceeds cog limit | `Cog address exceeds FIT limit` |
| Address exceeds hub limit | `Hub address exceeds FIT limit` |

#### Notes
- FIT generates an assembly error if the limit is exceeded
- Used for cog code size verification
- Registers $1F0-$1F7 are dual-purpose; the eight fixed special-purpose registers occupy $1F8-$1FF
- Use FIT $1F8 to ensure code does not overwrite the fixed special registers; use FIT $1F0 to also keep the dual-purpose registers ($1F0-$1F7) free
- FIT works in both cog mode and hub mode

**Tip:** Always add FIT after cog code to catch overflow early. It costs nothing at runtime and prevents hard-to-debug overwrites of special registers or adjacent code.

#### Related Directives
- [ORG](#org) — Set origin address
- [RES](#res) — Reserve space
- [ORGF](#orgf) — Fill to address



::: dirheader
### RES {#res}
Reserve Space

Allocates cog/LUT RAM without initialization.
:::

Reserve space in cog or LUT RAM without initializing. Allocates memory space but generates no object code.

#### Syntax
```pasm2
[label] RES     count           ' Reserve 'count' longs
[label] RES     0               ' Create label here, no space reserved
```

#### Parameters
| Parameter | Description |
|-----------|-------------|
| label | Symbol name for the reserved space (optional but typical) |
| count | Number of longs to reserve (can be 0) |

#### Key Characteristics

1. **Cog mode only** - RES only works after ORG, not in ORGH mode
2. **No Object Code** - RES advances the cog address counter but produces no bytes in the object file
3. **Uninitialized** - No value is emitted for the reserved space

#### Usage
Use RES to allocate variables and buffers in cog RAM without initializing them. This advances the address counter by the specified number of longs without generating any bytes in the binary. RES is only valid in cog/LUT RAM—hub RAM variables must use LONG with initial values or be allocated at runtime.

#### Example
```pasm2
DAT
        ORG     0

entry   MOV     temp, #100
        ADD     temp, value
        JMP     #$

value   LONG    25              ' Initialized data, ahead of the RES lines
temp    RES     1               ' Reserve 1 long for temporary variable
buffer  RES     16              ' Reserve 16 longs for buffer
```

#### Zero-Count Label (Alias Technique)

RES with a count of 0 creates a label at the current address without reserving any space. This technique creates aliases—multiple names for the same register:

```pasm2
DAT
        ORG     0

' Create aliases - both point to same register
ma      RES     0               ' ma is alias for x (RES 0 = no space)
x       RES     1               ' x occupies 1 long

' Both ma and x refer to the same cog address
```

**Tip:** Use RES 0 aliases to give meaningful names for overlapping register uses—for example, `float_a` and `int_x` can be aliases when the same register serves different purposes at different times.

#### RES vs LONG for Data

| Aspect | `RES count` | `LONG 0[count]` |
|--------|-------------|-----------------|
| Initializes memory | No | Yes (to 0) |
| Generates object code | No | Yes |
| Valid in ORGH mode | No | Yes |
| Use case | Cog working registers | Initialized data |

#### Working with Spin2 Structures

When reserving space for Spin2-declared structures, use the SIZEOF() operator to calculate the correct size in longs:

```pasm2
' Reserve space for a Spin2 structure (structure defined in CON block)
mystruct        RES     (SIZEOF(point) + 3) / 4 ' Longs for point, round up
```

The SIZEOF() operator returns the structure size in bytes, and RES counts longs. Structure members are packed with no padding, so the size need not be a multiple of 4; adding 3 before dividing by 4 rounds up. For complete documentation of Spin2 structures and the SIZEOF() operator, refer to the *Spin2 Language Documentation*.

#### Restrictions

| Restriction | Error Message |
|-------------|--------------|
| Used in ORGH mode | `RES is not allowed in ORGH mode` |
| Exceeds limit | `Cog address exceeds limit` |

#### Notes
- RES only reserves space in cog/LUT RAM (not hub RAM)
- No hub memory is allocated or affected
- Useful for variables and buffers that will be initialized at runtime
- Advances address counter by count longs without generating binary data
- Use LONG to declare initialized data in hub RAM
- SIZEOF() enables correct sizing when working with Spin2 structures
- The program image gives RES registers no values: each one is written before it is read
- RES lines follow all code and data of the program: an instruction or LONG placed after a RES gets a cog address higher than the register it is loaded into

**Pitfall:** RES cannot be used in hub mode (after ORGH). For hub-resident uninitialized buffers, use `LONG 0[count]` which does generate object code.

#### Related Directives
- [LONG](#long) — Declare initialized long data
- [ORG](#org) — Set origin address
- [FIT](#fit) — Verify space fits within limit



## Inline Assembly Directives

Inline assembly allows PASM2 code to be embedded directly within Spin2 PUB and PRI methods. The END directive marks the boundary where inline assembly ends and Spin2 code resumes.

::: dirheader
### END {#end}
End Inline Assembly

Terminates an inline assembly block within a Spin2 method.
:::

Terminate an inline assembly block and return to Spin2 execution. The compiler automatically inserts a RET instruction at the END location.

#### Syntax
```pasm2
PUB/PRI MethodName() | locals
  ' Spin2 code

  ORG                           ' Begin inline PASM (cog execution)
  ' ... PASM instructions ...
  END                           ' End inline PASM, implicit RET

  ' Spin2 code continues
```

#### Parameters

END takes no parameters. It must appear alone on its line.

#### Usage

Use END to mark the conclusion of an inline assembly block that began with ORG or ORGH within a PUB or PRI method. Inline assembly enables time-critical operations to execute at full PASM speed within Spin2 methods.

**ORG vs ORGH for Inline Assembly:**

| Directive | Execution Location | Speed | Address Space |
|-----------|-------------------|-------|---------------|
| ORG | Cog RAM | Fastest | $000-$11F (limited) |
| ORGH | Hub RAM | Fast | Larger |

An ORGH block runs in hub-exec mode, where RDFAST, WRFAST, FBLOCK, GETPTR, the RFxxxx and WFxxxx instructions, and streamer modes that use the FIFO are not available.

#### Example: Pin Toggle

```spin2
PUB FastToggle(pin)

  ORG                           ' Begin inline PASM (cog execution)
                DRVNOT  pin     ' Toggle the pin
  END                           ' End inline PASM, implicit RET

  ' Execution returns here
```

#### Example: I2C Start Sequence

```spin2
VAR
  long sclpin, sdapin, delay    ' Pins and timing, set elsewhere

PUB start() | scl, sda, tix

  longmove(@scl, @sclpin, 3)    ' Copy pins & timing to locals

  ORG
                DRVH    sda     ' SDA high
                DRVH    scl     ' SCL high
                WAITX   tix     ' Delay

                DRVL    sda     ' SDA low (start condition)
                WAITX   tix     ' Delay
                DRVL    scl     ' SCL low
                WAITX   tix     ' Delay
  END
```

#### Example: Local Variable Access

Inline PASM accesses local variables by name:

```spin2
PUB Example() | value, result

  value := 100

  ORG
                MOV     result, value    ' Read local variable
                ADD     result, #50      ' Modify
  END

  ' result now contains 150
```

#### Restrictions

| Restriction | Error Message |
|-------------|--------------|
| Missing END after ORG/ORGH in method | `Expected END` |
| ORG inside inline (nested) | `ORG not allowed within inline assembly code` |
| ORGH inside inline (nested) | `ORGH not allowed within inline assembly code` |
| ALIGNW/ALIGNL inside inline | `ALIGNW/ALIGNL not allowed within inline assembly code` |

#### END vs RET

| Aspect | END | RET instruction |
|--------|-----|-----------------|
| Purpose | End inline block | Return from PASM subroutine |
| Automatic RET | Compiler adds RET | Manual |
| Returns to | Spin2 code | PASM caller |
| Context | Inline assembly only | Any PASM code |

#### Notes
- END is only valid within inline assembly blocks (after ORG or ORGH in PUB/PRI methods)
- The compiler automatically inserts a RET instruction at the END location
- Inline assembly is limited in scope—complex PASM routines belong in DAT blocks
- Local variables declared in the method are accessible by name within inline PASM
- END does not apply to DAT blocks—DAT assembly has no explicit terminator
- Inline PASM may use up to **5 levels** of the cog's 8-level hardware stack for nested CALLs, including CALLs into hub RAM
- Within a method, a bare `ORG` defaults to start $000 and limit $120 — not the $1F8 DAT-block default — which is why the inline code area is $000..$11F

#### Variable vs Code Limits in Inline PASM

The Spin2 interpreter handles inline PASM in two separate copy operations:

1. The first 16 long variables (method parameters, result, and locals) are copied to cog registers `$1E0..$1EF`. **The 16-long limit applies to variables only — not to the PASM code itself.**
2. The PASM code is copied separately into cog registers starting at the ORG address (default `$000`).

With no multitasking in use, the inline code area is `$000..$11F` — 288 longs of code space, which is far more than the variable limit suggests.

#### Multitasking and Inline Code Space Overlap

When a cog uses Spin2 multitasking, the interpreter maintains a taskptr table in cog registers `$100..$11F`. The pointer of task *n*, the number TASKSPIN and TASKID use, is at `$11F` minus *n*: task 0 uses `$11F`, task 1 uses `$11E`, and task 31 uses `$100`. **This range is the upper portion of the inline-PASM code area** (`$000..$11F`) — multitasking and large inline-PASM blocks compete for the same space.

A task started with NEWTASK takes the lowest free task number, so a program that starts its tasks this way and runs fewer than 32 of them leaves the *lower* portion of `$100..$11F` free for inline code. A task started with a fixed task number uses its register wherever that falls. Plan inline-PASM size accordingly, or place large inline blocks in `ORGH` (hub-exec mode), where the FIFO restrictions above apply.

**Pitfall:** Programs using both inline PASM and multitasking can silently lose code space without compile-time warning. If an inline block compiles but behaves unexpectedly with multitasking enabled, suspect taskptr-table overlap and move the block to `ORGH`.

**Tip:** Keep inline assembly short and focused. For complex PASM routines, define them in a DAT block and launch with COGINIT or CALL from hub-exec code.

#### Related Directives
- [ORG](#org) — Set cog/LUT origin (begins inline block in methods)
- [ORGH](#orgh) — Set hub origin (begins hub-exec inline block)



## Summary

The P2 assembler's 17 directives provide complete control over memory layout and assembly constraints:

- **Origin Control**: ORG, ORGH, ORGF set assembly addresses
- **Memory Definition**: BYTE, WORD, LONG allocate and initialize data; FILE includes binary files
- **Size Verification**: BYTEFIT, WORDFIT declare data with compile-time range validation
- **Variable-Length Data**: FVAR, FVARS emit values in the form RFVAR and RFVARS read
- **Alignment**: ALIGNL, ALIGNW optimize memory access
- **Code Replication**: DITTO generates multiple copies of instruction/data blocks at compile time
- **Space Management**: RES, FIT control allocation and verify constraints
- **Inline Assembly**: END terminates inline PASM blocks within Spin2 methods

These directives execute at assembly time, shaping the binary output without affecting runtime execution.

