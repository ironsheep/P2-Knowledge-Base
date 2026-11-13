# P-G rig review 2 (same reviewer as round 1): Visit 2 and Visit 3 after the round-1 changes

**Visit 2 (`test-evidence-trust-pg-usb-status-start.spin2`): NOT READY.** Two BLOCKING items (B4, B5) and one SHOULD FIX (SF8).
**Visit 3 (`test-evidence-trust-pg3-usb-d14.spin2`): NOT READY.** One BLOCKING item (B4) and one SHOULD FIX (SF8).

Every round-1 BLOCKING and SHOULD FIX item is fixed (table below). The two new BLOCKING items are:
- **B4** comes from the new SYNC: its 2,000-clock timeout turns the retry the builder designed into a lost run.
- **B5** is in G3's judging. It was present in round 0, and I missed it in round 1. B4 makes it likely to fire.

- **Rigs:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/`. `V2 S<n>` and `V3 S<n>` mean lines of the round-1 sources.
- **Builder's answer:** `pg-design.md` §8 (and §3, §7 as changed).
- **Build check:** `pnut-ts -d -l` v1.55.12 on copies in `/tmp/claude-1000/pg-review-2/` (scratch), exit 0 for both.
  - V2 `.bin` 29,134 bytes, sha256 `892e2743bb9aae2771cc6712ffcba53eeee1d19fe1b5f120ed500df8f2b6576a`.
  - V3 `.bin` 22,402 bytes, sha256 `a88d2f661e86f5f0123310e1a6e06c3a6209a9912efd1ea1d369b23e33bd3d4d`.
  - Both are byte-identical to the `.bin` files next to the sources and match the coordinator's figures.
- **Source check:** I diffed the round-0 copies (`/tmp/claude-1000/pg-review-1/`) against the round-1 copies, and read every changed hunk.
- **Listing check (V3 feeder):** I decoded every long from `$000C8` through `$0029F` (cog `$000`–`$075`).
  - **SYNC:** `SETSE1 #$41` = `$FD64_8220` (S = `$020` SETSE1, D = %001_000001, "pin 1 rises", SD:2255). Then `WYPIN #3,#$40`, `GETCT t_`, `AUGS`+`ADD t_,#2000`, `SETQ t_` = `$FD61_0828`, `WAITSE1 WC` = `$FD70_2824`, and `IF_C JMP` to cog `$4B` (`.rf`). On release: WYPIN, ALTS, MOV, then `DJNZ` to cog `$45` (`.p`).
  - **Stream:** `.p` is `WAITSE1` = `$FD60_2824`, WYPIN, ALTS, MOV, `DJNZ` −5 → `$45`, then `JMP` to `$4E` (`fe_hold`).
  - **Retry:** `.rf` is `CMP tries_,#3 WC` / `IF_C JMP` −22 → `$37` (`.rs`).
  - **V2** carries the same words (`$001F8` SETSE1, `$00210` WAITSE1 WC, `$0022C` WAITSE1).

## Round-1 findings

| Item | Status | Checked |
|---|---|---|
| B1 V3 `consts_ok()` | **Fixed** | Listing: `R_FTRAP` `$18` = 11 + 13, `R_SLATE` `$1A`, `R_STRM` `$1D`, `R_BUF` `$5D`, `REC_N` `$25D`. Each new like-with-like term holds from the DAT offsets: `p_hold_`−`p_kind_` = `$20` = 8×4; `m0_`−`flate_` = `$14` = 5×4; `abort_`−`flate_` = `$10`; `strm_`−`m0_` = `$20`; `st1_`−`slate_` = 8; images `$C8→$888→$1048`, `$7C0` each. V2's new terms hold too (`$1C`, `$28`, `$24`, `$20`, 8; images `$10C→$8CC→$108C`). Both programs now pass every term I evaluated. |
| B2 G5 bit time | **Fixed** | BIT TIME now comes from `sopspan` (V2 S1087-1091; V3 analyse): the hardware-timed SOP + `$A5 $5A` span. I re-derived the 15-run pattern from the NRZI: K1 J1 K1 J1 K1 J1 K3 J2 K1 J2 K2 J2 K3 J2 K1 = 24 bits, and run 19 is the EOP SE0. The share rounding needs no baud, so MOVED stays reachable. A stretch can no longer print MOVED. The STRT tolerance holds: with 12-bit holds spaced 33.3 samples, `2·rs2 − rs1 − rs3` ∈ {−1, 0, 1}, so a hold-length difference of 0 or ±2 half-samples passes; a stretch adds 5.6 (3932) or 10.3 (491) half-samples. But the new premises void too much: see SF8. |
| B3 FS write margin | **Fixed differently: method accepted, its SYNC timeout is not** | Ruling below. Steady stream: 12 clocks per value (WAITSE1 2 + WYPIN 2 + ALTS 2 + MOV 2 + DJNZ 4), and the write ends 2 clocks after the release. That beats the round-0 14-clock worst case by roughly 8 clocks plus the poll age. B4 is about the SYNC timeout. |
| SF1 G1 n1 | **Fixed** | V2 S1598-1630: n1 is out of `sd`, `hm` and `allclr`, and is printed as characterisation. |
| SF2 KNOWN WORDS | **Fixed** | V2 S1968-1979; V3 S1050-1061. |
| SF3 IDLE | **Fixed** | V2 S1949-1966; V3 S1030-1048. |
| SF4 RECEIVE codes | **Fixed** | V3 S1121-1161: `SX_NR` and `SX_INC` are distinct and printed separately. |
| SF5 SNIFFOK | **Fixed differently: accepted** | Ruling below. |
| SF6 G3 field named | **Fixed** | V2 S1800-1844: the differing fields are listed per arm. |
| SF7 [3] label | **Fixed** | V2 S523, S1762. |
| N1, N2, N6, N7, N10 | **Adopted** | TRAP on timeout (V2 S763-764, V3 S548-549); POS checks all 4 bytes; comments corrected; dead locals gone; record-B DP IN is on the PACING line. |
| N4, N5, N12 | **Not adopted. I accept the reasons.** | None of them is a defect in a reading. |

