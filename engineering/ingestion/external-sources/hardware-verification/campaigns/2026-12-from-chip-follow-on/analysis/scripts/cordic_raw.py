"""Recompute the exact values for BV-33's 4,096 raw random points per operation from the header's rules, and the errors."""
import re, sys, math
from decimal import Decimal, getcontext
getcontext().prec = 45
M = 0xFFFFFFFF
log = open(sys.argv[1], errors='replace').read().splitlines()
raw = {}
bad = 0
for l in log:
    m = re.search(r'Cog0  (Q[A-Z]+) rnd (\d+): ((?:[0-9A-F]{8} )+)s ([0-9A-F]{8})', l)
    if m:
        v = [int(x, 16) for x in m.group(3).split()]
        if sum(v) & M != int(m.group(4), 16):
            bad += 1
        raw.setdefault(m.group(1), []).extend(v)
print({k: len(v) for k, v in raw.items()}, 'bad line sums', bad)

def rng(seed):
    s = seed
    while True:
        s ^= (s << 13) & M
        s ^= s >> 17
        s ^= (s << 5) & M
        yield s

def sx(v):
    return v - (1 << 32) if v & 0x80000000 else v

def serr(r, exact):
    """r modulo 2^32 less a float/Decimal exact value, as a small signed error"""
    fl = math.floor(exact)
    d = (r - fl) & M
    return sx(d) - float(exact - fl)

PI2 = Decimal('6.283185307179586476925286766559005768394338798750')

def dsin(x):
    t = x; s = x; n = 1
    while abs(t) > Decimal(10) ** -42:
        t = -t * x * x / ((n + 1) * (n + 2)); n += 2; s += t
    return s

def dcos(x):
    t = Decimal(1); s = t; n = 0
    while abs(t) > Decimal(10) ** -42:
        t = -t * x * x / ((n + 1) * (n + 2)); n += 2; s += t
    return s

def report(name, es):
    a = [abs(e) for e, _ in es]
    i = max(range(len(a)), key=lambda k: a[k])
    n = len(a)
    print(f'{name}: n {n} max {es[i][0]:+.4f} at {es[i][1]} | min {min(e for e,_ in es):+.4f} max {max(e for e,_ in es):+.4f} '
          f'| <=0.5 {sum(x<=.5 for x in a)} <=1 {sum(x<=1 for x in a)} <=2 {sum(x<=2 for x in a)}')

g = rng(0x2545F491); ex = []; ey = []
for i in range(4096):
    n = 1 + 4 * (i & 7)
    x = sx(next(g)) >> n; y = sx(next(g)) >> n; a = next(g)
    t = PI2 * a / (1 << 32)
    if t > PI2 / 2: t -= PI2
    c, s = dcos(t), dsin(t)
    ex.append((serr(raw['QROTATE'][2*i], x*c - y*s), (n, x, y, hex(a))))
    ey.append((serr(raw['QROTATE'][2*i+1], x*s + y*c), (n, x, y, hex(a))))
report('QROTATE X', ex); report('QROTATE Y', ey)

g = rng(0x9E3779B9); el = []; ea = []
for i in range(4096):
    n = 1 + 4 * (i & 7)
    x = sx(next(g)) >> n; y = sx(next(g)) >> n
    if x == 0 and y == 0: x = 1
    L = Decimal(x*x + y*y).sqrt()
    el.append((serr(raw['QVECTOR'][2*i], L), (x, y)))
    # atan2 in double (53 bits against 32: resolution under 1e-6 LSB), taken modulo a turn
    an = math.atan2(y, x) / (2*math.pi) * 2**32
    ea.append((serr(raw['QVECTOR'][2*i+1], an), (x, y), float(L)))
report('QVECTOR length', el); report('QVECTOR angle', [(e, p) for e, p, _ in ea])
print('angle error by vector length: length range, points, max |error| in LSB of 2^-32 turn, that times the length')
lo = 0
for k in range(0, 32, 2):
    b = [(abs(e), L) for e, _, L in ea if 2**k <= L < 2**(k+2)]
    if b:
        m = max(b)
        print(f'  2^{k}..2^{k+2}: {len(b)} max {m[0]:.4f} at length {m[1]:.1f}')

g = rng(0x6C078965); e = []
LN2 = Decimal(2).ln()
for i in range(4096):
    D = (next(g) | 0x80000000) >> (i & 31)
    e.append((serr(raw['QLOG'][i], Decimal(D).ln() / LN2 * (1 << 27)), hex(D)))
report('QLOG', e)

g = rng(0x5DEECE6D); e = []
for i in range(4096):
    D = ((i & 31) << 27) | (next(g) >> 5)
    e.append((serr(raw['QEXP'][i], (Decimal(D) / (1 << 27) * LN2).exp()), hex(D), D >> 27))
report('QEXP', [(a, b) for a, b, _ in e])
print('QEXP by whole part of D (top 6):', [(w, round(max(abs(a) for a, _, q in e if q == w), 3)) for w in range(26, 32)])
