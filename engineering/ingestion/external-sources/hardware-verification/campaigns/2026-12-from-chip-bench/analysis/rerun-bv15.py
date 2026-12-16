#!/usr/bin/env python3
"""Recompute the BV-15 re-run (log 2) against run 1 (log 1) from the printed raw rows.
Usage: python3 -I rerun-bv15.py <new log> <old log>   (read-only)
Logs: bench/logs/headless_261215-163856.log (the re-run), bench/logs/headless_261215-160516.log (run 1)."""
import re
import sys
from math import ceil

NEW, OLD = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (None, None)


def load(p):
    return open(p, encoding="utf-8", errors="replace").read().split("\n")


def ints(s):
    return [int(x) for x in re.findall(r"-?\d+", s)]


def find(lines, pat):
    return [l for l in lines if re.search(pat, l)]


def body(l):
    return l.split("Cog0", 1)[1] if "Cog0" in l else l


# ---------------------------------------------------------------- integrity
def integrity(lines, tag):
    t = [i for i, l in enumerate(lines) if "=== BV-15" in l]
    e = [i for i, l in enumerate(lines) if "--- end of report:" in l]
    n_claim = int(re.search(r"(\d+) lines above", lines[e[0]]).group(1))
    n_count = e[0] - t[0]
    ts = [re.match(r"\[(\S+)\]", l).group(1) for l in lines[t[0]:e[0] + 2] if l.startswith("[")]
    mono = all(a <= b for a, b in zip(ts, ts[1:]))
    cut = sum(1 for l in lines if "[CUT]" in l)
    ends = [i for i, l in enumerate(lines) if "=== END ===" in l]
    print(f"[{tag}] title line {t[0]+1}, closing line {e[0]+1}; claimed {n_claim}, counted {n_count}; "
          f"timestamps monotone {mono}; CUT {cut}; === END === at {[i+1 for i in ends]}; total lines {len(lines)}")
    dup = len(lines[t[0]:e[0]]) - len(set(lines[t[0]:e[0]]))
    print(f"[{tag}] duplicate report lines: {dup}")


# ---------------------------------------------------------------- sweep rows
def parse_sweep(lines):
    rows = {}
    for l in lines:
        b = body(l)
        m = re.match(r"\s+(PL|TF0|TF1|TN|TNP|PS|PD|PC|CF0|CF1|SN|SNP|D1L|D1H|D1F)\b(.*?):(.*)$", b)
        if not m or "run 1 U" not in m.group(3):
            continue
        key = (m.group(1) + m.group(2)).strip()
        runs = []
        for seg in m.group(3).split("| run")[1:]:
            mm = re.search(r"U (\d+)\.(\d+) Dn (\d+)\.(\d+) ends (\d+)/(\d+)/(\d+)/(\d+) band (\d+)/(\d+) cross (\d+)/(\d+) sum (\d+)", seg)
            g = [int(x) for x in mm.groups()]
            # printed hundredths -> 1/16: value is exact integer code or 1/16 steps (truncated hundredths)
            U16 = ceil(g[0] * 16 + g[1] * 16 / 100 - 1e-9)
            D16 = ceil(g[2] * 16 + g[3] * 16 / 100 - 1e-9)
            runs.append(dict(U16=U16, D16=D16, e0u=g[4], ehu=g[5], ehd=g[6], e0d=g[7], nu=g[8], nd=g[9],
                             tu=g[10], td=g[11], tot=g[12]))
        rows[key] = runs
    return rows


def sum_check(r):
    # U_raw + D_raw = 2*256*16 - tot  (the program's own definition, S: sw_an)
    return r["U16"] + r["D16"] == 2 * 256 * 16 - r["tot"]


def cls(r):
    inside = r["e0u"] == 0 and r["e0d"] == 0 and r["ehu"] == 16 and r["ehd"] == 16
    if inside and r["U16"] == 128 * 16 and r["D16"] == 128 * 16:
        return "FOLLOWS-OUT"
    if r["tot"] == 0:
        return "READS-0"
    if r["tot"] == 512 * 16:
        return "READS-1"
    return "OTHER"


def row_class(runs):
    c = [cls(r) for r in runs]
    return c[0] if len(set(c)) == 1 else "SPLIT"


def th_report(lines, tag):
    rows = parse_sweep(lines)
    print(f"\n[{tag}] sweep rows parsed: {list(rows)}")
    for k, runs in rows.items():
        ok = all(sum_check(r) for r in runs)
        print(f"  {k:32s} sum-identity U+Dn=8192-tot holds all runs: {ok}; "
              f"U/Dn (1/16) per run {[(r['U16'], r['D16']) for r in runs]}; tot {[r['tot'] for r in runs]}; "
              f"band {[(r['nu'], r['nd']) for r in runs]}")
    return rows