## Ruling on the B3 method

**Is "SETSE1 clears a pending flag" proved well enough?** Yes. It is documented (SD:2242: "SEn is cleared when matched 'SETSEn D/#' is called"), and the rig does not need to prove it in-run.
- **Where the rig relies on it.** Only on a retry, so that a rise from the previous try cannot release the next wait early. On the first try the cog is fresh and SE1 was never configured.
- **A second, undocumented premise.** Configuring a "rises" event while the DP IN is already high (it is stale-high from record B's J take) must not itself register a rise. No source states this. EF-020 measured edges on a pin that was low, and the C = 0 / C = 1 outcomes; it did not measure release latency, although the header and §8.1 say "EF-020 measured the release" (NOTE N14).
- **What either premise failing does.** It releases SYNC before the J's take. v0 is then written into a buffer that still holds the J (HM:1501 calls that an overflow).
  - Where v0 is J (G1, UNSTUFF, G2 K/SE0, G5), it is harmless.
  - Where v0 is K (G2 J cells), STREAM fails.
  - Where v0 is `$80` (HWP, G3), a lost SOP fails HWP or G3-POS loudly.
  - So this failure is caught by gates that already exist, and is never a false reading, **once B5 is fixed**. B5 is the one place where a single disturbed run becomes a verdict.
- **Recommendation (NOTE N15).** Record the SYNC release time per run (GETCT at the SYNC WYPIN, GETCT after `WAITSE1 WC`) and print its min/max per speed on the PACING line. At LS a genuine take lands 0–134 clocks after the WYPIN, whereas an early release would be a constant few clocks. That makes the cause readable if HWP ever fails.

**Does the SETQ timeout give a two-sided path?** In code, yes; in effect, no.
- **In code:** C = 0 (event first) leads to the stream. C = 1 (timeout first) leads to `.rf` → retry → `SYNC FAIL` after 3 tries. Both outcomes are EF-020's measured behaviours.
- **In effect, the C = 1 side cannot give back a readable run** at full speed, nor for G5 at low speed. See B4.

## Ruling on the SF5 gate

The new SNIFFOK reads: (W0 s1 or W0 s0 reads SE0 = %100 with J/K complementary, every repeat) and (the same for W3) and (some SNIFF cell decodes `$A5 $5A`, every repeat). It is at V3 S1071-1076, with `sline_ok` S1163 and `sdec_ok` S1176.

I traced the four transmit × receive worlds through `sline_ok`, `sdec_ok`, `sconv` and `rconv`:

| Transmit | Receive | sline_ok W0 / W3 | Some cell decodes | rconv(1) / rconv(0) | Verdict |
|---|---|---|---|---|---|
| EXCHANGED | FOLLOWS | yes / yes (complementary either way) | the matched cells | %10 / %01 | FOLLOWS |
| EXCHANGED | IGNORES (FS convention) | yes / yes | both settings on W0 and W2 | %10 / %10 | IGNORES |
| UNCHANGED | FOLLOWS | yes / yes | the s1 cells | %10 / %01 | FOLLOWS |
| UNCHANGED | IGNORES | yes / yes | all cells | %10 / %10 | IGNORES |

**FOLLOWS and IGNORES are each reachable whatever TRANSMIT reads.** The gate's positive part ("the sniffer can decode a packet") and its line-state part do not assume which way round the convention runs. The reverse of FOLLOWS (%01 / %10) reaches OTHER. Accepted.

The gate still rests on the PAD cells' c0 (`sconv` takes `cread(C_PAD0 + w, F_C0)`), so SF8 reaches RECEIVE too.

## New findings

### B4 — BLOCKING (V2 and V3): the 2,000-clock SYNC timeout makes the designed retry a lost run, and the run that is lost is the case the builder expects to occur

**Where:** `SYNC_CLK = 2_000` (V2 S321, V3 S227), used at V2 S2236-2240 and V3 S1487-1491. The builder's own trace is in §8.4: "If the take coincides with the acknowledge and no rising edge forms, the SETQ timeout releases with C = 1 → retry".

**What happens:**
- **How often a rise is lost.** The SYNC J is written by a WYPIN, which also acknowledges the DP IN, and IN drops 2 clocks later (SD:3847). If the boundary that takes the J falls inside those two clocks, the take's IN rise is absorbed by the acknowledge, so the rising-edge event never fires. That is my estimate: about 2 of every 16.67 clocks, roughly 1 run in 8 at 3932, and about 1.5 % at 491. The real rate is unmeasured.
- **How late a retried stream starts.** The retry starts ≥ 2,000 clocks after `tw0`, so the stream begins at about `T_GO + 2,350` (FS) or `T_GO + 3,750` (LS).
- **Which runs that loses (FS window 3,072 clocks):**
  - G1 n ≥ 4 runs off the end; the final J×12 is short, so STREAM fails, and n4 is a cell G1 needs.
  - UNSTUFF and G1 n3 are at the edge.
  - HWP and G3 get their EOP at or past the last sample.
  - G5 (75 bits) fails SOPS.
- **At LS (window 13,312):** G5 W2/W3 (1,600 + 2,134 + 10,011 > 13,312) fail SOPS.
- **What the log then says.** Each such run is unread. The PACING line counts it as a STREAM failure, which blames the write margin; no line counts retries.
- **Likely cost.** With NREP 3 and three needed G1 cells, a 1-in-8 loss rate makes the full-speed G1 answer unlikely. In V3, one retried W0 repeat fails PADKNOWN → all of G5 RIG FAIL. In V2, one retried W0/W3 repeat fails the G5 gate.
- **G3.** A retried EACH run produces B5's false DIFFERENT.

**Fix:**
1. Bound the SYNC wait per speed at about 4 bit periods (for example 70 clocks at 3932 and 540 at 491; carry it in the header like LEAD). A genuine take arrives within 1 bit plus the latencies, and a retried stream is then late by only about 5 bits, which every window holds.
2. Print the number of runs with tries > 1, and the SYNC FAILs, on each PACING line, so a lost-to-acknowledge sync is not reported as a STREAM failure.
3. Add the retry case to the §8.3 hand traces: a timeout, then a second try, and the run still reads.

### B5 — BLOCKING (V2): G3 prints DIFFERENT from a single EACH repeat; the EACH arms' own repeats are never required to agree

**Where:** V2 S1803-1824. A field is "comparable" when BOTH's three repeats agree (S1806-1810). Then **every read EACH run** is compared with BOTH's value, and any one mismatch sets `same := FALSE` and prints DIFFERENT (S1834-1844).

**Why it is BLOCKING:**
- The program's own REP rule (header and design §4.2: "a cell reads only when all 3 repeats read and agree; else NO READING (VARIES)") is applied to BOTH and not to EACH-LU / EACH-UL.
- So one transient in one EACH repeat is a clean, pre-registered **G3 DIFFERENT**, a finding against SD:4593 / HM:1493, produced by the rig.
- B4 makes such a transient likely. A retried EACH run's packet ends past the window, so F_HEOP = 0 and F_EJ/F_AEL are NONE, which prints "DIFFERENT -- …; EACH-LU: 12 14". With about 1-in-8 retries over six EACH runs, that would happen in roughly half of all visits.
- I missed this in round 1.

**Fix:**
1. For each field, require each EACH arm's three repeats to agree among themselves before comparing it with BOTH.
2. An arm whose repeats vary on a field makes that field NOT COMPARABLE for that arm (printed), and if every field is so, G3 is NO READING (VARIES).
3. DIFFERENT only when an arm's three agreeing repeats differ from BOTH's three agreeing repeats. Apply the same rule to LOWER for SENSITIVITY SHOWN.
4. Add the trace "one EACH-LU repeat F_HEOP 0, the other two 1 → field 12 NOT COMPARABLE (EACH-LU), not DIFFERENT" to §4.6.

### SF8 — SHOULD FIX (V2 and V3): STRT and SOPS void the whole G5/PAD run, so they take with them readings that depend on neither

**Where:** V2 S1082-1091, V3 analyse (the PAD block under `prm == 0`). `prm |= PB_STRT` / `PB_SOPS` makes the run unread (`rread`).

**Why:**
- **What each premise actually guards.** SOPS guards only BIT TIME. STRT now guards no judged reading at all: since B2, nothing judged is taken from the written holds. It guards only the printed `bt10(holds)` and the selfK/selfJ points.
- **What a voided run loses anyway:**
  - c0 (TRANSMIT, KNOWN WORDS) is sample 0, the J held since record B, so pacing cannot move it.
  - IDLE is the last sample.
  - V2's G5 gate needs W0/W3 read.
  - V3's PADKNOWN needs W0/W3 read; when it fails, all of G5 (TRANSMIT, BIT TIME, IDLE, KNOWN, RECEIVE) is RIG FAIL.
- **The result.** One stretched hold on W0, or a D14-alone word whose packet engine frames the SOP differently (SOPS fails), costs readings it has no bearing on. The builder's risk 13 calls this "the safe direction". It is safe, but it is wider than the premise.

**Fix:**
- A SOPS failure leaves only `F_BT10` / `F_5BT` NONE, so that word's BIT TIME is NO READING and everything else reads.
- STRT becomes a count on the PACING line (and voids only the selfK/selfJ characterisation), not a premise bit.
- Update the §8.3 trace "W1 stretched → TRANSMIT NO READING" to "W1 stretched → BIT TIME unaffected (SOP span), PACING counts 1".

### Notes

- **N14 (both):** the header (V2 S89-95) and §8.1 say "EF-020 measured the release". EF-020 measured which way the wait releases (C = 0 / C = 1) on a plain pin, not how many clocks the release takes. §3's own "release latency … NOT documented or measured" is the accurate statement; reword the other two places to match it.
- **N15 (both):** record the SYNC release time per run, and print min/max per speed (see the B3 ruling). This is for attribution only.
- **N16 (both):** the stream loop's WAITSE1 has no timeout. A rise lost mid-stream therefore shows as HUNG (cog 0's 20 ms limit), and the PACING line counts it. Correct and loud; no change needed. In the stream, each write lands within a few clocks of a rise, so a take cannot coincide with the acknowledge the way it can in SYNC.

