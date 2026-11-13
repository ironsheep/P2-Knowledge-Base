# P-E rig review 3 (fresh reviewer, round 3)

**Verdict: READY.** No BLOCKING finding remains.

- All four round-2 findings are fixed as asked.
- The worker image is byte-identical to the round-2 build.
- The read-state path is unchanged.
- One SHOULD FIX remains, in the builder's WRAP addition: a mislabelled non-result that can hide a disagreement between the two observables. It cannot produce a false recognised reading. The fix is two lines in `zref`, in cog 0, so re-checking it needs no new listing check.

**Rig and build**
- **Rig:** `engineering/ingestion/external-sources/hardware-verification/campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pe-dac-adc-enable.spin2`. `S<n>` means line n of the round-3 source.
- **Design:** `pe-design.md`, §11.
- **Build:** `pnut-ts -d -l` v1.55.12, run in `/tmp/claude-1000/pe-review-3/` (scratch). Exit 0. `.bin` is 22,238 bytes, sha256 `32dfe634c556026ef8248d4f2bb40cd9312cfd55550f1bf2d16b37f3b52d483c`, the same as the design note.

## What changed, checked against the round-2 source

- **Source diff.** `diff` of the round-2 and round-3 sources shows changes only in:
  - the header (ZCTL, the Z readings, the E3 note);
  - the reading codes;
  - the legend;
  - `zcheck`, the new `zref`, `zpos`, `zcls01` and `zcls00`;
  - the ZCTL block in `report`;
  - `e3_line` (now read-state only; same logic, with `rb` taken from `r00`);
  - `rlong` / `rshort`;
  - the Z TESTS print, and spaces between the timeout flags.
- **Read-state path: untouched.** No line of `zero`, `pos`, `sep`, `inside`, `inner`, `uok`, `nonres`, `cls01`, `cls00`, `ranges`, `judge_k`, `run1`, the CTL block, or the read-state print and headline code changed.
- **Worker image.** The 2,016 bytes (`$1F8` longs) starting at the image in each `.bin` (byte 9,466 in round 2, 9,470 in round 3) compare equal with `cmp`. My round-2 decode of the cog code still applies: `w_acc $03E`, `w_rise $047`, the fill `$07A..$1F7`. Only the image's hub offset moved, from `$0F0` to `$0F4`.

## Round-2 findings

| R2 | Status | Where |
|---|---|---|
| ZB1: Z EXTENDS leaned on U alone | **Fixed as ruled** | `zcls00` S1013-1020: `cls00(r)` EXTENDS → EXTENDS, HOLDS → RD_ZDIS, else RD_NSEP_X. Z no longer calls `uok`. Record (i) now reads OTHER (DISAGREE). Record (ii) reads NOT SEPARABLE: RD_NSEP_X with P = 256, RD_NSEP_WRAP with P = 65,536 (see R3-SF1). |
| ZB2: ZCTL tested the answer | **Fixed** | S1060-1063: `nonres`, `zcheck`, `zpos` only. Run 1's Z TT `%00` goes through `zcls00` like the other runs. Header S144-149 and the CONTROL text S1068 agree. |
| ZSF1: the Z E3 line cited EF-071 | **Fixed** | `e3_line()` is read-state only (S1310). The Z call is gone (S1095-1098). Header S226-228. |
| ZSF2: Z(C3) folded into both TT readings | **Fixed** | `zcheck` S929-944 keeps only the timeout and > `$FFFF` cases. `zref(r, C1)` feeds `zcls01` (S982) and `zpos` (S969). `zref(r, C3)` feeds only `zcls00` (S1006). A non-zero reference gives OTHER (REF), as the read state does. |
| ZN1–ZN5 | Acted on, or agreed. ZN5 is fixed at S1201-1203. | — |

## The WRAP addition (S946-960; header S186-190, S213-216)

**What it does.** For `%00001` (P = 65,536 > `$FFFF`), `zref` accepts Z(Cn) all 0 as the off reference only when the read state Cn is also all 0. Otherwise it returns RD_NSEP_WRAP, a non-result.

