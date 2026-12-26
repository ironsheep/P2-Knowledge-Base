"""Recompute the BV-46 arm A and BV-45 arm C classes from the raw log lines alone."""
import math
import re
import sys
from collections import Counter, defaultdict

L46, L45 = sys.argv[1], sys.argv[2]


def strip(line):
    return re.sub(r"^\[[^\]]*\] Cog0 ", "", line.rstrip("\n"))


# ---- BV-46 arm A
print("== BV-46 arm A: first settled report recomputed ==")
cell, groups = None, []
for line in open(L46, encoding="utf-8", errors="replace"):
    t = strip(line)
    m = re.match(r"\s+period (\d+) (SINC2 FILTERING|sampling), ([A-Z-]+), ([A-Za-z ]+): hex", t)
    if m:
        cell, groups = m.groups(), []
        t = t.split("report 1;", 1)[1]
    if cell and "computed samples" in t:
        groups = []
        t = t.split("computed samples:", 1)[1]
    if cell and "|" in t and "late lowest" not in t:
        for g in t.split(";"):
            p = [x.strip() for x in g.split("|")]
            if len(p) == 4:
                groups.append(([int(x, 16) for x in p[1].split()], [int(x, 16) for x in p[2].split()], int(p[0], 16), p[3]))
    m = re.search(r"late lowest \$([0-9A-F_]+), highest \$([0-9A-F_]+), margin (\d+) ; first settled, per start: ([\d ]+) ;", t)
    if m and cell:
        lo, hi = (int(m.group(i).replace("_", ""), 16) for i in (1, 2))
        mg = int(m.group(3))
        got = []
        for r, late, _, _ in groups:
            n = 9
            for k in range(8, 0, -1):
                if lo - mg <= r[k - 1] <= hi + mg:
                    n = k
                else:
                    break
            got.append(n)
        printed = [int(x) for x in m.group(4).split()]
        lates = [x for g in groups for x in g[1]]
        ok = got == printed and min(lates) == lo and max(lates) == hi
        r2 = sorted({g[0][1] for g in groups})
        print(cell, "n", len(groups), "settled", sorted(Counter(got).items()), "late", hex(lo), hex(hi), "margin", mg,
              "report2", [hex(x) for x in r2[:3]], "..", hex(r2[-1]), "clk", sorted({g[3] for g in groups}), "AGREES" if ok else "DIFFERS")
        cell = None

# ---- BV-45 arm C
print("== BV-45 arm C ==")
M = 1 << 32
s32 = lambda v: v - M if v & 0x80000000 else v
rot, vec = [], []
for line in open(L45, encoding="utf-8", errors="replace"):
    t = strip(line).strip()
    m = re.match(r"(ROT|VEC) ([0-9A-F]{8}) (\d+) ([0-9A-F]{8}) ([0-9A-F]{8}): ((?:[0-9A-F]{8} )+)s ([0-9A-F]{8})", t)
    if m:
        v = [int(x, 16) for x in m.group(6).split()]
        assert sum(v) % M == int(m.group(7), 16), t[:40]
        (rot if m.group(1) == "ROT" else vec).append((int(m.group(2), 16), int(m.group(3)), int(m.group(4), 16), int(m.group(5), 16), v))
print("ROT", len(rot), "VEC", len(vec))


def cosin(a):
    return math.cos(math.tau * a / 16), math.sin(math.tau * a / 16)


stat = defaultdict(Counter)
worst = defaultdict(float)
firstwrap = None
for L, k, x, y, v in rot:
    corner = 0x80000000 in (x, y)
    sx, sy = s32(x), s32(y)
    if corner:
        sx, sy = (0 if x == 0x80000000 else sx), (0 if y == 0x80000000 else sy)
    for a in range(16):
        c, s = cosin(a)
        for e, r in ((sx * c - sy * s, v[2 * a]), (sx * s + sy * c, v[2 * a + 1])):
            r = s32(r)
            near = round(e)
            fits = -(1 << 31) <= near <= (1 << 31) - 1
            d = r - e
            dw = (r - near + (1 << 31)) % M - (1 << 31)
            key = "corner taken as 0" if corner else ("fits" if fits else "past the range")
            if abs(d) < 3:
                stat[key]["right"] += 1
                worst[key] = max(worst[key], abs(d))
            elif abs(dw) < 3:
                stat[key]["modulo 2^32"] += 1
                if firstwrap is None or L < firstwrap:
                    firstwrap = L
            else:
                stat[key]["OTHER"] += 1
print("QROTATE", {k: dict(v) for k, v in stat.items()}, {k: round(w, 3) for k, w in worst.items()}, "first wrap", hex(firstwrap or 0))
stat, wl, wa = defaultdict(Counter), 0.0, 0.0
for L, k, x, y, v in vec:
    corner = 0x80000000 in (x, y)
    sx, sy = s32(x), s32(y)
    if corner:
        sx, sy = (0 if x == 0x80000000 else sx), (0 if y == 0x80000000 else sy)
    e = math.hypot(sx, sy)
    ea = (math.atan2(sy, sx) / math.tau * M) % M
    dl = v[0] - e
    da = (v[1] - ea + M / 2) % M - M / 2
    stat["corner taken as 0" if corner else "plain"]["right" if abs(dl) < 3 and abs(da) < 3 else "OTHER"] += 1
    if abs(dl) < 3:
        wl = max(wl, abs(dl))
    if abs(da) < 3:
        wa = max(wa, abs(da))
print("QVECTOR", {k: dict(v) for k, v in stat.items()}, "len err", round(wl, 3), "angle err", round(wa, 3), "longest", hex(max(r[0] for r in vec)))
