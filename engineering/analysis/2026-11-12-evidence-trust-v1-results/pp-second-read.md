# P-P second read: PAT and XMT event-flag premises

Second reader (AUTHORITATIVE-SOURCES.md §1.5). Step 1 was done from the program header, `pp-design.md` and the raw log
before `pp-analysis.md` was opened. `L:N` = line N of `tests/logs/debug_261112-153208.log`. SD = `silicon-doc-text.txt`.
Program: `campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pp-event-premises.spin2`.

## 1. Independent derivation (before the first read)

### 1.1 Controls
- Run complete: `=== END ===` L:122, `<END_SESSION>` L:123, no `HUNG` line.
- CTL-PIN: lo %000 hi %111 in 3 of 3 (L:26-28). CTL-SE: gA `$0E` (bit 4 = 0), gB `$1E` (bit 4 = 1), cS 1, 3 of 3 (L:30-32).
  CTL-SE proves bit 4 only, not bit 8; bit 8 is proved by the arms below, where r.8 always equals the POLLPAT that follows it.
- CLEAN: `g0 $0000_000E` in all 36 PAT/PG rows (L:34-80): bit 8 = 0. Bits 1-3 are the CT-passed flags (SD:2581-2583), constant.
- PIN premise: every `pins` field equals the table (PA3 `%000 %001 %000` L:42; PA4 `%001 %000 %001` L:46; PA7 `%000 %100 %000` L:58;
  PA9 `%001 %011 %001` L:66; PA11 `ackto 0` L:74). PG `%001 / %000` L:78. PG premise g1.8 = 1 (`$011E`). XG premise g1.10 = 1 (`$1C0E`, L:116).
- CTL-XFI: XA f11 12, f12 12 (L:88); XB f11 1048 (L:92); p = 28 everywhere, so ~1024 = [1004,1120]. Pass. X-C f11 1306 in [1260,1376] (L:96). CTL-NCO0:
  gE1 `$0E` (bits 11, 12 clear), f11 1046 (L:104). Pass.
- REP: the three RAW rows of every arm are identical field for field (L:34-118).

### 1.2 PAT (signature r1.8 c1 r2.8 r3.8 c2 r4.8 r5.8 c3)
- PA1 (condition true throughout, mask 0): `%00000000` (L:34-36). No level.
- PA3, PA5, PA7, PA10, PA11 (F T F): `%00011000` (L:42, 50, 58, 70, 74): the flag appears after the false-to-true toggle, is consumed by POLLPAT, and the
  true-to-false toggle raises nothing. PA4, PA6, PA8 (T F T): `%00000011` (L:46, 54, 62): clear while the condition is true from SETPAT (r1, r2), clear after it goes
  false (r3), set after it becomes true again (r5, c3).
- PA3 r4 `$001E` (32 clocks after c2 consumed the flag, P0 still high) and PG g2.8 = 0 (L:78) show no re-set after a consume while the condition holds.
- PA9 (INA !=, mask %11, condition true throughout, P1 toggles): `%00000000` (L:66). A masked-input change under a true condition raises nothing.
- PG (L:78): `%11001001`, dt = 6 - 2 = 4. JPAT taken after a build that raised the flag, g3.8 = 0 after it, WAITPAT returned in 4 clocks (a 200-clock timeout was armed, cw 0), JNPAT taken with P0 low.
- Consistent sets from the pre-registered columns: PA1 `%01111`, PA2 `%11111`, PA3-PA8, PA10, PA11 `%01010`, PA9 `%01101`, PG `%01010`. AND = `%01000`. **H-P3 survives.**
- Beyond the labels: (a) the flag is raised by the condition going from false to true, for `==` and `!=`, INA and INB, either pin direction; (b) not raised by a condition
  already true at SETPAT (read 32 clocks and 100 clocks later), nor by a true-to-false change; (c) not re-raised after a consume while the condition holds (32-clock read);
  (d) not raised by a masked-input change inside a true condition (PA9, one case, one pin pair). H-P7 is excluded by PA9 alone; H-P1, H-P3r, H-P6 by several arms.
  Not shown: a transition into a multi-bit condition, INB `!=` T-F-T, a hold longer than 32 clocks after a consume, pulses shorter than 32 clocks, WAITPAT started with the condition already true.
- Side fact: bit 4 (SE1) rises with P0 in PA3-PA6, PA9, PA11, PG (`$011E`, `$001E`) but not in P32-only arms (PA7 r3 `$010E`, L:58): SE1 "P0 rises" from CTL-SE survives into later worker runs.