def th_verdicts(rows, tag):
    # finder legs as the program defines them
    def inside(r):
        return r["e0u"] == 0 and r["e0d"] == 0 and r["ehu"] == 16 and r["ehd"] == 16
    sn = rows.get("SN P2 A = P1, P1 OUT, K $80")
    snp = rows.get("SNP P2 A = P1, P1 OUT, K $A0 up / $60 down")
    if sn and snp:
        pos = all(inside(r) and r["U16"] == 0xA0 * 16 and r["D16"] == 0x60 * 16 for r in snp)
        neg = all(inside(r) and r["U16"] == 0x80 * 16 and r["D16"] == 0x80 * 16 for r in sn)
        # expected sums from the stand-in's definition
        print(f"[{tag}] finder + leg (SNP U=$A0 Dn=$60 exact, inside, every run): {pos}; "
              f"sums {[r['tot'] for r in snp]} expected (96+160)*16={(96+160)*16}")
        print(f"[{tag}] finder - leg (SN U=Dn=$80 exact, inside, every run): {neg}; "
              f"sums {[r['tot'] for r in sn]} expected (128+128)*16={(128+128)*16}")
    else:
        pos = neg = False
        print(f"[{tag}] SN/SNP rows not in this log")
    # PS
    ps = [v for k, v in rows.items() if k.startswith("PS")]
    if ps:
        ps = ps[0]
        hs = [r["U16"] - r["D16"] for r in ps]
        bandok = [r["nu"] + r["nd"] <= 2 for r in ps]
        inside_ps = all(inside(r) for r in ps)
        print(f"[{tag}] PS H (1/16) {hs} = {[h/16 for h in hs]} codes; band ok {bandok}; own route inside {inside_ps}; "
              f"U {[r['U16']/16 for r in ps]} Dn {[r['D16']/16 for r in ps]}")
        if all(h >= 32 for h in hs) and all(bandok):
            print(f"[{tag}] PS class by the program's rule (H >= 2 codes every run): HYSTERESIS")
    # PD / PC
    for tagp, pref in (("PD", "PD Pin >"), ("PC", "PC Pin > Adj")):
        lv = [0x40, 0x80, 0xC0]
        ks = [k for k in rows if k.startswith(pref)]
        ks.sort(key=lambda k: re.search(r"\$([0-9A-F]{2})", k).group(1))
        if len(ks) != 3:
            continue
        legs_ok = True
        spreads = []
        offs_all = []
        for run in range(3):
            offs = [rows[k][run]["U16"] - lv[i] * 16 for i, k in enumerate(ks)]
            offs_all.append(offs)
            spreads.append(max(offs) - min(offs))
            nb = sum(rows[k][run]["nu"] for k in ks)
            out = any(not inside(rows[k][run]) for k in ks)
            legs_ok &= (nb <= 2) and not out
        dn_off = [[rows[k][run]["D16"] - lv[i] * 16 for i, k in enumerate(ks)] for run in range(3)]
        print(f"[{tag}] {tagp}: U-level (raw 1/16 code) per run {offs_all}; Dn-level {dn_off}; spread {spreads}; "
              f"bands<=2 and inside: {legs_ok}; all counts 0/16 (band 0): {all(rows[k][r]['nu']==0 and rows[k][r]['nd']==0 for k in ks for r in range(3))}")
        if legs_ok and all(s <= 32 for s in spreads):
            print(f"[{tag}] {tagp} class by the program's rule (spread <= 2 codes every run): OFFSET-CONSTANT")
    # TF / CF legs
    for k, want in (("TF0 DAC $00, Pin > $80", 0), ("TF1 DAC $FF, Pin > $80", 512 * 16),
                    ("CF0 DAC $00, Pin > Adj at $80", 0), ("CF1 DAC $FF, Pin > Adj at $80", 512 * 16)):
        if k in rows:
            print(f"[{tag}] {k}: tot {[r['tot'] for r in rows[k]]} want {want} -> {all(r['tot']==want for r in rows[k])}")
    # diagnostic
    ks = {"TN": "TN A = OUT, K $80 (diagnostic)", "TNP": "TNP A = OUT, K $A0 up / $60 down (diagnostic)",
          "D1L": "D1L P1 A = OUT, DIR low, K $80 (diagnostic)", "D1H": "D1H P1 A = OUT, DIR high fast, K $80 (diagnostic)",
          "D1F": "D1F P1 A = OUT, DIR high float, K $80 (diagnostic)"}
    c = {}
    for n, k in ks.items():
        if k in rows:
            c[n] = row_class(rows[k])
    print(f"[{tag}] diagnostic classes: {c}")
    if "TN" in c and "D1L" in c:
        T, Lc, H, F = c["TN"], c["D1L"], c.get("D1H"), c.get("D1F")
        # the header's decision order
        if T == "FOLLOWS-OUT":
            r = "R4"
        elif T != "READS-0":
            r = "R6"
        elif Lc == "FOLLOWS-OUT":
            r = "R5"
        elif Lc != "READS-0":
            r = "R6"
        elif H == "FOLLOWS-OUT" and F == "FOLLOWS-OUT":
            r = "R1"
        elif H == "FOLLOWS-OUT":
            r = "R2"
        elif H == "READS-0" and F == "READS-0":
            r = "R3"
        else:
            r = "R6"
        print(f"[{tag}] header-order reading: {r}")
    return rows


