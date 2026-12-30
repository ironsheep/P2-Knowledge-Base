# Instructions: L

This section contains all PASM2 instructions beginning with the letter L.



::: instrheader
## LOC {#loc}
Load Address

[Branching and Flow Control](#branching-and-flow-control) - Loads an address into a pointer register (PA, PB, PTRA, or PTRB).
:::

**LOC**  *PA/PB/PTRA/PTRB, #A*\
**LOC**  *PA/PB/PTRA/PTRB, #\A*

**Operation:** `{PA/PB/PTRA/PTRB} = {12'b0, address[19:0]}` (R=1: address = PC + A; R=0: address = A)

**Result:** Address is loaded into the specified pointer register.

- PA, PB, PTRA, or PTRB is the destination pointer register.
- A is a 20-bit address value.
- The optional backslash (`\`) prefix forces absolute addressing (R=0). Without it, relative addressing is used (R=1), except across the cog/hub boundary (a hub label from cog code, or a cog label from hub code), where the assembler forces the absolute form.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 11101WW | RAA | AAAAAAAAA | AAAAAAAAA | --- | --- | PA/PB/PTRA/PTRB (per W) | 2 |


**Related:** [PA](#pa), [PB](#pb), [PTRA](#ptra), [PTRB](#ptrb), [CALLD](#calld), [CALLPA](#callpa), [CALLPB](#callpb)

**Explanation:**

LOC loads an address into one of the four pointer registers: PA, PB, PTRA, or PTRB. These pointer registers are used by various memory operations and call instructions.

The instruction supports two addressing modes, controlled by the R bit in the encoding. By default, LOC uses relative addressing (R=1), where the address is calculated as PC + A. PC is the address of the next instruction, and A counts longs in cog code and bytes in hub code. This allows position-independent code. To force absolute addressing (R=0), prefix the address with a backslash (`\`), making the address equal to A directly.

Across the cog/hub boundary the assembler forces the absolute form. In a Spin2 object the absolute value of a hub label is not its run-time address, so hub code loads the run-time address of its data with `LOC PA,#data_label` (or PB, PTRA, PTRB), without the backslash.

The WW field in the encoding selects which pointer register to load: 00 for PA, 01 for PB, 10 for PTRA, and 11 for PTRB. The address field A is 20 bits wide, providing access to the full hub memory space.

LOC is commonly used to set up pointer registers before memory operations, call sequences, or when establishing base addresses for data structures. The relative addressing mode is particularly useful for creating position-independent code blocks that can execute correctly regardless of where they are loaded in hub memory.



::: instrheader
## LOCKNEW {#locknew}
Allocate New Lock

[Cog Control and Locks](#cog-control-and-locks) - Requests an available lock from the hardware pool.
:::

**LOCKNEW**  *D*  **{WC}**

**Operation:** `D = LOCK number (0..15)`; `C = 1 if no LOCK available`

**Result:** D is written with an available lock number (0-15). With WC, C is cleared (0) if a lock was allocated, or set (1) if all locks are already allocated.

- D is a register where the allocated lock number is written.
- WC is an optional effect to update the C flag.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | C00 | DDDDDDDDD | 000000100 | No LOCK available | --- | D | 4...11 |


**Related:** [LOCKTRY](#locktry), [LOCKREL](#lockrel), [LOCKRET](#lockret)

**Explanation:**

LOCKNEW requests a lock from the P2's hardware lock pool. The P2 provides 16 hardware locks (numbered 0-15) for inter-cog synchronization and resource protection. LOCKNEW searches the lock pool for an available lock and, if one is found, returns its number in the D register.

If the WC effect is specified, the C flag is set (1) if no lock is available, or cleared (0) if a lock was successfully allocated. This allows the calling code to detect allocation failure and take appropriate action. When no lock is free, D is written with $F, with or without WC, and $F is also lock 15's number, so only the C flag, written with WC, shows the failure.

Once a lock is allocated with LOCKNEW, it remains assigned until explicitly returned to the pool with LOCKRET. The allocated lock can then be used with LOCKTRY to acquire exclusive access and LOCKREL to release it. This allocation-try-release-return pattern manages locks across multi-cog systems.

LOCKNEW is essential for dynamic lock allocation in systems where the number of required locks is not known at compile time, or where locks are allocated and deallocated as resources are created and destroyed. A cog may allocate more than one lock, and an allocated lock's number may be shared with other cogs so that they can use LOCKTRY and LOCKREL. The instruction takes 4 to 11 clock cycles.



::: instrheader
## LOCKREL {#lockrel}
Release Lock

[Cog Control and Locks](#cog-control-and-locks) - Releases a lock for other cogs to acquire.
:::

**LOCKREL**  *{#}D*  **{WC}**

**Operation:** release LOCK D[3:0] if this cog holds it; if reg + WC: `D = owner cog id`, `C = 1 if the lock is taken`

**Result:** The lock specified by D[3:0] is released for other cogs to acquire.

- D is a register or 4-bit literal (0-15) specifying the lock number to release.
- When D is a register and WC is specified, D is written with the cog ID of the lock's current owner (if it is held) or last owner (if it is released), and C is set (1) if the lock is taken.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | C0L | DDDDDDDDD | 000000111 | LOCK status | --- | D (reg + WC only) | 2...9, +2 if result |


**Related:** [LOCKTRY](#locktry), [LOCKNEW](#locknew), [LOCKRET](#lockret), [COGID](#cogid)

**Explanation:**

LOCKREL releases a lock that was previously acquired with LOCKTRY, making it available for other cogs to acquire. The lock to release is specified by the lower 4 bits of D (D[3:0]), allowing lock numbers 0 through 15.

LOCKREL can also be used to query the current lock status. When the WC effect is specified, C indicates whether the lock is currently taken (1) or not (0). If D is a register (not an immediate), it is also written with the cog ID of the lock's current owner (if the lock is held) or last owner (if it is released). The query is not passive: if the cog executing LOCKREL is also the cog holding the lock, the normal LOCKREL behavior still takes place and the lock is released. The holder's own LOCKREL WC gives C = 0, so C = 0 does not show that this LOCKREL released anything. Because the WC form overwrites a register D with a cog ID, a query is made with a copy of the lock number.

Only the cog holding a lock can release it. LOCKREL executed by a cog that does not hold the lock does not release it and has no effect on lock state, so the instruction is safe to issue on an error path without first checking ownership — but a cog cannot use LOCKREL to recover a lock stranded by another cog. LOCKRET does that: any cog may return an allocated lock to the pool, even one it did not allocate.

Proper lock management requires that every LOCKTRY that successfully acquires a lock is balanced with a corresponding LOCKREL. Failure to release locks leads to deadlocks and resource starvation. The instruction completes in 2 to 9 clock cycles, with an additional 2 cycles if the result is written back to D.



::: instrheader
## LOCKRET {#lockret}
Return Lock To Pool

[Cog Control and Locks](#cog-control-and-locks) - Returns a lock to the pool for reallocation by LOCKNEW.
:::

**LOCKRET**  *{#}D*

**Result:** The lock specified by D[3:0] is returned to the pool and becomes available for LOCKNEW.

- D is a register or 4-bit literal (0-15) specifying the lock number to return.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | 00L | DDDDDDDDD | 000000101 | --- | --- | --- | 2...9 |


**Related:** [LOCKNEW](#locknew), [LOCKTRY](#locktry), [LOCKREL](#lockrel)

**Explanation:**

LOCKRET returns a lock to the hardware lock pool, making it available for future allocation by LOCKNEW. This instruction completes the lifecycle of a dynamically allocated lock: first allocated with LOCKNEW, then used with LOCKTRY and LOCKREL for synchronization, and finally returned with LOCKRET when no longer needed.

The lock to return is specified by the lower 4 bits of D (D[3:0]), allowing lock numbers 0 through 15. Unlike LOCKREL, which only releases ownership of a lock while keeping it allocated, LOCKRET deallocates the lock entirely, allowing LOCKNEW to assign it to a different purpose.

LOCKRET should only be called on locks that are not currently held by any cog. Before returning a lock, ensure it has been released with LOCKREL. Returning a lock that is still held can cause synchronization failures in other cogs that may be waiting for or using that lock.

The proper pattern for dynamic lock usage is: LOCKNEW to allocate, LOCKTRY/LOCKREL for each critical section, and LOCKRET when the lock is no longer needed for any purpose. LOCKRET returns the lock to the pool of 16 hardware locks for reuse. The instruction completes in 2 to 9 clock cycles depending on hub access contention.



::: instrheader
## LOCKTRY {#locktry}
Try To Acquire Lock

[Cog Control and Locks](#cog-control-and-locks) - Attempts to acquire a lock using atomic test-and-set.
:::

**LOCKTRY**  *{#}D*  **{WC}**

**Operation:** try LOCK D[3:0]; `C = 1 if acquired`

**Result:** Attempts to acquire the lock specified by D[3:0]. The C flag indicates success.

- D is a register or 4-bit literal (0-15) specifying the lock number to acquire.
- WC is an optional effect to update the C flag.


| EEEE | Opcode | CZI | Dest | Src | C | Z | Result | Clks |
|:----:|:------:|:---:|:-:|:-:|:-:|:-:|:-------|:----:|
| EEEE | 1101011 | C0L | DDDDDDDDD | 000000110 | 1 if got LOCK | --- | --- | 2...9, +2 if result |


**Related:** [LOCKREL](#lockrel), [LOCKNEW](#locknew), [LOCKRET](#lockret), [COGID](#cogid)

**Explanation:**

LOCKTRY attempts to acquire a lock using an atomic test-and-set operation. The lock to acquire is specified by the lower 4 bits of D (D[3:0]), allowing lock numbers 0 through 15. The P2 provides 16 hardware locks for inter-cog synchronization and resource protection.

If the WC effect is specified, the C flag is set (1) if the lock was successfully acquired, or cleared (0) if it was not — either because another cog holds it, or because the lock number is not allocated. A hard-coded lock number that LOCKNEW never issued can never be taken, so a spin-wait on an unallocated lock loops forever. This non-blocking behavior allows the calling code to make immediate decisions: proceed with the protected operation if the lock was acquired, or take alternative action if it was not.

LOCKTRY implements the critical section entry point in the standard lock pattern: try to acquire the lock, and only proceed if successful. The lock must be released with LOCKREL when the critical section completes. LOCKTRY/LOCKREL bound the critical section so only the holding cog accesses the shared resource.

The instruction is non-blocking and returns immediately regardless of lock availability. For spin-lock behavior (waiting until the lock is acquired), LOCKTRY must be called repeatedly in a loop. Lock 15 is used by the Spin2 debugger: in a DEBUG build it is already allocated, and each cog takes it during its debug interrupts, so application code does not use it. Allocate lock numbers with LOCKNEW rather than hard-coding them. The instruction completes in 2 to 9 clock cycles, with an additional 2 cycles if a result is returned.