- **Registered:** yes, in the header, the legend (S387), `rlong` and `rshort`.
- **Reachable:** yes, only in `%00001` runs (runs 1 and 4), whenever the read state Cn is not all 0 while Z(Cn) is all 0. With P = 256 it is unreachable, as intended.
- **Can it give a false recognised reading?** No. It only withholds.
- **What it adds beyond ZB1.** A full-period count that wraps to 0 can no longer act as the off reference for Z ENABLES or Z TABLE HOLDS. That gap was real, and closing it is correct.

### R3-SF1 — SHOULD FIX: WRAP fires on any non-zero read state, so a disagreement is reported as a possible wrap

**Where:** `zref` S957; `rlong` RD_NSEP_WRAP; design §6, line 258.

**When a wrap is possible at all.** A wrapped Z = 0 needs all 65,536 accumulated bits to be 1, which is an ADC saturated high. The read state of that condition would then be 4,096 in its samples.

**What the code tests instead.** S957 fires WRAP whenever the read state Cn is not all 0. That includes a read state in 1..4095, which is an ADC stream that toggles. A toggling stream cannot sum to a full count, so for that record "may be a wrapped full count" is ruled out by the data.

**The record this hits** is the design's own §6 trace "ZB1 record (ii) on `%00001`":
- the read state C3 is a stream (600..700);
- Z(C3) is 0;
- the read state then reads OTHER (REF), and Z reads NOT SEPARABLE (WRAP).

The truth of that record is that the two observables disagree at the reference: the read state shows an ADC running with OUT low, and RQPIN accumulates nothing. With P = 256, the same record correctly goes past `zref` and reads RD_NSEP_X. With P = 65,536 it is withheld under a reason the data refutes.

**Damage, and why this is not BLOCKING.**
- The read state's OTHER (REF) still prints, and so do the raw Z lines. Nothing false is headlined.
- But Z's own reading for runs 1 and 4 then names a cause, wrap, that the run excludes. A reader of the log is sent the wrong way. That is the forced-label case in §1.5.2 rule 3.

**Fix.** Fire WRAP only when a read-state Cn sample is at full scale. For example, at S957:

```
elseif zper(r // NMODE) +> Z16_MAX and smax[r * NC + cr] == NREAD
```

Any other non-zero read state then falls through to RD_NONE, exactly as for P = 256. Downstream, the existing rules then handle it:
- `cls00` gives OREF → RD_NSEP_X, "the read state does not confirm the ADC is off";
- or Z gives its own TABLE HOLDS as a separate observable.

Also:
- Update the header (S186-190), the legend (S387) and `rlong` to "Z = 0 where the read state there reaches 4096".
- Change the §6 trace at line 258 to expect RD_NSEP_X.
- Add a trace with read state C3 = 4096 × 5 and Z(C3) = 0 → WRAP.

`smax` is valid at that point, because `zcls00` and `zcls01` are reached only for ST_DONE runs, after `ranges` (S1043-1044). Only `zref` changes. The worker and its image are untouched.

## Re-checks on the round-3 code

1. **Reachability.**
   - Every Z code is reachable: ENABLES, OTHER, OTHER (REF), NOT SEPARABLE (POS), NOT SEPARABLE (WRAP), TABLE HOLDS, ERRATUM EXTENDS, OTHER (DISAGREE), NOT SEPARABLE (X), NO READING, OTHER (> 16 bits).
   - RD_NSEP_REF and the Z use of RD_NSEP_U are gone. `rshort` still lists RD_NSEP_U, which the read state uses.
   - RD_ZDIS needs read-state HOLDS, so read C3 is all 0, so `zref(C3)` passes even in `%00001`. It is reachable in every mode.
2. **Gate flags.**
   - `gZc`: FALSE S1060, TRUE S1063.
   - `b` in `zpos`: FALSE S968, TRUE S970.
   - `c` in `zref`: one assignment per branch (S956, S958, S960).
   - `c` in `zcheck`: RD_NONE S935, RD_ZTO S939, RD_ZBIG S944.
   - `rs` is assigned and read only in the S1014 branch.
   - None is one-sided.
3. **Controls.**
   - ZCTL tests the path both ways: Z(C1) is the off reference (the absence) and Z(C2) separates from it and is inner (the effect).
   - In `%00001`, ZCTL also needs the read state C1 = 0, through `zref`. CTL already requires that, so ZCTL can fail only where CTL fails too, or on Z's own path.
