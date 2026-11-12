# Visit-1B rigs — fresh reviews and the arbiter's dispositions (2026-11-12)

Four fresh read-only reviewers checked every amended Visit-1 program and the new probe against the
diff from the run commit `5a73787f`, the analyses and second reads in this folder, and
`AUTHORITATIVE-SOURCES.md` §1.5.2. Each reviewer compiled its own listing in the scratchpad. The
reviewers could not write files (read-only role), so their findings are recorded here by the
arbiter, with what was done about each.

| Program | Verdict | Defects found | Disposition |
|---|---|---|---|
| P-P (new) | READY | (1) a dead GETBRK bit 8 would read as H-P6, "never raised"; (2) X-E assumes XCONT behind a perpetual XINIT at NCO 0 does not block; (3) CTL-SE proves bit 4, not bit 8; (4) the `-d` build puts the worker image at file byte 2 mod 4, guard unconfirmable from the file | no change; reading notes: H-P6 means "no PAT flag seen by any consumer", not a silicon property; a blocking XCONT makes X-E HUNG → NO READING and X-C still separates |
| P-K | READY | (1) header "four more" bursts, code runs three; (2) HOW TO RUN omits some printed lines; (3) BK_XMT comment wording; (4) set-up gate reads T_BKD without T_OK (a hung row reads K_SUF, not K_HUNG — both non-readings); (5) F22 step lines keep RETURNED/KEPT under the RIG FAIL prefix; (6) XFI/XRO route changed | (1) and (3) fixed (comment-only, binary unchanged); (2), (4), (5) left: no reading changes; (6) the re-run's XFI/XRO cells are a second observation under a different set-up route, not a replicate, and do not supersede EF-149 |
| P-I | READY | (1) a column alignment; (2) the added FLTL and two registers shift hub blocks by 12 bytes | no change; the hub mode reads landing, not timing |
| P-O | READY | (3) the byte-by-byte control hung or not overlapped gave RIG FAIL, the header says NO READING; (4) the clean-sweep text said "7 relative hub phases", which is an assumption; (5) NO READING was tested before TORN VALUE SEEN; (6) state-1 W cells have no GETBRK value gate | (3), (4), (5) fixed with the header; (6) left: the `ck >= 200` check and the separate POLLXMT premise cover a pre-set flag |
| P-A | READY | (D1) the PTRx slot is in VAR and moved 24 mod 32 relative to the code; (D2) the +0 controls have no absolute check | D1 fixed: a two-long pad puts the object at 16,908 bytes, ≡ 14,060 (the run's) mod 32; D2 left: the suggested equality was not verified independently and a false failure would lose the arm |
| P-B | READY | none | — |
| P-C | READY | none (every flag in `gAll` has a TRUE and a FALSE path) | — |
| P-J | READY | (3) INA compared on all 32 pins, undriven pins carry levels | fixed: INA[7:0] and INB[15:8] only (the driven pins), header to match |
| P-L | READY | (4) in the ISR form a missed sender ruler with a missed ISR premise printed NO READING, the poll form RIG FAIL; (5) hub routines moved one slice, VAR 24 mod 32 relative to code; pair distances intact | (4) fixed: the ruler test comes first and the ATN-flag verdicts still print; (5) noted for the analysis of any hub arm that differs from Visit 1 |

Final builds, `pnut-ts` v1.55.10 `-d`, all exit 0:

| Program | `.bin` bytes | SHA-256 (first 16) |
|---|---|---|
| P-K | 27,909 | `fc1da672770c5392` |
| P-P | 19,322 | `f83850ce7bae2548` |
| P-A | 26,468 | `6d295613785ccb5d` |
| P-B | 25,024 | `785136429a71d526` |
| P-I | 84,996 | `f407f9812cef3fce` |
| P-J | 28,137 | `16dffdbc74ddc66b` |
| P-L | 62,120 | `894bb70e43500e8a` |
| P-O | 60,875 | `f6c68cc97008e504` |
| P-C | 37,230 | `70bfb4143ae0cf1e` |
