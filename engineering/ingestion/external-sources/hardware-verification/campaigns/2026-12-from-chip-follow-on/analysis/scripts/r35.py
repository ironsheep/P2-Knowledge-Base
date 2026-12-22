import re
from common import load, tail_check

L = load("155831")
tail_check(L, "=== BV-35")
ladder = []
for n, t in L:
    m = re.search(r"SETDACS \$00 \$11 \.\. \$FF: (.*?) ; \$80: (\d+) ; again .*?: (.*?) ; 4DAC8 \$FF (\d+) \$00 (\d+)", t)
    if m:
        lad = [int(a) for a in m.group(1).split()]
        rep = [int(a) for a in m.group(3).split()]
        half = (lad[15] - lad[0]) / 510
        ladder.append((lad, half))
        print("L%d half=%.1f min step=%d, $77<$80<$88 %s, repeats max diff %d, 4DAC8 off %d %d" % (
            n, half, min(b - a for a, b in zip(lad, lad[1:])), lad[7] < int(m.group(2)) < lad[8],
            max(abs(a - lad[i]) for a, i in zip(rep, (0, 5, 10, 15))), abs(int(m.group(4)) - lad[15]), abs(int(m.group(5)) - lad[0])))
cnt = {}
for n, t in L:
    m = re.search(r"(1DAC\d) sum/code per value: (.*)", t)
    if m:
        mode = m.group(1)
        lad, half = ladder[cnt.get(mode, 0)]
        cnt[mode] = cnt.get(mode, 0) + 1
        vals = [int(a.split("/")[0]) for a in m.group(2).split()]
        step = {"1DAC1": 15, "1DAC2": 5, "1DAC4": 1}[mode]
        worst = max(abs(v - lad[i * step]) for i, v in enumerate(vals))
        other = min(abs(v - lad[j]) for i, v in enumerate(vals) for j in range(16) if j != i * step)
        print("L%d %s n=%d worst |read - own step|=%d (half %.0f) nearest other step %d" % (n, mode, len(vals), worst, half, other))
i = 0
for n, t in L:
    m = re.search(r"every step from SETDACS \$00 to the last repeat: (.*)", t)
    if m:
        v = [int(a) for a in m.group(1).split()]
        print("L%d TT00 %d steps spread %d (half %.0f)" % (n, len(v), max(v) - min(v), ladder[i][1]))
        i += 1
W = [0, 1, 2, 3, 60, 61, 120, 121, 200, 201]
rows = {}
for n, t in L:
    m = re.match(r"\s*(\S+) \(.*?\)\s+run (\d): took (.*?) ; took, r = 1 (.*?) ; ret (.*?) ; end (.*)", t)
    if m:
        rows[(m.group(1), int(m.group(2)))] = (n,) + tuple([int(a) for a in m.group(g).split()] for g in (3, 4, 5, 6))
for (name, run), (n, took, t1, ret, end) in rows.items():
    bad = [w for w, a, b in zip(W, took, t1) if a != b]
    issue = sorted({r - k - 2 - w for w, k, r in zip(W, took, ret)})
    xcf = rows[("XC-F", run)][3]
    print("L%d %-4s run %d took %s r1-diff %s s0-t0-w=%s ret-XCFret max %d end %s" % (
        n, name, run, sorted(set(took)) if len(set(took)) < 3 else took, bad, issue,
        max(abs(a - b) for a, b in zip(ret, xcf)), sorted(set(end)) if len(set(end)) < 3 else [e - w for e, w in zip(end, W)]))