4. **State consumed early.** The worker is unchanged, so the round-2 analysis of AKPIN and the IN-rise waits holds.
   - In cog 0, `zcls00` calls `cls00(r)` directly, so it does not depend on the order of `r00[]`.
   - `smin`, `smax`, `zmin` and `zmax` are filled before any reading (S1043-1044).
5. **Hub phase.** Not applicable, as before.
6. **Like with like.**
   - `zref` compares P with `Z16_MAX`, both in clocks/counts, and reads the read state with `zero`, counts against 0.
   - The suggested fix compares `smax` with NREAD, count against count.
7. **Image.** Byte-identical to round 2 (above). The executable map is unchanged: `$000`, `$001..$002` trap, `$003..$05F` code, `$060` template, `$061..$079` data, `$07A..$1F7` fill.
8. **Pins.** Unchanged: P2..P5 only, with the guard at cog `$006..$008`.
9. **Line lengths.** The longest new line, Z TESTS with both refs "NOT SEPARABLE", is about 217 characters against the 239-character buffer (S1213-1230; my count from the string pieces). It fits, but it is the closest to the limit.
10. **Scope.** Unchanged.
    - The read state answers VO-J-080 (E1, E3) as written.
    - Z answers "does OUT high enable the ADC as RQPIN sees it", per mode and pair.
    - Z makes no claim about EF-071.
    - E2 is absent.

## Round 4 (fix check)

**Verdict: READY.** R3-SF1 is fixed. Nothing is left open.

- **Build.** I rebuilt in `/tmp/claude-1000/pe-review-4/` with `pnut-ts -d -l` v1.55.12. Exit 0. `.bin` is 22,238 bytes, sha256 `9e69d041c0e08df9a923752ec140906044b2b787e5ba19d1f3d14ceb1d70575a`, the same as design §12.
- **Worker image.** The image's first 12 bytes (`08 00 90 FD …`, the `$000` JMP) are at byte 9,470, found with `grep -obUaP`. `cmp -i 9470:9470 -n 2016` of the round-3 and round-4 `.bin` prints nothing, so all `$1F8` longs are identical.
- **The fix** (`zref`, S968). WRAP now needs `smax[r * NC + cr] == NREAD`. Checks:
  - `smax` is valid at every caller: `zcls01` and `zcls00` (after `nonres` = NONE, so ST_DONE), the ZCTL block (`nonres(0)` = NONE first), and the Z TESTS print (inside `if rst[r] == ST_DONE`, after `ranges`, S1043).
  - It compares a count with a count, so like with like.
  - Round 3's record (ii) on `%00001` (read-state C3 600..700, Z(C3) = 0) now passes `zref` and reads NOT SEPARABLE (RD_NSEP_X), the same as for P = 256. The read state's own OTHER (REF) line still reports the disagreement.
  - A read-state C3 of 4096 × 5 with Z(C3) = 0 reads WRAP.
  - Choosing RD_NSEP_X rather than OTHER (DISAGREE) here is acceptable. It keeps both periods on one rule, and the disagreement stays visible on the read-state line and in the raw values.
- **Nothing else changed in judging.** `diff` against the round-3 source shows only:
  - header text (S186-196, S199, S207, S223-224),
  - the WRAP legend line (S395),
  - the `zref` comment block and its one condition (S955-968),
  - the RD_NSEP_WRAP `rlong` text (S1358).

  No other judging, print or worker line moved.
- **Risk 2's remaining gap, ruled: acceptable as stated** (design §9, line 330). The read-state sample (24,576 clocks after settling) and the Z period (the next whole 65,536-clock period) are different stretches of time under the same, unchanged condition. A missed wrap needs three things:
  1. an OUT-low reference condition (C1 or C3) whose ADC sits saturated through one entire period;
  2. that same ADC never reaching all-ones at any read during the earlier sample;
  3. this in every one of the five rounds, because `zzero` needs all five Z values at 0.

  - **C1:** the DAC drive is steady, so its ADC state is stationary.
  - **C3:** the pin floats from C2's level and is pulled toward the ADC's centre, not toward a rail.
  - Even then, a missed wrap could only pass a false off reference. A toggling read state still prints OTHER (REF), and any recognised Z TT `%00` reading still needs Z(C4) inner (TABLE HOLDS) or the read state's EXTENDS. So the gap cannot hide a result silently.
  - Recording it as a stated limit is correct. It is not a defect.
