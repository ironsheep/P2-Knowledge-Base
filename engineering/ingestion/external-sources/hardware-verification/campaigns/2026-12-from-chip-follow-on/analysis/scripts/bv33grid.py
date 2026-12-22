"""BV-33: recompute the table-point errors (grid + first 64 random) from the printed raw results, check raw line
indices and counts, and count the report lines."""
import math, re, sys
from decimal import Decimal, getcontext
getcontext().prec = 45
M = 0xFFFFFFFF
lines = open(sys.argv[1], errors='replace').read().splitlines()

start = next(i for i, l in enumerate(lines) if '=== BV-33' in l)
close = next(i for i, l in enumerate(lines) if '--- end of report' in l)
print('report lines', close - start, 'title at', start + 1, 'closing at', close + 1)

raw, grid, badsum, gap, nraw = {}, {}, 0, 0, 0
for l in lines:
    m = re.search(r'Cog0  (Q[A-Z]+) (rnd|grid) (\d+): ((?:[0-9A-F]{8} )+)s ([0-9A-F]{8})', l)
    if not m:
        continue
    v = [int(x, 16) for x in m.group(4).split()]
    badsum += (sum(v) & M) != int(m.group(5), 16)
    d = raw if m.group(2) == 'rnd' else grid
    have = d.setdefault(m.group(1), [])
    per = 2 if m.group(1) in ('QROTATE', 'QVECTOR') else 1
    # the printed index is the first point's number (grid: within the grid; rnd: within the random set)
    gap += int(m.group(3)) != len(have) // per
    have.extend(v)
    nraw += m.group(2) == 'rnd'
print('random raw lines', nraw, 'bad sums', badsum, 'index gaps', gap)
print('grid longs', {k: len(v) for k, v in grid.items()})
print('random longs', {k: len(v) for k, v in raw.items()})

def rng(s):
    while True:
        s ^= (s << 13) & M
        s ^= s >> 17
        s ^= (s << 5) & M
        yield s

def sx(v):
    return v - (1 << 32) if v & 0x80000000 else v

def serr(r, exact):
    fl = math.floor(exact)
    return sx((r - fl) & M) - float(exact - fl)

PI2 = Decimal('6.283185307179586476925286766559005768394338798750')

def series(x, first, n):
    t = first; s = t
    while abs(t) > Decimal(10) ** -42:
        t = -t * x * x / ((n + 1) * (n + 2)); n += 2; s += t
    return s

def rot(x, y, a):
    t = PI2 * a / (1 << 32)
    if t > PI2 / 2:
        t -= PI2
    c, s = series(t, Decimal(1), 0), series(t, t, 1)
    return x * c - y * s, x * s + y * c

def angle(x, y):
    return math.atan2(y, x) / (2 * math.pi) * 2 ** 32

magRot = [0x7FFFFFFF, 0x10000000, 0x00100000, 0x1000, 100]
magVec = [0x2AAAAAAA, 0x08000000, 0x00080000, 0x800, 50, 1]
dirX = [2, 2, 2, 1, 0, -1, -2, -2, -2, -2, -2, -1, 0, 1, 2, 2]
dirY = [0, 1, 2, 2, 2, 2, 2, 1, 0, -1, -2, -2, -2, -2, -2, -1]
fracs = [0, 3, 5, 7]
LN2 = Decimal(2).ln()
res = {}

def add(name, num, e, args):
    res.setdefault(name, []).append((e, num, args))