## Jumper-fight guard (V3), re-verified on the round-1 image

- **The only DIRH of P2/P3 is `$FD64_8441` at `$0013C` (cog `$1D`).** Before it come `TEST q_,#$C0 WZ` (`$F7CD_16C0`) and `CMP q_,#$36 WZ` (`$F20D_1636`). Each `IF_NZ JMP` goes to cog `$5A` = `F_ABORT` (`$5D90_0108`, `$5D90_0100`), which is ahead of any DIRL/WRPIN/DIRH of P2/P3.
- **`f_off` (cog `$6D`):** `DIRL #$42`, `WRPIN #0,#$42`, `DIRL #$40`, `WRPIN #0,#$40`, `OUTL #$40`, `WAITX #100`, `RET`.
- **No OUT-class op names P2/P3.** DRVC appears only on `#0`/`#1` (CONT), and FLTL/OUTL only on `#$40`.
- **The new instructions touch no pin.** SETSE1, GETCT, SETQ and WAITSE1 do not, and SETSE1 only *reads* pin 1's IN.
- **The order is unchanged.** The sniffer is set up while P0/P1 are released, and every exit path (abort, SYNC FAIL, HUNG stop) still ends in `f_off` or the cog stop, then PINCLEAR.
- **V2 still has no DIRH of P2/P3** (`$41 84 64 FD` absent from its dump).

**Pass.**

## Not checked

- Whether the take/acknowledge coincidence really loses the rise, and how often. B4's 1-in-8 figure is my estimate from SD:3847's two-clock drop; only the bench can show the real rate.
- A long-by-long decode of the round-1 V2 image. Only its SETSE1, `WAITSE1 WC` and `WAITSE1` words were located, and they match V3. I read every changed source hunk of both programs.
- The full §8.3 hand traces. I re-derived the STRT spacing bound, the 15-run SOP pattern and the four SF5 worlds.
