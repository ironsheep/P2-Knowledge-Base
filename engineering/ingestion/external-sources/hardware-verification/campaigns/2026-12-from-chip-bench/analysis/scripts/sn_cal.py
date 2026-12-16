#!/usr/bin/env python3
"""BV-15 arm SN: recompute every printed null against the run's own calibrated midpoint.

Reads only the two logs (paths given as arguments).  Prints:
  - per run, per pin: the raw null (as printed, restored to 1/16 code), the count offset
    d = (G+V)/2 - 32768 from the row-0 bracket (the only printed bracket), the calibrated null
    n_cal = n_raw + d / slope  (slope = the printed counts-per-code at the crossing),
    spread and fit residual of n = c + a/g for raw and calibrated,
  - the parameter-free count-offset prediction n_g = n_100x - d*(1/s_g - 1/s_100x)  vs observed,
  - P0 less P2 per gain, raw and calibrated,
  - ST's borrowed codes (round to 1/16 mean, then (x+8)/16) raw vs calibrated.
Usage: python3 -I sn_cal.py LOG1 LOG2
"""
import re
import sys

import os
START = os.environ.get("CAL_START") == "1"
GAINS = ["1x", "3.16x", "10x", "31.6x", "100x"]
GN = [1.0, 3.16, 10.0, 31.6, 100.0]
X = [1000, 316, 100, 32, 10]  # the program's 1000/g (SN's sn_x)


def parse(path):
    txt = open(path, encoding="utf-8", errors="replace").read().splitlines()
    out = {"P2": {}, "P0": {}, "brk": {}}
    for ln in txt:
        m = re.search(r"SN bracket, row P2 1x .*?:(.*)$", ln)
        if m:
            for rm in re.finditer(r"run (\d) P0 (\d+) (\d+) (\d+) (\d+) (\d+) (\d+); P2 (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)", m.group(1)):
                r = int(rm.group(1)) - 1
                v = list(map(int, rm.groups()[1:]))
                out["brk"][r] = {"P0": dict(Z0=v[0], G=v[1], V=v[2], Z1=v[3], G2=v[4], V2=v[5]),
                                 "P2": dict(Z0=v[6], G=v[7], V=v[8], Z1=v[9], G2=v[10], V2=v[11])}
        m = re.search(r"SN (P2|P0) \(P[02]'s DAC drives\) (\S+): null code \(slope\) per run (.*?); brackets", ln)
        if m:
            side, g, rest = m.groups()
            items = re.findall(r"(\d+\.\d+) \((\d+)\)", rest)
            out[side][g] = [(round(float(a) * 16) / 16, int(b)) for a, b in items]
    return out


def fit(ns):
    """least squares n = c + a*x, x = 1000/g (the program's form); returns spread, max residual (codes)."""
    n = len(ns)
    sx = sum(X)
    sn = sum(ns)
    sxn = sum((n * x - sx) * (n * y - sn) for x, y in zip(X, ns))
    sxx = sum((n * x - sx) ** 2 for x in X)
    res = max(abs((n * y - sn) - (n * x - sx) * sxn / sxx) / n for x, y in zip(X, ns))
    return max(ns) - min(ns), res


def main():
    for path in sys.argv[1:]:
        d = parse(path)
        print("=" * 100)
        print(path.split("/")[-1])
        for pin in ("P2", "P0"):
            print("-" * 100)
            print(f"{pin}'s ADC (read through the other pin's 124 ohm DAC)")
            for r in range(3):
                b = d["brk"][r][pin]
                mid_cal_s = (b["G"] + b["V"]) / 2
                mid_cal_e = (b["G2"] + b["V2"]) / 2
                mid_cal = mid_cal_s if START else (mid_cal_s + mid_cal_e) / 2
                off = mid_cal - 32768
                raw = [d[pin][g][r][0] for g in GAINS]
                sl = [d[pin][g][r][1] for g in GAINS]
                cal = [n + off / s for n, s in zip(raw, sl)]
                sp_r, rs_r = fit(raw)
                sp_c, rs_c = fit(cal)
                # parameter-free count-offset prediction anchored on 100x
                pred = [raw[4] - off * (1 / s - 1 / sl[4]) for s in sl]
                print(f" run {r+1}: G {b['G']}/{b['G2']} V {b['V']}/{b['V2']}  mid_cal {mid_cal:.1f}  offset vs 32768 = {off:+.1f} counts")
                print("   raw nulls ", " ".join(f"{x:8.4f}" for x in raw), f" spread {sp_r:.4f}  c+a/g resid {rs_r:.3f}")
                print("   slopes    ", " ".join(f"{x:8d}" for x in sl))
                print("   cal nulls ", " ".join(f"{x:8.4f}" for x in cal), f" spread {sp_c:.4f}  c+a/g resid {rs_c:.3f}")
                print("   shift d/s ", " ".join(f"{off / s:8.4f}" for s in sl))
                print("   count-offset prediction (anchored at 100x)", " ".join(f"{x:8.4f}" for x in pred),
                      " max |obs-pred| %.3f" % max(abs(a - b2) for a, b2 in zip(raw, pred)))
        print("-" * 100)
        print("P0 null less P2 null, per gain (raw / calibrated), per run")
        for r in range(3):
            row = []
            for gi, g in enumerate(GAINS):
                o = {}
                for pin in ("P2", "P0"):
                    b = d["brk"][r][pin]
                    off = (b["G"] + b["V"] + b["G2"] + b["V2"]) / 4 - 32768
                    n, s = d[pin][g][r]
                    o[pin] = (n, n + off / s)
                row.append(f"{g}: {o['P0'][0]-o['P2'][0]:+.3f}/{o['P0'][1]-o['P2'][1]:+.3f}")
            print(f" run {r+1}: " + "  ".join(row))
        print("-" * 100)
        print("ST borrowed code: P2 null at 10x / 100x, mean of 3 runs in 1/16 code, then (x+8)/16 as the program does")
        for gi in (2, 4):
            g = GAINS[gi]
            raw16 = []
            cal16 = []
            for r in range(3):
                b = d["brk"]["%d" % r if False else r]["P2"]
                off = (b["G"] + b["V"] + b["G2"] + b["V2"]) / 4 - 32768
                n, s = d["P2"][g][r]
                raw16.append(round(n * 16))
                cal16.append(round((n + off / s) * 16))
            rr = (sum(raw16) // 3 + 8) // 16
            cc = (sum(cal16) // 3 + 8) // 16
            print(f" {g}: raw mean {sum(raw16)/48:.4f} -> code {rr};  calibrated mean {sum(cal16)/48:.4f} -> code {cc}")


main()
