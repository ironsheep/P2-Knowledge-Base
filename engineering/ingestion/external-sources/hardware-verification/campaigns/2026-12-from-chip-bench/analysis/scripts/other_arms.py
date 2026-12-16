#!/usr/bin/env python3
"""BV-15, arms other than SN: how far does a reference error of the observed size move the figures?
Reads LOG1 (the run-1 log, headless_261215-160516).  Prints, from printed values only:
  DR: Ro dn/up as the program computes it, and again with the pad-path zero re-referenced to the DAC's own
      code-0 reading (the printed ZERO fraction) and with the top re-referenced to the printed FS (990R/600R: no; 124R, 75R: FS);
      the DAC end-to-end scale per code; MID against code/255 and code/256.
  AR: P0's own 1x ADC input as implied by the 150k and the 15k drive (the two nominals' consistency).
  ST: the density ODN steady state against the wd after the overdrive; window half-widths in codes at 10x / 100x
      from the SN slopes; offset in counts converted to codes at those gains.
  DO: d0 - d2 against the span-ratio effect of a bracket shift.
Usage: python3 -I other_arms.py LOG1
"""
import re
import sys

log = open(sys.argv[1], encoding="utf-8", errors="replace").read().splitlines()


def grab(prefix):
    for ln in log:
        if prefix in ln:
            return ln
    raise SystemExit("missing " + prefix)


print("=== DR: Ro with and without re-referencing the zero (ZERO) of the pad path ===")
for mode, nom in (("990R", 990.0), ("600R", 600.0), ("124R", 123.75), ("75R", 75.0)):
    ln = grab("DR %s: FS MID" % mode)
    runs = re.findall(r"\| (\d+) (\d+) (\d+) (\d+) (\d+) (\d+),", ln)
    for i, r in enumerate(runs):
        fs, mid, dn, up, fl, z = (int(v) / 1e6 for v in r)
        rd = (mid - dn) / dn * 1500
        ru = (up - mid) / (1 - up) * 1500

        def rer(f, lo=z, hi=1.0):
            return (f - lo) / (hi - lo)

        # re-reference: DAC's own zero is the pad path's zero, top left at V
        rd2 = (rer(mid) - rer(dn)) / rer(dn) * 1500
        ru2 = (rer(up) - rer(mid)) / (1 - rer(up)) * 1500
        # re-reference both ends to the DAC's own end points (zero and FS)
        rd3 = (rer(mid, z, fs) - rer(dn, z, fs)) / rer(dn, z, fs) * 1500
        ru3 = (rer(up, z, fs) - rer(mid, z, fs)) / (1 - rer(up, z, fs)) * 1500
        print(f" {mode} run {i+1}: Ro dn/up program {rd:8.2f}/{ru:8.2f} ({(rd/nom-1)*100:+.2f}%/{(ru/nom-1)*100:+.2f}%)"
              f" | zero at ZERO {rd2:8.2f}/{ru2:8.2f} ({(rd2/nom-1)*100:+.2f}%/{(ru2/nom-1)*100:+.2f}%)"
              f" | both ends at ZERO,FS {rd3:8.2f}/{ru3:8.2f} ({(rd3/nom-1)*100:+.2f}%/{(ru3/nom-1)*100:+.2f}%)"
              f"  ZERO {z*1e6:.0f} FS {fs*1e6:.0f} ppm; per-code {(fs-z)/255*1e6:.1f} ppm; MID vs 128/255 {(mid-128/255)*1e6:+.0f} ppm, vs 128/256 {(mid-0.5)*1e6:+.0f}")

print("\n=== AR: P0's own 1x input implied by each drive (nominal drive values) ===")
ln = grab("AR 1x: dA dB dA2")
for i, m in enumerate(re.finditer(r"\| (\d+) (\d+) (\d+) (\d+) (\d+) Rx", ln)):
    dA, dB, dA2, dA15, dB15 = (int(v) / 1e6 for v in m.groups())
    r150 = 150000 * dA / (1 - dA)
    r15 = 15000 * dA15 / (1 - dA15)
    rx150 = 150000 / (1 / dB - 1 / dA)
    rx15 = 15000 / (1 / dB15 - 1 / dA15)
    print(f" run {i+1}: R0 from the 150k drive {r150:,.0f}  from the 15k drive {r15:,.0f}  ratio {r150/r15:.3f}; Rx 150k {rx150:,.0f}  15k {rx15:,.0f}")

print("\n=== ST: density at the borrowed code (ODN) against the density after the overdrive (wd) ===")
for g, odn_ln, odh, odl in (("10x", "OD 10x ODN:", "OD 10x ODH:", "OD 10x ODL:"), ("100x", "OD 100x ODN:", "OD 100x ODH:", "OD 100x ODL:")):
    def f(ln, key):
        return [int(x) for x in re.findall(key + r" (\d+)", ln)]
    odn = grab(odn_ln)
    ones = f(odn, "ones")
    tail = f(odn, "tail")
    wdn = f(odn, "wd")
    wdh = f(grab(odh), "wd")
    wdl = f(grab(odl), "wd")
    print(f" {g}: ODN pre-window density {[round(o/496,3) for o in ones]}  ODN class-window wd/256 {[round(w/256,3) for w in wdn]}; ODN tail/4096 {[round(t/4096,3) for t in tail]}")
    print(f"      after overdrive: ODH wd/256 {[round(w/256,3) for w in wdh]}  ODL wd/256 {[round(w/256,3) for w in wdl]}")

print("\n=== ST: what a reference shift moves, in density and in the 10..90 % window ===")
for g, slope, code, rawnull, calnull in (("10x", 1600, 127, 127.375, 127.52), ("100x", 14000, 128, 127.50, 127.517)):
    per_code = slope / 65536
    half = 0.4 / per_code
    print(f" {g}: slope {slope}/code = {per_code*100:.2f} % of the counter per code; the 10..90 % window is +/-{half:.2f} code about the null;"
          f" borrowed code {code} is {code-rawnull:+.3f} from the raw null, {code-calnull:+.3f} from the calibrated one;"
          f" density at the code {0.5+(code-rawnull)*per_code:.3f} (raw ref) / {0.5+ (code-calnull)*per_code + 211.0/65536:.3f} (against 32768 with the calibrated null)")

print("\n=== TH: DAC scale from DR (990R) against the nominal 1/255 ===")
ln = grab("DR 990R: FS MID")
for i, r in enumerate(re.findall(r"\| (\d+) (\d+) (\d+) (\d+) (\d+) (\d+),", ln)):
    fs, mid, dn, up, fl, z = (int(v) for v in r)
    per = (fs - z) / 255
    print(f" run {i+1}: per code {per:.1f} ppm (nominal {1e6/255:.1f}); 75 codes = {75*per/1e6:.4f} of span (nominal {75/255:.4f});"
          f" trip fractions with the DAC's own zero: Dn 88 -> {(z+88*per)/1e6:.4f}, U 163 -> {(z+163*per)/1e6:.4f}")
