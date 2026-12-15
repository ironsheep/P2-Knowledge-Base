#!/usr/bin/env python3
"""Recompute the BV-15 Group B figures from the raw log lines (read-only).
Usage: python3 -I recompute.py <log path>"""
import re
import sys
from fractions import Fraction
from math import ceil

LOG = sys.argv[1]
lines = open(LOG, encoding="utf-8", errors="replace").read().split("\n")


def L(n):
    return lines[n - 1]


def ints(s):
    return [int(x) for x in re.findall(r"-?\d+", s)]


print("== SN: nulls (1/16 code restored from the printed hundredths), spread, fits ==")
gains_x = [1000, 316, 100, 32, 10]          # the program's x = 1000/gain
gains_real = [1.0, 1 / 3.16, 0.1, 1 / 31.6, 0.01]


def restore(v):
    return ceil(round(float(v) * 16, 6))


def lsq_resid(ys, xs):
    n = len(ys)
    sx = sum(xs)
    sy = sum(ys)
    sxy = sum(x * y for x, y in zip(xs, ys))
    sxx = sum(x * x for x in xs)
    a = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    c = (sy - a * sx) / n
    return [y - (c + a * x) for x, y in zip(xs, ys)], c, a


sn_rows = {"P2": range(43, 48), "P0": range(48, 53)}
for pin, rng in sn_rows.items():
    per_gain = []
    for ln in rng:
        vals = re.findall(r"(\d+\.\d+) \(\d+\)", L(ln))
        per_gain.append([restore(v) for v in vals])
    for run in range(3):
        ys = [per_gain[g][run] for g in range(5)]
        spread = max(ys) - min(ys)
        r_prog, c1, a1 = lsq_resid([float(y) for y in ys], [float(x) for x in gains_x])
        r_real, c2, a2 = lsq_resid([float(y) for y in ys], gains_real)
        # step model A: 1x alone vs the rest (2 parameters)
        rest = ys[1:]
        m = sum(rest) / len(rest)
        resA = max(abs(y - m) for y in rest)
        # step model B: 1x and 3.16x free, flat from 10x (3 parameters)
        rest = ys[2:]
        m = sum(rest) / len(rest)
        resB = max(abs(y - m) for y in rest)
        print(f"{pin} run {run+1}: n16 {ys} spread {spread}/16={spread/16:.4f} code; "
              f"c+a/g (x=1000/g) max|resid| {max(abs(r) for r in r_prog)/16:.4f} code; "
              f"(x=1/nominal gain) {max(abs(r) for r in r_real)/16:.4f} code; "
              f"step 1x|rest (2 par) {resA/16:.4f}; flat from 10x, 1x and 3.16x free (3 par) {resB/16:.4f}; "
              f"gap 1x->3.16x {(ys[1]-ys[0])/16:.4f}, 10x..100x range {(max(ys[2:])-min(ys[2:]))/16:.4f}")

print("\n== SN: ADC-load order of magnitude (NOT a measurement) ==")
print("node shift in codes if the ADC input load returns to GIO: code_null * Rdac / Rx, Rdac = 123.75 ohm nominal, null ~127.5")
for label, rx in [("1x 150k-drive Rx 504k", 504432), ("100x 15k-drive Rx 23738", 23738), ("100x 150k-drive Rx 5754", 5754)]:
    print(f"  {label}: {127.5*123.75/rx:.3f} code (0 if the load returns to the null level itself)")