# ---------------------------------------------------------------- other arms
def restore16(v):
    return ceil(round(float(v) * 16, 6))


def lsq(ys, xs):
    n = len(ys)
    sx, sy = sum(xs), sum(ys)
    sxy = sum(x * y for x, y in zip(xs, ys))
    sxx = sum(x * x for x in xs)
    a = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    c = (sy - a * sx) / n
    return max(abs(y - (c + a * x)) for x, y in zip(xs, ys))


def arm_sn(lines, tag):
    out = {}
    for pin, pref in (("P2", r"SN P2 \(P0's DAC drives\)"), ("P0", r"SN P0 \(P2's DAC drives\)")):
        per = []
        for g in ("1x", "3.16x", "10x", "31.6x", "100x"):
            l = [x for x in lines if re.search(pref + r" " + re.escape(g) + r": null code", x)][0]
            vals = re.findall(r"(\d+\.\d+) \((\d+)\)", l)
            per.append([restore16(v[0]) for v in vals])
        for run in range(3):
            ys = [per[g][run] for g in range(5)]
            sp = max(ys) - min(ys)
            res = lsq([float(y) for y in ys], [1000.0, 316.0, 100.0, 32.0, 10.0])
            out[(pin, run)] = (ys, sp, res)
            print(f"[{tag}] SN {pin} run {run+1}: nulls(1/16) {ys} spread {sp}/16={sp/16:.4f} code; resid(c+a/g, x=1000/g) {res/16:.4f} code")
    return out


def arm_dr(lines, tag):
    out = {}
    for nm in ("990R", "600R", "124R", "75R"):
        l = [x for x in lines if re.search(r"DR %s: FS MID" % nm, x)][0]
        for run, seg in enumerate(l.split("|")[1:]):
            v = ints(seg.split("Ro")[0])
            fs, mid, dn, up, fl, zero = v[:6]
            rd = (mid - dn) / dn * 1500
            ru = (up - mid) / (1_000_000 - up) * 1500
            out[(nm, run)] = (fs, mid, dn, up, fl, zero, rd, ru)
            print(f"[{tag}] DR {nm} run {run+1}: FS {fs} MID {mid} ZERO {zero} |FL-MID| {abs(fl-mid)} Ro dn {rd:.2f} up {ru:.2f}")
    return out


def arm_do(lines, tag):
    l = [x for x in lines if "DO P0 own / P2 at U0" in x][0]
    out = {}
    for run, seg in enumerate(l.split("|")[1:]):
        pr = re.findall(r"(\d+)/(\d+)", seg)
        u0, dn, up = pr[0], pr[1], pr[2]
        d0 = int(up[0]) - int(dn[0])
        d2 = int(up[1]) - int(dn[1])
        off = int(re.search(r"OFF (-?\d+)", seg).group(1))
        out[run] = (d0, d2, abs(d0 - d2), off)
        print(f"[{tag}] DO run {run+1}: d0 {d0} d2 {d2} |d0-d2| {abs(d0-d2)} tol {d2//10+1000} OFF {off}")
    l = [x for x in lines if "DOP P0 ADC / P2 own ADC" in x][0]
    for run, seg in enumerate(l.split("|")[1:]):
        p = re.findall(r"(\d+)/(\d+)", seg)
        d0 = int(p[1][0]) - int(p[0][0])
        d2 = int(p[1][1]) - int(p[0][1])
        print(f"[{tag}] DOP run {run+1}: d0 {d0} d2 {d2} |d0-d2| {abs(d0-d2)}")
    return out