# grid
for i in range(80):
    x, a = magRot[i // 16], (i % 16) << 28
    X, Y = rot(x, 0, a)
    add('QROTATE X', i, serr(grid['QROTATE'][2 * i], X), (x, 0, a))
    add('QROTATE Y', i, serr(grid['QROTATE'][2 * i + 1], Y), (x, 0, a))
for i in range(96):
    x, y = dirX[i % 16] * magVec[i // 16], dirY[i % 16] * magVec[i // 16]
    add('QVECTOR length', i, serr(grid['QVECTOR'][2 * i], Decimal(x * x + y * y).sqrt()), (x, y))
    add('QVECTOR angle', i, serr(grid['QVECTOR'][2 * i + 1], angle(x, y)), (x, y))
for i in range(128):
    e, f = i // 4, fracs[i % 4]
    D = (8 + f) << (e - 3) if e >= 3 else (8 + f) >> (3 - e)
    add('QLOG', i, serr(grid['QLOG'][i], Decimal(D).ln() / LN2 * (1 << 27)), hex(D))
    D = (e << 27) | (f << 24)
    add('QEXP', i, serr(grid['QEXP'][i], (Decimal(D) / (1 << 27) * LN2).exp()), hex(D))
# first 64 random points
g = rng(0x2545F491)
for i in range(64):
    n = 1 + 4 * (i & 7)
    x = sx(next(g)) >> n; y = sx(next(g)) >> n; a = next(g)
    X, Y = rot(x, y, a)
    add('QROTATE X', 80 + i, serr(raw['QROTATE'][2 * i], X), (x, y, a))
    add('QROTATE Y', 80 + i, serr(raw['QROTATE'][2 * i + 1], Y), (x, y, a))
g = rng(0x9E3779B9)
for i in range(64):
    n = 1 + 4 * (i & 7)
    x = sx(next(g)) >> n; y = sx(next(g)) >> n
    if x == 0 and y == 0:
        x = 1
    add('QVECTOR length', 96 + i, serr(raw['QVECTOR'][2 * i], Decimal(x * x + y * y).sqrt()), (x, y))
    add('QVECTOR angle', 96 + i, serr(raw['QVECTOR'][2 * i + 1], angle(x, y)), (x, y))
g = rng(0x6C078965)
for i in range(64):
    D = (next(g) | 0x80000000) >> (i & 31)
    add('QLOG', 128 + i, serr(raw['QLOG'][i], Decimal(D).ln() / LN2 * (1 << 27)), hex(D))
g = rng(0x5DEECE6D)
for i in range(64):
    D = ((i & 31) << 27) | (next(g) >> 5)
    add('QEXP', 128 + i, serr(raw['QEXP'][i], (Decimal(D) / (1 << 27) * LN2).exp()), hex(D))

print('table points: name n greatest(point) least(point) <=0.5 <=1 <=2')
for k, v in res.items():
    hi = max(v, key=lambda t: t[0]); lo = min(v, key=lambda t: t[0])
    a = [abs(t[0]) for t in v]
    print(f'{k}: {len(v)} {hi[0]:+.4f}({hi[1]}) {lo[0]:+.4f}({lo[1]}) {sum(x <= .5 for x in a)} {sum(x <= 1 for x in a)} {sum(x <= 2 for x in a)}')

# the printed cases (outside every maximum by the header's rule)
print('cases: line, instruction, case, result name, returned, exact, returned less exact (modulo 2^32)')
op = None
for n, l in enumerate(lines, 1):
    m = re.search(r'arm A: VO-J-204, (Q[A-Z]+),', l)
    if m:
        op = m.group(1)
    m = re.search(r'case (\d+) \(\$(\S+) \$(\S+) \$(\S+)\) -> (.*?) ; exact', l)
    if not m:
        continue
    k = int(m.group(1))
    x, y, a = (int(m.group(i).replace('_', ''), 16) for i in (2, 3, 4))
    got = [int(h.replace('_', ''), 16) for h in re.findall(r'\$([0-9A-F_]+)', m.group(5))]
    if op == 'QROTATE':
        ex = zip(('X', 'Y'), rot(sx(x), sx(y), a))
    elif op == 'QVECTOR':
        an = angle(sx(x), sx(y)) if (x or y) else None
        ex = (('length', Decimal(sx(x) ** 2 + sx(y) ** 2).sqrt()), ('angle', an))
    elif op == 'QLOG':
        ex = (('log', Decimal(x).ln() / LN2 * (1 << 27) if x else None),)
    else:
        ex = (('number', (Decimal(x) / (1 << 27) * LN2).exp()),)
    for r, (name, v) in zip(got, ex):
        if v is None:
            continue
        e = serr(r, v)
        if abs(e) > 0.5:
            print(f'  L{n} {op} case {k} {name}: {r} exact {float(v):.4f} err {e:+.4f}')

# angle error of every random point by vector length, and whether it is one-sided
g = rng(0x9E3779B9); ea = []
for i in range(4096):
    n = 1 + 4 * (i & 7)
    x = sx(next(g)) >> n; y = sx(next(g)) >> n
    if x == 0 and y == 0:
        x = 1
    ea.append((serr(raw['QVECTOR'][2 * i + 1], angle(x, y)), math.hypot(x, y)))
print('angle: below zero', sum(e < -1e-6 for e, _ in ea), 'above zero', sum(e > 1e-6 for e, _ in ea),
      'mean %+.4f' % (sum(e for e, _ in ea) / len(ea)), 'beyond 1 LSB', sum(abs(e) > 1 for e, _ in ea),
      'shortest, longest vector %.1f %.1f' % (min(l for _, l in ea), max(l for _, l in ea)))

# QEXP: largest |error| by the exact result's size
g = rng(0x5DEECE6D); q = []
for i in range(4096):
    D = ((i & 31) << 27) | (next(g) >> 5)
    ex = (Decimal(D) / (1 << 27) * LN2).exp()
    q.append((abs(serr(raw['QEXP'][i], ex)), float(ex), D))
q += [(abs(e), 2 ** (int(a, 16) / 2 ** 27), int(a, 16)) for e, _, a in res['QEXP']]
big = [t for t in q if t[0] >= 1]
print('QEXP points at 1 LSB or more', len(big), 'least exact result among them %.0f (2^%.3f)' % (min(t[1] for t in big), math.log2(min(t[1] for t in big))))
print('QEXP largest |error| where the exact result is below 2^30: %.4f, below 2^29: %.4f' %
      (max(t[0] for t in q if t[1] < 2 ** 30), max(t[0] for t in q if t[1] < 2 ** 29)))
