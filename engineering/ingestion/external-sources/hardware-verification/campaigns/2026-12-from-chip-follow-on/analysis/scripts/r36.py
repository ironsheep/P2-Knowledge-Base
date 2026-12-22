import re
from common import load, tail_check

L = load("160008")
tail_check(L, "=== BV-36")
RATE = {"clkfreq/8": (1, 8, 8), "clkfreq/4": (1, 4, 4), "clkfreq/3 (high 1, low 2)": (1, 3, 3),
        "clkfreq/3 (high 2, low 1)": (1, 3, 3), "clkfreq/2.5": (2, 5, 3), "clkfreq/2": (1, 2, 2)}
cell = None
data = {}
for n, t in L:
    m = re.match(r"\s*(clkfreq/\S+(?: \(high \d, low \d\))?) (PERIODS|TICKS) X (\d+)( \[.*?\])?: Z (.*)", t)
    if m:
        cell = (m.group(1), m.group(2), int(m.group(3)), (m.group(4) or "").strip())
        data[cell] = {"line": n, "z": [], "w": []}
    if not cell:
        continue
    d = data[cell]
    if m:
        d["z"] += [r.split() for r in m.group(5).split(" | ")]
    elif t.startswith("Z, runs 5 on "):
        d["z"] += [r.split() for r in t.split("on ", 1)[1].split(" | ")]
    elif t.startswith("clocks less X"):
        s = re.sub(r"^clocks less X(, runs 5 on)? ", "", t)
        d["w"] += [r.split() for r in s.split(" | ")]
for (rate, mode, X, note), d in data.items():
    Q, R, T = RATE[rate]
    gate = X
    if note.startswith("[- leg: 40 short"):
        gate = 1000001
    z = [[int(a) for a in r] for r in d["z"]]
    w = [[int(a) + X for a in r] for r in d["w"]]
    E = -(-gate * Q // R)
    codes = {}
    dz, dclk = [], []
    for zr, wr in zip(z, w):
        for i in range(1, len(zr)):
            if mode == "PERIODS":
                v = zr[i] - E
                c = "OK" if abs(v) <= 2 else "MORE" if v > 0 else "LOSS" if wr[i] * Q // R - zr[i] > 2 else "SHORT"
                dclk.append(wr[i] * Q / R - zr[i])
            else:
                v = zr[i] - gate
                c = "OK" if -2 * T <= v <= 3 * T else "MORE" if v > 0 else "LOSS" if wr[i] - zr[i] > 2 * T else "SHORT"
                dclk.append(wr[i] - zr[i])
            dz.append(v)
            codes[c] = codes.get(c, 0) + 1
    print("L%d %s %s X=%d %s runs=%d judged=%d Z-E %d..%d by-clock-less-Z %.2f..%.2f %s" % (
        d["line"], rate, mode, X, note, len(z), len(dz), min(dz), max(dz), min(dclk), max(dclk), codes))
