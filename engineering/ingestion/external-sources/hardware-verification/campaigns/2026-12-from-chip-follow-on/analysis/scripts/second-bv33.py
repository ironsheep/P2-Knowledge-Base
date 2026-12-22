"""Second reader's recomputation of BV-33: exact values by integer square roots, squaring and bisection."""
import re, sys
from math import isqrt

LOG, SRC = sys.argv[1], sys.argv[2]
P = 200
ONE = 1 << P
M32 = 0xFFFFFFFF
NC, NR = 12, 4096
OPS = ["QROTATE", "QVECTOR", "QLOG", "QEXP"]
OUTN = [["X", "Y"], ["length", "angle"], ["log"], ["number"]]
GRID = [80, 96, 128, 128]


def signed(v):
    return v - (1 << 32) if v & 0x80000000 else v


# ---- exact functions ----
ang = {1: (-ONE, 0), 2: (0, ONE)}            # cos, sin of 2 pi / 2^j
for j in range(3, 70):
    c, s = ang[j - 1]
    ch = isqrt(((ONE + c) // 2) << P)
    ang[j] = (ch, (s << P) // (2 * ch))


def rot(a, b):
    return ((a[0] * b[0] - a[1] * b[1]) >> P, (a[0] * b[1] + a[1] * b[0]) >> P)


def cossin(a):
    v = (ONE, 0)
    for k in range(32):
        if a >> k & 1:
            v = rot(v, ang[32 - k])
    return v


def angle_of(x, y):
    """atan2 in units of 2^32 per turn, scaled by ONE."""
    if x == 0 and y == 0:
        return 0
    q, u, w = 0, x, y
    while not (u > 0 and w >= 0):
        u, w, q = w, -u, q + 1
    v, total = (ONE, 0), q << 30 << P
    for j in range(3, 69):
        t = rot(v, ang[j])
        if t[0] * w - t[1] * u >= -(1 << (P - 120)):
            v = t
            total += 1 << (P + 32 - j)
    return total


roots = [2 * ONE]
for k in range(1, 28):
    roots.append(isqrt(roots[-1] << P))


def exp2(d):
    m = ONE
    for k in range(1, 28):
        if d >> (27 - k) & 1:
            m = (m * roots[k]) >> P
    return m << (d >> 27)


def log2x(d):
    e = d.bit_length() - 1
    m = (d << P) >> e
    f = 0
    for i in range(64):
        m = (m * m) >> P
        f <<= 1
        if m >= 2 * ONE:
            f |= 1
            m >>= 1
    return (e << 27 << P) + ((f << P) >> (64 - 27))


def exact(op, x, y, a):
    if op == 0:
        c, s = cossin(a)
        sx, sy = signed(x), signed(y)
        return [sx * c - sy * s, sx * s + sy * c]
    if op == 1:
        sx, sy = signed(x), signed(y)
        return [isqrt((sx * sx + sy * sy) << (2 * P)), angle_of(sx, sy)]
    if op == 2:
        return [None if x == 0 else log2x(x)]
    return [exp2(x)]


def err4(r, v):
    """error in ten-thousandths, through the rounded table value, as the program prints it"""
    t = (v * 10000 + ONE // 2) >> P
    e = (r * 10000 - t) % (10000 << 32)
    if e >= (10000 << 31):
        e -= 10000 << 32
    return e


def fmt(e):
    s = "+" if e > 0 else ("-" if e < 0 else "")
    return "%s%d.%04d" % (s, abs(e) // 10000, abs(e) % 10000)


# ---- arguments, by the header's rules ----
src = open(SRC).read().split("\n")


def dat(name):
    i = next(n for n, l in enumerate(src) if re.match(r"^%s\s+long\s" % name, l))
    out = []
    while True:
        body = src[i].split("'")[0]
        body = body.split("long", 1)[1]
        for tok in body.split(","):
            tok = tok.strip().replace("_", "")
            m = re.match(r"^(-?)(\$?)([0-9A-Fa-f]+)(\s*<<\s*(\d+))?$", tok)
            v = int(m.group(3), 16 if m.group(2) else 10)
            if m.group(5):
                v <<= int(m.group(5))
            out.append((-v if m.group(1) else v) & M32)
        i += 1
        if not re.match(r"^\s+long\s", src[i]):
            return out


caseArg = dat("caseArg")
seeds = [0x2545F491, 0x9E3779B9, 0x6C078965, 0x5DEECE6D]
DX = [2, 2, 2, 1, 0, -1, -2, -2, -2, -2, -2, -1, 0, 1, 2, 2]
DY = [0, 1, 2, 2, 2, 2, 2, 1, 0, -1, -2, -2, -2, -2, -2, -1]


def build(op):
    pts = [tuple(caseArg[(op * NC + i) * 3:(op * NC + i) * 3 + 3]) for i in range(NC)]
    if op == 0:
        for m in [0x7FFFFFFF, 0x10000000, 0x00100000, 0x00001000, 100]:
            pts += [(m, 0, k << 28) for k in range(16)]
    elif op == 1:
        for m in [0x2AAAAAAA, 0x08000000, 0x00080000, 0x00000800, 50, 1]:
            pts += [((DX[k] * m) & M32, (DY[k] * m) & M32, 0) for k in range(16)]
    elif op == 2:
        for e in range(32):
            pts += [((((8 + f) << e) >> 3) & M32, 0, 0) for f in (0, 3, 5, 7)]
    else:
        for e in range(32):
            pts += [((e << 27) | (f << 24), 0, 0) for f in (0, 3, 5, 7)]
    s = [seeds[op]]

    def rnd():
        v = s[0]
        v ^= (v << 13) & M32
        v ^= v >> 17
        v ^= (v << 5) & M32
        s[0] = v
        return v

    for i in range(NR):
        n = 1 + 4 * (i & 7)
        if op < 2:
            x = (signed(rnd()) >> n) & M32
            y = (signed(rnd()) >> n) & M32
            if op == 0:
                pts.append((x, y, rnd()))
            else:
                if x == 0 and y == 0:
                    x = 1
                pts.append((x, y, 0))
        elif op == 2:
            pts.append(((rnd() | 0x80000000) >> (i & 31), 0, 0))
        else:
            pts.append((((i & 31) << 27) | (rnd() >> 5), 0, 0))
    return pts


def hsh(pts):
    h = 0
    for p in pts:
        for v in p:
            h = (((h << 5) | (h >> 27)) & M32) ^ v
    return h


# ---- the log ----
log = open(LOG).read().split("\n")
text = [(n + 1, l.split("Cog0  ", 1)[1]) for n, l in enumerate(log) if "Cog0  " in l]
title = next(n for n, l in enumerate(log) if "=== BV-33" in l)
closing = next(n for n, l in enumerate(log) if "--- end of report" in l)
print("lines from title to before closing", closing - title, "| closing prints",
      re.search(r"report: (\d+)", log[closing]).group(1), "| L%d title L%d closing" % (title + 1, closing + 1))

res = [{} for _ in OPS]
badsum = rawlines = 0
for n, t in text:
    m = re.match(r"(Q\w+) (grid|rnd) (\d+): (.*) s ([0-9A-F]{8})$", t)
    if m:
        op = OPS.index(m.group(1))
        vals = [int(v, 16) for v in m.group(4).split()]
        rawlines += 1
        badsum += (sum(vals) & M32) != int(m.group(5), 16)
        k = len(OUTN[op])
        base = NC + (GRID[op] if m.group(2) == "rnd" else 0) + int(m.group(3))
        for i in range(len(vals) // k):
            res[op][base + i] = vals[i * k:(i + 1) * k]
cases = {}
cur = None
for n, t in text:
    m = re.match(r"--- arm A: VO-J-204, (\w+),", t)
    if m:
        cur = OPS.index(m.group(1))
    m = re.match(r"\s+case (\d+) \((.*?)\) -> (.*?); exact (.*)$", t)
    if m:
        args = [int(v[1:].replace("_", ""), 16) for v in m.group(2).split()]
        vals = [int(v.replace("_", ""), 16) for v in re.findall(r"\$([0-9A-F_]{9})", m.group(3))]
        cases[(cur, int(m.group(1)))] = (args, vals, m.group(4), n)
        res[cur][int(m.group(1))] = vals
print("raw lines", rawlines, "bad line sums", badsum, "| points with results", [len(r) for r in res])

pts = [build(op) for op in range(4)]
hashes = re.findall(r"arguments' hash \$([0-9A-F_]+), off-chip", "\n".join(log))
for op in range(4):
    casebad = sum(list(pts[op][i]) != cases[(op, i)][0] for i in range(NC))
    print(OPS[op], "args rebuilt: hash %08X, log %s, case args differing %d" % (hsh(pts[op]), hashes[op], casebad))


# ---- table in the source against my values ----
def tabwords():
    i = next(n for n, l in enumerate(src) if l.startswith("tabF"))
    j = next(n for n, l in enumerate(src) if l.startswith("DAT") and "Engine" in l)
    out = []
    for l in src[i:j]:
        m = re.search(r"\bword\s+(.*)", l.split("'")[0])
        if m:
            out += [int(v.strip().replace("_", "")) for v in m.group(1).split(",")]
    return out


def tablongs():
    i = next(n for n, l in enumerate(src) if l.startswith("tabI"))
    j = next(n for n, l in enumerate(src) if n > i and l.startswith("DAT"))
    out = []
    for l in src[i:j]:
        m = re.search(r"\blong\s+(.*)", l.split("'")[0])
        if m:
            out += [int(v.strip().replace("_", "")[1:], 16) for v in m.group(1).split(",")]
    return out


ex = [[exact(op, *pts[op][i]) for i in range(len(pts[op]))] for op in range(4)]
mine = []
for op in range(4):
    for i in range(NC, NC + GRID[op] + 64):
        for v in ex[op][i]:
            t = (v * 10000 + ONE // 2) >> P
            mine.append(((t // 10000) & M32, t % 10000))
tl, tw = tablongs(), tabwords()
print("table entries", len(tl), len(tw), "mine", len(mine), "| entries differing",
      sum((a, b) != m for a, b, m in zip(tl, tw, mine)))

# ---- case lines ----
for op in range(4):
    for i in range(NC):
        args, vals, say, n = cases[(op, i)]
        v = ex[op][i]
        es = []
        for k, r in enumerate(vals):
            if v[k] is None:
                es.append("none")
                continue
            val = v[k] / ONE
            es.append("%.10g (err %s)" % (val, fmt(err4(r, v[k]))))
        print("case", OPS[op], i, "L%d" % n, "exact", ", ".join(es), "| log says", say)


# ---- errors ----
def stats(op, k, idxs):
    es = [(err4(res[op][NC + i][k], ex[op][NC + i][k]), i) for i in idxs]
    hi = max(es, key=lambda t: (t[0], -t[1]))
    lo = min(es, key=lambda t: (t[0], t[1]))
    return es, hi, lo


full = "\n".join(t for _, t in text)
for op in range(4):
    ntab = GRID[op] + 64
    for k in range(len(OUTN[op])):
        es, hi, lo = stats(op, k, range(ntab))
        c = [sum(abs(e) <= b for e, _ in es) for b in (5000, 10000, 20000)]
        head = "%s %s error over the table's %d points: greatest %s at point %d" % (OPS[op], OUTN[op][k], ntab, fmt(hi[0]), hi[1])
        line = next(t for _, t in text if t.startswith("  %s %s error over" % (OPS[op], OUTN[op][k])))
        good = head in line and ("least %s at point %d " % (fmt(lo[0]), lo[1])) in line and line.endswith(
            "up to 0.5: %d, up to 1: %d, up to 2: %d" % tuple(c))
        # groups and quadrants
        ng = GRID[op] // 16 if op < 2 else 0

        def grp(i):
            if op < 2:
                return i // 16 if i < GRID[op] else ng + ((i - GRID[op]) & 7)
            if op == 2:
                return (i // 4 if i < GRID[op] else 31 - ((i - GRID[op]) & 31)) // 4
            return (i // 4 if i < GRID[op] else (i - GRID[op]) & 31) // 4

        want = []
        for g in range(ng + 8 if op < 2 else 8):
            _, h, l = stats(op, k, [i for i in range(ntab) if grp(i) == g])
            want.append((fmt(h[0]), fmt(l[0])))
        got = []
        quad = []
        for _, t in text:
            if t.startswith("  %s %s greatest / least by magnitude" % (OPS[op], OUTN[op][k])):
                got += re.findall(r": ([+-]?[\d.]+) / ([+-]?[\d.]+) n", t)
            if t.startswith("  %s %s greatest / least by quadrant" % (OPS[op], OUTN[op][k])):
                quad = re.findall(r": ([+-]?[\d.]+) / ([+-]?[\d.]+) n", t)
        qwant = []
        if op < 2:
            for q in range(4):
                def quad_i(i):
                    if op == 0:
                        return pts[0][NC + i][2] >> 30
                    return (((ex[1][NC + i][1] * 10000 + ONE // 2) >> P) // 10000 & M32) >> 30
                _, h, l = stats(op, k, [i for i in range(ntab) if quad_i(i) == q])
                qwant.append((fmt(h[0]), fmt(l[0])))
        print("TABLE", OPS[op], OUTN[op][k], "max", fmt(hi[0]), "@", hi[1], "min", fmt(lo[0]), "@", lo[1], "counts", c,
              "| summary line reproduced", good, "| groups", got == want, len(got), "| quadrants", quad == qwant)
    # every printed result, all random points
    for k in range(len(OUTN[op])):
        es, hi, lo = stats(op, k, range(GRID[op] + NR))
        a = [e for e, _ in es]
        print("ALL", OPS[op], OUTN[op][k], "n", len(a), "max", fmt(hi[0]), pts[op][NC + hi[1]], "min", fmt(lo[0]),
              ["%08X" % v for v in pts[op][NC + lo[1]]], "mean %.4f" % (sum(a) / len(a) / 1e4),
              "share |e|<=0.5 %d, <=1 %d, <=2 %d" % tuple(sum(abs(e) <= b for e in a) for b in (5000, 10000, 20000)))
        if op == 3:
            for loW, hiW in ((0, 23), (24, 27), (28, 29), (30, 31)):
                sel = [e for e, i in es if loW <= pts[3][NC + i][0] >> 27 <= hiW]
                print("   QEXP whole part", loW, hiW, "n", len(sel), "max", fmt(max(sel)), "min", fmt(min(sel)))
