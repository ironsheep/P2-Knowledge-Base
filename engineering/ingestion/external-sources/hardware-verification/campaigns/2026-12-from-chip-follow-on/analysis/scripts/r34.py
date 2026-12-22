import re
from common import load, tail_check

L = load("155957")
tail_check(L, "=== BV-34")
rows = {}
cur = None
for n, t in L:
    m = re.match(r"\s*(WAIT.*?)\s*(PAD|POLL|SETQ|PLAIN)\s*:", t)
    if m:
        cur = (m.group(1).strip(), m.group(2))
        continue
    m = re.match(r"\s*by x = (-?\d+)\.\.(-?\d+): (.*)", t)
    if m and cur:
        lo, hi = int(m.group(1)), int(m.group(2))
        v = m.group(3).split()
        vals = list(v[0]) if len(v) == 1 else v
        assert len(vals) == hi - lo + 1, (cur, len(vals))
        rows[cur] = (n, lo, vals)
kinds = []
for k, f in rows:
    if k not in kinds:
        kinds.append(k)
for k in kinds:
    n, lo, p = rows[(k, "POLL")]
    F = lo + p.index("1")
    assert set(p[:p.index("1")]) == {"0"} and set(p[p.index("1"):]) == {"1"}
    for form in ("SETQ", "PLAIN"):
        n2, lo2, v = rows[(k, form)]
        r = [int(a) for a in v]
        below = {r[i] for i in range(len(r)) if lo2 + i < F}
        setbad = [lo2 + i for i in range(len(r)) if lo2 + i >= F and r[i] != lo2 + i + 2]
        waiting = sum(1 for i in range(len(r)) if lo2 + i <= F - 8) * 32
        near = sum(1 for i in range(len(r)) if F - 8 < lo2 + i < F) * 32
        st = sum(1 for i in range(len(r)) if lo2 + i >= F) * 32
        print("%-28s %-5s L%d F=%d r(x<F)=%s set-cells r=x+2 bad=%s cells W/N/S=%d/%d/%d" %
              (k, form, n2, F, sorted(below), setbad, waiting, near, st))
for cnt, per, r in ((64, 1, 70), (65, 1, 71), (21, 3, 69), (16, 4, 70)):
    print("BV-34 XFI %dx%d: r - count*period = %d" % (cnt, per, r - cnt * per))
# EF-323 (BV-06 arm S): GETCT t0; WAITX #0 (2 clocks); XINIT; ...; WAITXFI; GETCT t1
for length, dt in ((16, 26), (16, 26), (32, 42), (64, 74)):
    print("EF-323 length %d: dt-len=%d, from XINIT start (dt - GETCT 2 - WAITX 2) - len = %d" % (length, dt - length, dt - 4 - length))
