import re
from common import load, tail_check

L = load("160021")
tail_check(L, "=== BV-37")
mode = None
tot = {}
for n, t in L:
    m = re.match(r"\s*(%\d{5}) ", t)
    if m:
        mode = m.group(1)
        tot.setdefault(mode, {"tok": 0, "bad": 0, "z1": 0, "z0": 0, "rest": 0, "spin": 0, "spinbad": 0})
    if not mode:
        continue
    c = tot[mode]
    if t.startswith("raw, run 1"):
        for tok in t.split("IN*n: ")[1].split():
            mm = re.match(r"\d+:([0-9A-F,]+)/([0-9A-F])/([0-9A-F])(\*\d+)?$", tok)
            assert mm, tok
            d = int(mm.group(1), 16)
            want = "F" if d & 0x80000000 else "0"
            c["tok"] += 1
            c["bad"] += mm.group(2) != want
            c["z1" if want == "F" else "z0"] += 1
    m = re.match(r"\s*at rest, run \d: PASM2 before (\w+)/(\w)/\w, after (\w+)/(\w)/\w ; RQPIN\(\) (.*?) ; RDPIN\(\) (.*)", t)
    if m:
        d = int(m.group(1), 16)
        c["rest"] += 1
        assert m.group(1) == m.group(3)
        for v in (m.group(5) + " " + m.group(6)).split():
            c["spin"] += 1
            c["spinbad"] += int(v, 16) != d
        for dd, cc in ((m.group(1), m.group(2)), (m.group(3), m.group(4))):
            c["bad"] += cc != ("F" if int(dd, 16) & 0x80000000 else "0")
for k, v in tot.items():
    print(k, v)
for n, t in L:
    if re.match(r"\s*(RQPIN|RDPIN): ", t) or "C agrees with" in t:
        print(n, t.strip()[:150])