### 1.3 XMT
- XN (L:84): idle after `XINIT #0,#0`: f10 none over 2026 clocks, g0.10 0, cP 0 0. Not raised by "ready". Refutes H-X0 (predicted <=40 / 1).
- XA (L:88), XB (L:92): lone XINIT of 4 and 1024: XFI and XRO set (gF `$180E`), f10 none for 2000 and 3000 clocks, cP 0 0. XMT is not raised at the end of an XINIT-started command with nothing queued. Refutes H-X0, H-X4.
- XC (L:96): XINIT 256, XCONT 1024: gX `$100E` (bit 10 clear right after the XCONT), f10 270, f11 1306, stall2 2 IMMEDIATE. The sample before 270 is 242 (e1 18, p 28), so the rise is in (242, 270]. Refutes H-X2 as the only cause (predicted ~1280).
  gF `$1C0E`: still set at the window end. **The flag was already set and sticky from ~270, so a second rise at the end of the 1024 command (~1280) could not show.**
- XD (L:100): third XCONT stalled 251 - 2 = 249 clocks (WAITED); tend 261; second XCONT 2 (IMMEDIATE). gX `$100E` clear; f10 1307 (loop starts at 271), f11 1307. A third command with the buffer occupied does stall, about the length of the first command (256 + ~5 offset = 261).
  No flag at 271, although the second command was taken at ~256: the third XCONT (accepted at ~261) cleared it, or no rise occurs when the buffer is refilled at once. The rig does not separate the two. The take-over of the third command and the end of the second are within one sample at 1307.
- XE (L:104): queued XCONT behind a perpetual XINIT at NCO 0: stall 2 IMMEDIATE, gE1 `$0E` (no rise while the NCO is stopped), then f10 10 (first sample), f11 1046. Refutes H-X2 (predicted ~1024). Rise by 10 clocks after the NCO start.
- XF (L:108), XF2 (L:112): lone XCONT / lone XZERO on the idle streamer: stall 2, **gX `$140E`: bit 10 already set at the first read after the instruction**, f10 16, f11 1052 (ran its count), cP 1 0. **Yes, XMT rises for a lone XCONT and a lone XZERO on an idle streamer, and the two behave alike.**
- XG (L:116): flag set by the build, consumed by POLLXMT (c1 1, g2.10 0), not re-set on an idle streamer (c2 0), JXMT taken and clearing (g3.10 0), WAITXMT returns in 4 clocks (cw 0), a lone XINIT build leaves it clear (gn `$180E`, jn 1).
- Consistent sets: XN `%0111`, XA `%0110`, XB `%0110`, XC `%1101`, XE `%1101`; AND = `%0100`. **H-X1 survives.**
- Beyond the labels: the flag rises when an XCONT/XZERO command is taken from the buffer, including from an idle streamer where no earlier command ends (XF, XF2). A running command's end with nothing queued raises nothing (XA, XB). XINIT never raises it.
  "Not at finish": **shown only for XINIT-started commands (XA, XB). For a buffered command it is only "not solely at finish"**: XC and XE rise at the take-over, which is also the end of the command before it, and the flag was sticky afterwards, so a second rise at the end of the buffered command is not visible. XF shows the rise needs no preceding command to end, which is the nearest thing to separating "take" from "finish".
- Third command: it stalls (249 clocks); a second goes into the empty buffer in 2 clocks (behind a running 256, behind a perpetual at NCO 0, on idle).

## 2. Rulings on the first read's draft records

| Record | Ruling |
|---|---|
| D1 | AGREE, one coverage sentence to correct |
| D2 | AGREE |
| D3 | AGREE |
| D4 | CLAIM TOO WIDE (mechanism and "not at the end") |
| D5 | AGREE, relation to the documents incomplete |

### D1: AGREE (fix one sentence)
- Claim within the measured cases: yes (PA1-PA8, PA10, PA11; INA and INB, `==` and `!=`; INB `!=` only F-T-F, which the record states). Result strings match L:42, L:46 verbatim; the others are named with their sig and agree 3.
- SD:2157-2162 are real and quoted correctly (read at those lines). `*KB:*` paths exist.
- **Fix:** *Coverage* says "the three alternatives to the reading (level, Z reversed, any change) excluded by PA3-PA8". PA3-PA8 exclude H-P1, H-P3r, H-P6. The "change of a masked input" alternative (H-P7) has the same signature as H-P3 in PA3-PA8 and is excluded only by PA9, which D2 carries. Write "level, Z reversed and never-raised excluded by PA3-PA8; masked-input change by PA9 (D2)".
- The relation "contradicts SD:2158-2161 as a level" is right. "Set whenever ... after SETPAT" can also be read as an event, so the record should say it contradicts the level reading.

