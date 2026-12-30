# Read-through record: P2 Assembly Language Reference Manual v3.1.13

The whole manual read against itself, 2026-12-30: front matter, Parts I to III, figure text. Rules: `document-audit`,
dimension #16. The gate `audit-read-through.py` compares the lines at the end with the text.

First reader: Claude, the session that made the corrections. Second reader: fresh agents that had not worked on the
manual and were not given the first reader's findings, each with its own share of the files. Every line was read by both.

## Found and fixed

| Where | Mistake |
|---|---|
| Front matter | Part II said to hold a Constants section (it is Appendix E) and its category page left out; "column 16 (two tabs or 8 spaces)"; a "Compare:" convention used nowhere; Appendix A under a second name; examples promised in every entry; about 380 instructions where the manual lists 358 |
| Ch 1 | REP, the streamer and forwarding sent to Chapter 4, which does not cover them |
| Ch 1, hub figure | clock settings shown below `$40`; the Spin2 program shown at `$400`, where a compiled program starts at `$1888` |
| Ch 1, LUT figure | no word that RDLUT and WRLUT address the LUT from `$000` |
| Ch 2 | four category names that do not exist; category links said to go to Appendix C; encoding letters `RAA`, `WW` and `00L` never explained; violet bars placed in Part II |
| Ch 3 | special effects given to all TESTx instructions; TEST and TESTN do not take them |
| Ch 4 | `waitx ##100` called 102 clocks (the `##` adds two), the same in the WS2812 loop; two comments with a different clock count from the text; one sentence said twice |
| Ch 5 | "the CORDIC finishes computations" listed as an event; "four-phase" before three phases; RCFAST at two speeds; a DEBUG entry in Part II that is not there |
| Ch 6 | "count+1" after the count was defined as one less |
| Part II | 11 entries under a category other than the one in the category page and Appendix C; `ASMCLK` missing from both |
| `CALLPB` | CALLPA followed by CALLPB said to set both registers; the first call has already branched |
| `RDLUT` | the `##` address form left out, against `WRLUT` |
| `RQPIN` | "Z is not a result"; the value read was meant |
| `SETQ`, `SETQ2` | nothing may stand between, against the sentence before it; the rule is for PTRx expressions |
| `XSTOP` | idle "until a new XINIT", against XZERO and XCONT two sentences later |
| `MULS`, `GETRND`, `REP`, `NEGC`, `ALTR`, `CALL` | a shift of 14 called the same as 16; unrelated Related links; a comment about a prefix the line does not use; grammar |
| Appendix A | `CALL` without its register form or flags |
| Appendix B | `IF_0000` to `IF_1111` missing |
| Appendix E | two links to files that do not exist; prefixes called suffixes |
| Appendix H | FILE listed as a section; event values not given or pointed to |
| Appendix I | column names the encoding tables do not use |

## Looked at and left

`LOCKTRY` "+2 if result" and the `file` invalid characters agree with the knowledge base. `JMP` offsets in bytes and
`LOC` offsets in longs are both right. The `0-0` operand is the usual mark for a field an ALTx fills in.

## Record

