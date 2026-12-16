#!/usr/bin/env python3
"""Run-to-run ranges, run 1 vs re-run (read-only). Usage: python3 -I rerun-bv15-summary.py <new log> <old log>
Needs rerun-bv15.py in the same folder. Logs: bench/logs/headless_261215-163856.log (the re-run),
bench/logs/headless_261215-160516.log (run 1)."""
import contextlib
import importlib.util
import io
import os
import re
import sys

NEW, OLD = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location(
    "rr", os.path.join(os.path.dirname(os.path.abspath(__file__)), "rerun-bv15.py"))
rr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rr)

A, B = rr.load(NEW), rr.load(OLD)
with contextlib.redirect_stdout(io.StringIO()):
    da, db = rr.arm_dr(A, "n"), rr.arm_dr(B, "o")
    oa, ob = rr.arm_do(A, "n"), rr.arm_do(B, "o")
    aa, ab = rr.arm_ar(A, "n"), rr.arm_ar(B, "o")
    ta, tb = rr.arm_st(A, "n"), rr.arm_st(B, "o")
    sa, sb = rr.arm_sn(A, "n"), rr.arm_sn(B, "o")

nom = {"990R": 990.0, "600R": 600.0, "124R": 123.75, "75R": 75.0}
band33 = (956522, 1047619)
band20 = (579710, 634921)


def rng(v):
    return f"{min(v)}..{max(v)}"


print("== DR ==")
for nm in nom:
    for tag, d in (("new", da), ("old", db)):
        dn = [d[(nm, r)][6] for r in range(3)]
        up = [d[(nm, r)][7] for r in range(3)]
        dev = [100 * (x / nom[nm] - 1) for x in dn + up]
        fs = [d[(nm, r)][0] for r in range(3)]
        fl = [abs(d[(nm, r)][4] - d[(nm, r)][1]) for r in range(3)]
        b = band33 if nm in ("990R", "124R") else band20
        inb = all(b[0] <= x <= b[1] for x in fs)
        print(f"{nm} {tag}: Ro dn {min(dn):.2f}..{max(dn):.2f} up {min(up):.2f}..{max(up):.2f}; dev {min(dev):+.2f}%..{max(dev):+.2f}%; "
              f"FS {rng(fs)} in band {inb}; max|FL-MID| {max(fl)}")
print("union dev over both runs, all modes:")
allv = []
for nm in nom:
    for d in (da, db):
        for r in range(3):
            allv += [100 * (d[(nm, r)][6] / nom[nm] - 1), 100 * (d[(nm, r)][7] / nom[nm] - 1)]
print(f"  {min(allv):+.2f}% .. {max(allv):+.2f}%")
for tag, d in (("new", da), ("old", db)):
    print(tag, "Ro/990R(dn) per run:", [
        [round(d[(nm, r)][6] / d[("990R", r)][6], 4) for nm in ("600R", "124R", "75R")] for r in range(3)])
    print(tag, "step FS-MID, MID-ZERO min:", min(d[(nm, r)][0] - d[(nm, r)][1] for nm in nom for r in range(3)),
          min(d[(nm, r)][1] - d[(nm, r)][5] for nm in nom for r in range(3)))

print("\n== DR 15k source row (down-pull Ro) ==")
for tag, L in (("new", A), ("old", B)):
    l = [x for x in L if "DR 15k source" in x][0]
    vals = [rr.ints(seg.split("Ro")[0]) for seg in l.split("|")[1:]]
    dn = [(v[1] - v[2]) / v[2] * 1500 for v in vals]
    print(tag, [f"{x:.0f}" for x in dn], "resolved by", [v[1] - v[2] for v in vals])
    print(tag, "Ro/Rl (down)", [f"{x/1500:.2f}" for x in dn])

print("\n== DO ==")
for tag, o in (("new", oa), ("old", ob)):
    d0 = [o[r][0] for r in range(3)]
    d2 = [o[r][1] for r in range(3)]
    dd = [o[r][2] for r in range(3)]
    off = [o[r][3] for r in range(3)]
    print(f"{tag}: d0 {rng(d0)} d2 {rng(d2)} |d0-d2| {rng(dd)} ({max(dd)/min(d2)*100:.3f}% of d2) OFF {rng(off)}")