def arm_ar(lines, tag):
    out = {}
    for nm in ("1x", "3.16x", "10x", "31.6x", "100x", "+ 150k low", "- float"):
        l = [x for x in lines if re.search(r"AR " + re.escape(nm) + r": dA dB", x)][0]
        for run, seg in enumerate(l.split("|")[1:]):
            v = ints(seg.split("Rx")[0])
            dA, dB, dA2, dA15, dB15 = v[:5]
            rx150 = 150000 / (1e6 / dB - 1e6 / dA) if dB != dA else float("inf")
            rx15 = 15000 / (1e6 / dB15 - 1e6 / dA15) if dB15 != dA15 else float("inf")
            pr = seg.split("Rx")[1].strip()
            out[(nm, run)] = (dA, dB, dA2, dA15, dB15, pr, rx150, rx15)
            print(f"[{tag}] AR {nm} run {run+1}: dA {dA} dB {dB} dA-dB {dA-dB} |dA-dA2| {abs(dA-dA2)} Rx150 {rx150:,.0f} Rx15 {rx15:,.0f} printed {pr}")
    return out


def arm_st(lines, tag):
    out = {}
    for nm in ("10x ODH", "10x ODL", "100x ODH", "100x ODL"):
        l = [x for x in lines if re.search(r"OD " + re.escape(nm) + r":", x)][0]
        segs = l.split("|")[1:]
        g = lambda pat: [int(re.search(pat, s).group(1)) for s in segs]
        out[nm] = dict(S=g(r" S (\d+)"), wd=g(r" wd (\d+)"), we=g(r" we (\d+)"), tail=g(r"tail (\d+)"),
                       ones=g(r"ones (\d+)"), wl=g(r" wl (\d+)"), el=g(r" el (\d+)"))
        o = out[nm]
        print(f"[{tag}] ST {nm}: pre ones {o['ones']} S {o['S']} wd {o['wd']} we {o['we']} tail {o['tail']} wl {o['wl']} el {o['el']}")
    caps = []
    for nm in ("CAP0", "CAP13", "CAPJ", "CAPR"):
        l = [x for x in lines if re.search(nm + r"\b.*:", x) and "edge" in x][0]
        caps.append((nm, re.search(r"edge (\d+) st (\d+)", l).groups()))
    print(f"[{tag}] ST caps {caps}")
    return out


def main():
    A, B = load(NEW), load(OLD)
    print("=== integrity ===")
    integrity(A, "new")
    integrity(B, "old")
    print("\n=== TH new ===")
    ra = th_report(A, "new")
    th_verdicts(ra, "new")
    print("\n=== TH old (run 1; arm was VOID) ===")
    rb = th_report(B, "old")
    th_verdicts(rb, "old")
    # compare raw TH rows old vs new where both exist
    print("\n=== TH rows identical between run 1 and re-run? ===")
    for k in ra:
        if k in rb:
            same = ra[k] == rb[k]
            print(f"  {k:48s} identical raw summary all runs: {same}")
    print("\n=== SN ===")
    sa, sb = arm_sn(A, "new"), arm_sn(B, "old")
    print("\n=== DR ===")
    da, db = arm_dr(A, "new"), arm_dr(B, "old")
    print("\n=== DO ===")
    oa, ob = arm_do(A, "new"), arm_do(B, "old")
    print("\n=== AR ===")
    aa, ab = arm_ar(A, "new"), arm_ar(B, "old")
    print("\n=== ST ===")
    ta, tb = arm_st(A, "new"), arm_st(B, "old")
    # DAC fraction mapping for PS (DR 990R rows, new)
    fs = [da[("990R", r)][0] for r in range(3)]
    zr = [da[("990R", r)][5] for r in range(3)]
    mid = [da[("990R", r)][1] for r in range(3)]
    print("\n=== code -> fraction of span (DR 990R, new) ===")
    for r in range(3):
        slope = (fs[r] - zr[r]) / 255
        print(f"  run {r+1}: ZERO {zr[r]} FS {fs[r]} slope {slope:.1f} ppm/code (nominal 1e6/255 = {1e6/255:.1f}); "
              f"MID predicted {zr[r]+128*slope:.0f} vs read {mid[r]} (diff {mid[r]-(zr[r]+128*slope):.0f} ppm = {(mid[r]-(zr[r]+128*slope))/slope:.2f} code)")
    for r in range(3):
        slope = (fs[r] - zr[r]) / 255
        print(f"  run {r+1}: 75 codes = {75*slope:.0f} ppm of span = {75*slope/1e6:.4f}; nominal 75/255 = {75/255:.4f}; "
              f"U 163 -> {zr[r]+163*slope:.0f}; Dn 88 -> {zr[r]+88*slope:.0f}")
    print(f"  PS U/Dn/H as fractions of 255: {163/255:.4f} {88/255:.4f} {75/255:.4f}; +-1 code each half: H in {74/255:.4f}..{76/255:.4f}")


if __name__ == "__main__":
    main()