second-reader: yes
open: 0
pointers: 346
file: 61f1d663daa6ce5a01584b152d5ad0a153efcd0a20e9b311ba49e82265230cf4 324 manuals/p2-assembly-language-manual/opus-master/front-matter.md
file: 548cd9f8b579dad41ee8311948e66e441d63bef78f0605d9099089ba9ce1cfb3 241 manuals/p2-assembly-language-manual/opus-master/part-i/chapter-01-execution-model.md
file: 0be24d4d1d8dc9f02362d8b3a42025ff6fc0c50e5b6adf10d8c31c959c5f57a7 912 manuals/p2-assembly-language-manual/opus-master/part-i/chapter-02-instruction-format.md
file: a109a87bb9ae975fee2eb1498741c33d45f5dd5ee218341d83dfc9739b715978 744 manuals/p2-assembly-language-manual/opus-master/part-i/chapter-03-flags.md
file: cf6d91a1506b807c79df03bad53101c7d40052028129e8343a1a7452d11f264f 671 manuals/p2-assembly-language-manual/opus-master/part-i/chapter-04-timing.md
file: 675a27903144fb21f218515af812fcd93500a5f84f87772003a05d485aab2dc9 876 manuals/p2-assembly-language-manual/opus-master/part-i/chapter-05-hardware.md
file: 9fe39f9e2402faafdc4d3be32a538ab5327b96892019ec5f8e5892ad55f9eb48 628 manuals/p2-assembly-language-manual/opus-master/part-i/chapter-06-address-modes.md
file: 9df41109638b7c3d1ac9d79356626c16d9202930a490d47a3f8899b4ec33f8e3 1527 manuals/p2-assembly-language-manual/opus-master/part-ii/directives.md
file: 4fbde16a0144f3743599b14ba5a12d27eac4a2fc8685d5ccf550257ab41078e8 174 manuals/p2-assembly-language-manual/opus-master/part-ii/instruction-categories.md
file: 2eca9944ee9f6c238ae6256d0a6a99d5cacb4f78af2bb94890ee36320ad889c2 1148 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-a.md
file: 091dd10a87bc74928be506c004eb7f32b519315ca3016084db3a32eb05816372 343 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-b.md
file: c153a9643e6f005d26d4184819374cab90fc684c35a776eda3c472ffeb298f55 913 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-c.md
file: d523d3317231c32aab82c658ee3d05731760dcf99a3554cdf222c03d153f8e23 816 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-d.md
file: 9b22bc721b491c011f08411044e0ca9bbeef90f1f9d7a5e35cd3f5600ec2a792 93 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-e.md
file: 0deab3e00949c18eec3e7bdba56e4ccf3ecd183a0d1cb4140fffee90d00c8854 441 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-f.md
file: 0d664beddee7530526df19e55105c8733e39fe9a5405e4a837065eaa2e95ae73 468 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-g.md
file: c754fa5c6367539358735a881ba17e7633958d63542f693c86002a968cdc91d0 101 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-h.md
file: e1bd216bc37688b4a1ffc2ad4c26169933b604ee844be32f26a3cefb7fdbcae6 131 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-i.md
file: a04fa5560ced2ee392d755f870dc5a0aed732e6883836ac0f40f646d748418a0 583 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-j.md
file: a3040ba366f3ce3698d229dfcc5b053be1798ee30926fab16d6b3dc75667ea0e 187 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-l.md
file: 4f50a57dc5b28136ee1c3a888691e2436216e1030da979b3bbdc9f5d0972f935 740 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-m.md
file: 5bc3a7eae47c6e687a1f2af5f3f7e692951a927b74970481dcfb9c68815535dc 218 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-n.md
file: 28a86d04648fa24cad17faf6a98173cb2e256c07ecab2723e9e961abe7f4c81b 310 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-o.md
file: 59ec8004933c31a1449b1bd7aa413b8f609f68e69e25097e84e7dfcc99a1bc45 603 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-p.md
file: f8e0784d42b9c68e03533eaa1ad9040d10dadec084dee337e855a30ef25e5273 343 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-q.md
file: 0b535810fa107f7e32abbf9af556d9de8d90cf1a08c01bd7c34759287ac61f71 1292 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-r.md
file: cdeed9bb75777f0b9954d61a43cd6853833cec3980af603974021b853be7a40e 1414 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-s.md
file: 844c04e8f2331f946fefd199d580b6d79871bac40a60e500ec036611415b242a 464 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-t.md
file: b536b77d66be0ddd3ff12b594ba7cee27c1922614cc65680f5296700c50b902d 932 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-w.md
file: 536b91692f9eb45693af87dbc02e8bfa7aaf3b7df1d4c5731a73bec0a60ec2d2 250 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-x.md
file: 17d97f7cb49c6e1cbc17b7738ccefff669ffb9fe910f36f1627c5123a50f9b55 52 manuals/p2-assembly-language-manual/opus-master/part-ii/instructions-z.md
file: ec592f805a35adfc11b76720874161ac50637332081c5745e48bcf9e2368f651 750 manuals/p2-assembly-language-manual/opus-master/part-ii/special-registers.md
file: defe7e4ee3b07d099ee5e6ca420775b784091a47fdbaa75b837f4c3b53f38a5e 409 manuals/p2-assembly-language-manual/opus-master/part-iii/appendix-a-encoding-table.md
file: 991c91084268e78b023b214aaf29934c759b3937bc5e175c2e9b41bca9c8ade5 198 manuals/p2-assembly-language-manual/opus-master/part-iii/appendix-b-condition-codes.md
file: caacb95ef83f4fc3de7b0497ea466fb1e6145e7ef340a3df42f249f3d4a9bb9c 660 manuals/p2-assembly-language-manual/opus-master/part-iii/appendix-c-categorical-index.md
file: e3f3f9dd7f1f31c9523feab229bd097388954beec92b891e4a5d6a37f7adb212 22 manuals/p2-assembly-language-manual/opus-master/part-iii/appendix-d-special-registers.md
file: 42570ae06622867d1af8c5d6b31d084f7aad8a8d7bf567fc6205a8702426a9ce 963 manuals/p2-assembly-language-manual/opus-master/part-iii/appendix-e-constants.md
file: 72a8a0b2c7da08197354829305afceed5be441fd6d97aa07c430947ee845b9f7 355 manuals/p2-assembly-language-manual/opus-master/part-iii/appendix-f-smartpin-constants.md
file: a39f7dbeca49b224689ec01c42d9d180e1cef60562926ff665b13e951452390f 402 manuals/p2-assembly-language-manual/opus-master/part-iii/appendix-g-streamer-constants.md
file: b3205fa2a8b0471dfef07df700c8eadd1262615043366e5c99bd73885e1d125d 1014 manuals/p2-assembly-language-manual/opus-master/part-iii/appendix-h-reserved-words.md
file: f1bda434142f0fdf5455b0d9c1135c62510830f478676640f814ed7156460891 88 manuals/p2-assembly-language-manual/opus-master/part-iii/appendix-i-glossary.md
file: 8d33cf75d11c3927211c30a84aab6ca75a416873122c440bbf02a380e079f6e6 95 manuals/p2-assembly-language-manual/opus-master/part-iii/appendix-j-known-bugs.md
file: 058e3265fbff0d2eabbf3e2c2656ddd5776c05df96f24c89285fc7c3a7cf2263 2012 workspace/p2-assembly-language-manual/templates/p2kb-pasm2-diagrams.sty