g, v = 11368, 54618
print(f"new OFF vs -G/(V-G) with the DO run-1 bracket start (G {g}, V {v}): {-g/(v-g)*1e6:.0f}")
g, v = 11346, 54615
print(f"old OFF vs -G/(V-G) (G {g}, V {v}): {-g/(v-g)*1e6:.0f}")

print("\n== AR ==")
names = ["1x", "3.16x", "10x", "31.6x", "100x", "+ 150k low"]
for nm in names:
    row = []
    for tag, a in (("new", aa), ("old", ab)):
        if nm == "100x":
            rx = [int(a[(nm, r)][5].split()[0]) for r in range(3)]
        else:
            rx = [int(a[(nm, r)][5].split()[0]) for r in range(3)]
        dd = [a[(nm, r)][0] - a[(nm, r)][1] for r in range(3)]
        r150 = [a[(nm, r)][6] for r in range(3)]
        r15 = [a[(nm, r)][7] for r in range(3)]
        row.append(f"{tag}: printed Rx {rng(rx)}; dA-dB {rng(dd)}; Rx150 {min(r150):,.0f}..{max(r150):,.0f}; Rx15 {min(r15):,.0f}..{max(r15):,.0f}; "
                   f"ratio150/15 run1 {r150[0]/r15[0]:.3f}")
    print(nm, "|", " || ".join(row))
for tag, a in (("new", aa), ("old", ab)):
    print(tag, "max |dA-dA2| over all rows:", max(abs(a[(nm, r)][0] - a[(nm, r)][2]) for nm in names + ["- float"] for r in range(3)),
          "float dA-dB:", [a[("- float", r)][0] - a[("- float", r)][1] for r in range(3)],
          "dA min over rows:", min(a[(nm, r)][0] for nm in names + ["- float"] for r in range(3)))

print("\n== ST ==")
for nm in ("10x ODH", "10x ODL", "100x ODH", "100x ODL"):
    for tag, t in (("new", ta), ("old", tb)):
        o = t[nm]
        print(f"{nm} {tag}: S {rng(o['S'])} wd {rng(o['wd'])} we {rng(o['we'])} tail {rng(o['tail'])} wl {rng(o['wl'])} el {rng(o['el'])} pre {rng(o['ones'])}")
    # class checks, program bands
    for tag, t in (("new", ta), ("old", tb)):
        o = t[nm]
        rail1 = nm.endswith("ODH")
        pre_ok = all(x == (496 if rail1 else 0) for x in o["ones"])
        wd_ok = all(26 <= x <= 230 for x in o["wd"])
        we_ok = all(4 <= x <= 28 for x in o["we"])
        tl = 4096 // 2
        tail_ok = all(410 <= x <= 3686 for x in o["tail"])
        late_ok = all(26 <= x <= 230 for x in o["wl"]) and all(4 <= x <= 28 for x in o["el"])
        print(f"   {tag} class check: pre on right rail {pre_ok}, wd in 26..230 {wd_ok}, we in 4..28 {we_ok}, tail in 410..3686 {tail_ok}, finder late {late_ok}")

print("\n== SN nulls (1/16) per gain, per pin, ranges over 3 runs ==")
for pin in ("P2", "P0"):
    for tag, s in (("new", sa), ("old", sb)):
        per_gain = [[s[(pin, r)][0][g] for r in range(3)] for g in range(5)]
        print(pin, tag, "nulls:", [f"{min(x)/16:.4f}..{max(x)/16:.4f}" for x in per_gain],
              "spread", [f"{s[(pin, r)][1]/16:.4f}" for r in range(3)],
              "resid", [f"{s[(pin, r)][2]/16:.3f}" for r in range(3)])
# P0 less P2 per gain per run (sixteenths)
for tag, s in (("new", sa), ("old", sb)):
    print(tag, "P0 less P2, codes, per gain (runs 1..3):",
          [[round((s[("P0", r)][0][g] - s[("P2", r)][0][g]) / 16, 3) for r in range(3)] for g in range(5)])
# step between 1x and 3.16x and the 10x-100x flatness
for pin in ("P2", "P0"):
    for tag, s in (("new", sa), ("old", sb)):
        st = [(s[(pin, r)][0][1] - s[(pin, r)][0][0]) / 16 for r in range(3)]
        fl = [(max(s[(pin, r)][0][2:]) - min(s[(pin, r)][0][2:])) / 16 for r in range(3)]
        print(pin, tag, "1x->3.16x step", [f"{x:.3f}" for x in st], "10x..100x range", [f"{x:.3f}" for x in fl])
