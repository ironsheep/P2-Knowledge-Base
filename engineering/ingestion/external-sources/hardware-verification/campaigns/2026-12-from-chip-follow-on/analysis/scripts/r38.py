import re
from common import load, tail_check

L = load("160025")
tail_check(L, "=== BV-38")
E, STIM = 88, 64
rate = None
for n, t in L:
    m = re.match(r"\s*RATE 1:(\d+),", t)
    if m:
        rate = int(m.group(1))
    m = re.match(r"\s*first edge's sample at ph 0\.\.63, run 1 \(- = falling\): (.*)", t)
    if m:
        v = [int(a) for a in m.group(1).split()]
        bad = []
        for ph, got in enumerate(v):
            x = (E - ph - rate - 1) & 127
            f = 1 + ((x & (STIM - 1)) + rate) // rate
            want = f if x < STIM else -f
            if want != got:
                bad.append((ph, got, want))
        print("L%d 1:%d %d phases, mismatches with e=88: %s" % (n, rate, len(v), bad[:4]))
    m = re.search(r"lane row .*per run: (.*?) ->", t)
    if m:
        for seg in m.group(1).split("|")[1:]:
            wr, dif, p4, ed = (int(a) for a in seg.split())
            assert wr == 1024 and dif >= 1024 - ed - 1 and 0 < p4 < 1024
        print("L%d lane row conditions met" % n)