print("\n== SN: P0 less P2 sub-reading and lend ==")
print("  lend 10x:", (2038 + 8) // 16, " 100x:", (2040 + 8) // 16)

print("\n== DR: Ro from the raw FS MID DN UP FL ZERO ==")
rows = {"990R": (82, 990), "600R": (83, 600), "124R": (84, Fraction(495, 4)), "75R": (85, 75)}
for name, (ln, nom) in rows.items():
    segs = L(ln).split("|")[1:]
    for run, seg in enumerate(segs):
        v = ints(seg.split("Ro")[0])
        fs, mid, dn, up, fl, zero = v[:6]
        rd = (mid - dn) / dn * 1500
        ru = (up - mid) / (1_000_000 - up) * 1500
        printed = re.findall(r"Ro (\S+)/(\S+)", seg)[0]
        print(f"  {name} run {run+1}: down {rd:.2f} up {ru:.2f} (printed {printed[0]}/{printed[1]}); "
              f"dev {100*(rd/float(nom)-1):+.2f}% / {100*(ru/float(nom)-1):+.2f}%; FS {fs}; |FL-MID| {abs(fl-mid)}; "
              f"FS>MID>ZERO steps {fs-mid} {mid-zero}")
segs = L(86).split("|")[1:]
for run, seg in enumerate(segs):
    v = ints(seg.split("Ro")[0])
    fs, mid, dn, up, fl, zero = v[:6]
    print(f"  15k run {run+1}: down {(mid-dn)/dn*1500:.1f} up {(up-mid)/(1_000_000-up)*1500:.1f}; |FL-MID| {abs(fl-mid)}")
print("  Ro ratio to 990R (down) per run:")
for run in range(3):
    base = None
    out = []
    for name, (ln, nom) in rows.items():
        seg = L(ln).split("|")[1:][run]
        v = ints(seg.split("Ro")[0])
        fs, mid, dn, up = v[0], v[1], v[2], v[3]
        rd = (mid - dn) / dn * 1500
        if name == "990R":
            base = rd
        out.append(f"{name} {rd/base:.4f} (nominal {float(nom)/990:.4f})")
    print("   ", run + 1, "; ".join(out))

print("\n== DO: d0 and d2 ==")
segs = L(105).split("|")[1:]
for run, seg in enumerate(segs):
    pairs = re.findall(r"(\d+)/(\d+)", seg)
    u0, dn, up = pairs[0], pairs[1], pairs[2]
    d0 = int(up[0]) - int(dn[0])
    d2 = int(up[1]) - int(dn[1])
    tol = d2 // 10 + 1000
    print(f"  run {run+1}: d0 {d0} d2 {d2} |d0-d2| {abs(d0-d2)} ({abs(d0-d2)/d2*100:.3f}% of d2) tolerance {tol}; "
          f"U0 {u0[0]}/{u0[1]}")
segs = L(106).split("|")[1:]
for run, seg in enumerate(segs):
    p = re.findall(r"(\d+)/(\d+)", seg)
    d0 = int(p[1][0]) - int(p[0][0])
    d2 = int(p[1][1]) - int(p[0][1])
    print(f"  DOP run {run+1}: d0 {d0} d2 {d2} |d0-d2| {abs(d0-d2)}")
g = -11346 / (54615 - 11346)
print(f"  OFF check -G/(V-G) with run 1 DO bracket P0 G 11346 V 54615: {g*1e6:.0f} ppm (printed -262220)")

print("\n== AR: Rx per gain, per drive, per run ==")
RD150, RD15 = 150000, 15000
names = ["1x", "3.16x", "10x", "31.6x", "100x", "+150k", "-float"]
for i, ln in enumerate(range(117, 124)):
    segs = L(ln).split("|")[1:]
    for run, seg in enumerate(segs):
        v = ints(seg.split("Rx")[0])
        dA, dB, dA2, dA15, dB15 = v[:5]
        rx150 = RD150 / (1e6 / dB - 1e6 / dA) * 1e6 if False else RD150 / (1 / (dB / 1e6) - 1 / (dA / 1e6))
        rx15 = RD15 / (1 / (dB15 / 1e6) - 1 / (dA15 / 1e6)) if dB15 != dA15 else float("inf")
        printed = seg.split("Rx")[1].strip()
        print(f"  {names[i]} run {run+1}: dA {dA} dB {dB} dA-dB {dA-dB} dA2-dA {dA2-dA}; Rx(150k) {rx150:,.0f}; "
              f"dA15 {dA15} dB15 {dB15}; Rx(15k) {rx15:,.0f}; printed {printed}")
print("  Rx ratio 150k-drive / 15k-drive, run 1 (1x..100x):")
for i, ln in enumerate(range(117, 122)):
    seg = L(ln).split("|")[1]
    v = ints(seg.split("Rx")[0])
    dA, dB, dA2, dA15, dB15 = v[:5]
    rx150 = RD150 / (1 / (dB / 1e6) - 1 / (dA / 1e6))
    rx15 = RD15 / (1 / (dB15 / 1e6) - 1 / (dA15 / 1e6))
    print(f"    {names[i]}: {rx150:,.0f} / {rx15:,.0f} = {rx150/rx15:.3f}")
seg = L(123).split("|")[1]
v = ints(seg.split("Rx")[0])
print("  - float run 1 bound Rx above (dA-1000):", f"{RD150/(1/((v[0]-1000)/1e6)-1/(v[0]/1e6)):,.0f}", "printed 88809946")
print("  max |dA - dA2| over rows 117..123:",
      max(abs(ints(s.split('Rx')[0])[0] - ints(s.split('Rx')[0])[2]) for ln in range(117, 124) for s in L(ln).split("|")[1:]))

print("\n== ST: S, wd, we, tail from the OD rows ==")
for ln, name in [(180, "10x ODH"), (181, "10x ODL"), (188, "100x ODH"), (189, "100x ODL"),
                 (193, "100x ODS"), (185, "10x ODS")]:
    segs = L(ln).split("|")[1:]
    S = [int(re.search(r" S (\d+)", s).group(1)) for s in segs]
    wd = [int(re.search(r" wd (\d+)", s).group(1)) for s in segs]
    we = [int(re.search(r" we (\d+)", s).group(1)) for s in segs]
    tail = [int(re.search(r"tail (\d+)", s).group(1)) for s in segs]
    pre = [re.search(r"pre (-?\d+) ones (\d+)", s).groups() for s in segs]
    print(f"  {name}: S {S} wd {wd} we {we} tail {tail} pre/ones {pre}")
allS = []
for ln in (180, 181, 188, 189):
    for s in L(ln).split("|")[1:]:
        allS.append(int(re.search(r" S (\d+)", s).group(1)))
print(f"  first-off-rail S over the four rows: min {min(allS)} max {max(allS)}; W + 28 = {512+28}; 540/200e6 = {540/200e6*1e6:.2f} us")
print("  densities: 10x wd 125-126 /256 =", f"{125/256:.3f}-{126/256:.3f}", "; 100x wd 152-155 /256 =", f"{152/256:.3f}-{155/256:.3f}")
print("  ODN pre ones /496: 10x 243-244 ->", f"{243/496:.3f}-{244/496:.3f}", "; 100x 298-299 ->", f"{298/496:.3f}-{299/496:.3f}")
print("  CAP rows edge / st:", [re.search(r"edge (\d+) st (\d+)", L(ln)).groups() for ln in (172, 173, 174, 175)])