### D2: AGREE
- Within the measured cases: the consume is by POLLPAT (PG c1, PA3 c2) and JPAT (g3.8 = 0), the re-set check is 32 clocks (stated in *not tested*), the masked-input case is PA9 only (P1 toggled under P0 held; one pin pair). The parenthesis "POLLPAT, JPAT, WAITPAT and GETBRK bit 8 read the same flag" holds: WAITPAT returned in 4 clocks against a 200-clock timeout, so it saw the same flag. JNPAT is not in the parenthesis, correctly; its one reading (taken with P0 low) cannot separate "reads the flag" from anything else, and the record does not claim it.
- Result strings match L:78 and L:66. SD:2162 real. `getbrk.yaml:45` is real ("D[08] pin pattern match occurred", confirmed by grep). *KB:* paths exist.

### D3: AGREE
- Claim within the measured cases: XN (2026-clock idle after `XINIT #0,#0`), XA, XB, XG build 4, and cP2 = 0 after a consume with an idle streamer (XC, XE, XF, XF2, XG). "Empty command buffer" is covered by XB (buffer empty while a 1024 command ran). Result strings match L:84, L:88, L:92.
- SD:2175 and SD:2049 real and quoted correctly; SD:2174, :2176 real. *KB:* paths exist.
- Note for the ledger: every XINIT in these arms also clears the flag (SD:2174), so "a lone XINIT leaves it clear" means no rise after the clear; the record words it that way.

### D4: CLAIM TOO WIDE
- Supported: XC (rise in (242, 270], not ~1280), XE (by 10 clocks of the NCO start, not ~1024), XF and XF2 (set at the first read after the instruction, gX `$140E`), sticky until consumed (cP 1 then 0 in XC, XE, XF, XF2, XG). Results match L:96, L:104, L:108, L:116.
- **Too wide 1, the mechanism.** "Raised when a command issued by XCONT or XZERO begins to run" is a mechanism. XD does not fit it without an extra assumption: the second command began to run at ~256 and no flag was present at 271. The record's *Coverage* mentions XD but the headline does not. The first read's own §3.3 point 3 says "do not state a mechanism". The headline should be limited to the arms: XC, XE, XF, XF2 show the flag set after an XCONT/XZERO command was taken from the buffer, and XD shows no flag at 271 when a further XCONT was waiting.
- **Too wide 2, "(not at the end of the 1,024-rollover command)".** XC shows only that the first rise is at ~270, not at ~1280. The flag was sticky from 270, so a rise at the end of the 1024 command could not show. The first read says this in §3.3 point 2 and in *not tested*, but the headline parenthesis reads as a finding of no rise at the end. Say "first rise before the end of the 1,024-rollover command; a second rise at its end is untested".
- **Smaller:** "Silent on what raises it": SD:2049 says "Streamer command buffer is empty - it's ready to accept a new command", which names a buffer-empty condition. The data are compatible with it read as an event (buffer becomes empty by a take). The relation line should say the SD names the condition and does not say it is an event. "XZERO" appears in the headline but was run only on an idle streamer.
- "About 256 clocks after the start" is "in (242, 270] from t0", and the XD cross-arm bound (tend 261) is a different arm's measurement, as the first read says.
- SD:2175, :2174 real. SD:1282-1311 is the real streamer section (SD:1311 single-level buffer). *KB:* paths exist (`xzero.yaml`, `xinit.yaml` included).

### D5: AGREE (add to the relation)
- Within the measured cases: stall2 = 4 - 2 = 2 in XC, XE, XF, XF2 (3 of 3), stall3 = 251 - 2 = 249 in XD. The 2 is the instruction's own 2 clocks. "Until the first command finished" is an inference from tend 261 against a 256-rollover command plus a ~5-clock issue offset; no marker in XD shows that command's end. Say "about the length of the first command". XZERO is measured on an idle streamer only; the headline's parenthesis lists the XZERO case as "on an idle streamer", which is correct.
- Results match L:96, 100, 104, 108, 112. SD:1311 is real and says what is quoted.
- **Relation incomplete:** the served wording is copied from the SD. SD:1407 ("XZERO and XCONT ... wait for the prior command's last clock cycle. If the streamer count has already run down to 0, there is no waiting. ... a new XZERO/XCONT command will only wait for the next NCO rollover") and SD:1283-1284 ("Issue command on final NCO rollover (waits)") are the sources, so the result contradicts the SD, read as the instruction waiting. The record cites only SD:1311.

## 3. Served YAML lines (`deliverables/ai/P2/`): each opened

Contradicted, as the first read says (the line states the condition the flag is set under, or what an instruction waits for):
- `language/pasm2/setpat.yaml:16-17` "then set whenever the selected condition holds" (read at those lines): contradicted as a level.
- `language/pasm2/pollpat.yaml:10-13`, `language/pasm2/waitpat.yaml:26-30`: the same sentence; contradicted.
- `architecture/event_system.yaml:283-286` ("event set whenever ..."), `:122` (`set_by: "After SETPAT: ..."`, a level by omission, weaker), `language/pasm2/concepts/event_interrupt_config.yaml:127`: contradicted.
- Examples `architecture/event_system.yaml:288-290`, `:329-330`, `:332-340`: the example SETPAT + WAITPAT "Wait for (INA & mask) == pattern" is wrong if INA already equals the pattern at SETPAT. This follows from PA1/PA4 (flag clear) and from WAITPAT using the same flag (PG). A WAITPAT started with the condition already true was not run, so this is an inference, not a measurement.
- `language/pasm2/pollxmt.yaml:9-10`, `waitxmt.yaml:26-27`, `jxmt.yaml:6-7`, `jnxmt.yaml:8-9`, `xcont.yaml:46`: "set whenever the streamer is ready for a new command": contradicted as a level (XN, XA, XB, XG).
- `architecture/event_system.yaml:132` (`set_by: "The streamer being ready for a new command"`): contradicted as a level.
- `language/pasm2/xcont.yaml:36` and `language/pasm2/xzero.yaml:32-37`: "waits for the prior command's last clock cycle" / "waits only for the next NCO rollover": contradicted as the instruction's own wait (XC: 2 clocks with ~250 clocks of the first command left; XE: 2 clocks at a stopped NCO). XZERO is measured on an idle streamer only; the line is listed through the shared wording and through XCONT.

Listed, but not contradicted (wrongly listed):
- `architecture/streamer/overview.yaml:129-133` ("A new XZERO/XCONT command then waits only for the next NCO rollover"): this says the command waits, not the instruction. XE agrees with it: the queued command ran at the NCO start (f10 10, f11 1046). Remove from the list.
- `architecture/streamer/overview.yaml:100, 105` ("Issue command on final NCO rollover (waits)"): a copy of SD:1283-1284. The command is issued on the final rollover, which XC and XE are consistent with; "(waits)" is ambiguous but is not shown false. At most a wording candidate; not a contradiction.
- The source-citation lines `pollpat.yaml:37`, `pollxmt.yaml:35`, `:36`, `waitxmt.yaml:45`, `jxmt.yaml:59`, `jnxmt.yaml:59`: they quote what Parallax's documents say, accurately. They are correct as citations. They change only when the claim they support changes.
- Names and glosses of event 10, not set-condition claims: `getbrk.yaml:43-44` (SD:2574 wording), `architecture/interrupts.yaml:108` and `:338-339`, `architecture/streamer/overview.yaml:200`, `architecture/event_system.yaml:39` and `:131` (the name). The results do not contradict a name; they say the flag is an event raised at a take, not a level. They are candidates for a qualifying note, not contradicted lines.

Doubtful, keep with a qualifier:
- `language/pasm2/concepts/event_interrupt_config.yaml:98` ("Streamer is ready for another command, established by XINIT/XZERO/XCONT"): the first clause is the level wording; "established by" is the table's idiom (event 11, 12 lines also use it, and for those XINIT does set the flag: XA f11, f12 at 12). It is contradicted for XINIT as a raiser of event 10, and agrees with SD:2174 as a clearer. Keep, but record the reason as the XINIT part only.

Not in the first read's list, searched: `jpat.yaml`/`jnpat.yaml` (neutral wording, as the first read says), `waitx.yaml:74` (a related-list entry). No further served line in the 17 files found.

## 4. Not checked
- Rise time inside a 28-clock sample interval; the first read's note stands.
- Worker run-time guards, `pnut-ts` version, binary hash: not in the log; I did not recompute the hash.
- Nothing else changed; this file is the only write.
