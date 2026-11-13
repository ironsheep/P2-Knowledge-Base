"""Plan count, run-time estimate and hand-trace numbers for the P-N long-tap build.

Mirrors the program's plan loops (run_n1), its per-run limit (leg) and its
judging formulas (pred_c, fit_ladder's implied c, the FITS rule) so the
numbers in pn-design.md section V4 can be re-derived.  It estimates; it does
not time silicon.  The two reports (interim and final) are not modelled.
Program: campaigns/2026-11-evidence-trust/tests/test-evidence-trust-pn-filter-lag-wrap-order.spin2
Run: python3 -I engineering/analysis/2026-11-12-evidence-trust-v2-rig-design/pn-v4-plan.py
"""

NFF = [2, 3, 5, 8]
CLK = 200_000_000
SHORT_RUN_S = 0.0106 + 0.0039   # per-run overhead (Visit-2 short-run rate) + one streamed RAW line


def lad_lens(t):
    return [0, 1, 2, 3] if t <= 4 else [0, 3]


def nph_ft(t):
    return (1 << t) if t <= 2 else 8


def plan():
    cells = []
    for rp in range(3):
        cells.append(("CTLT", "T", 4, 0, 0))
    for l in range(4):
        for rp in range(3):
            cells.append(("CTLT", "T", 0, l, 0))
    for rp in range(3):
        cells.append(("CTLT", "T", 0, 2, 3))
    for xs in range(4):
        cells.append(("NIB", "P", 4, 0, 0))
    for rp in range(2):
        cells.append(("CTLP", "P", 4, 0, 0))
    for l in range(4):
        for rp in range(2):
            cells.append(("CTLP", "P", 0, l, 0))
    for r in range(4):
        for rp in range(2):
            cells.append(("SEL", "P", r, 0, 0))
    for t in range(1, 8):
        for l in lad_lens(t):
            for i in range(1 << t):
                cells.append(("LAD", "P", 0, l, t))
    for r in range(1, 4):
        for t in (1, 2, 4, 5, 6, 7):
            for l in (0, 3):
                for i in range(nph_ft(t)):
                    cells.append(("FT", "P", r, l, t))
    for t in (8, 9, 11, 12, 13, 15, 16, 17, 18, 20, 21):
        for i in range(10):
            cells.append(("SWEEP", "P", 0, 0, t))
    for t in (10, 14, 19, 22):
        for r in range(4):
            for l in range(4):
                for i in range(10):
                    cells.append(("LONG", "P", r, l, t))
    return cells


def cell_seconds(kind, l, t):
    """Measurement time of one run: settle + wait to XINIT (about P) + capture."""
    if kind == "T" or t <= 7:
        return SHORT_RUN_S
    n = NFF[l]
    p = 1 << t
    k = 1 << (t - 7)
    clocks = 2 * (n + 2) * p + p + (2 * n + 3) * p + 192 * k
    return SHORT_RUN_S + clocks / CLK


def run_limit_ms(l, t):
    """The program's per-run limit (leg): 300 + 2 * (settle_ms + (2P + xlead + cnt*K) / 200_000)."""
    n = NFF[l]
    p = 1 << t
    klog = t - 7 if t > 7 else 0
    np_ = 1 if t > 7 else 2
    hh = max((n + 2) * p, 64)
    cnt = 64 + (2 * np_ - 1) * (hh >> klog) + (((n + 1) * p) >> klog) + 128
    cnt = (cnt + 7) & ~7
    settle_us = 100 + (2 * (n + 2) * p) // 200
    xlead = 64 << klog
    return 300 + 2 * (settle_us // 1000 + (2 * p + xlead + (cnt << klog)) // 200_000)


def pred(n, t, c, psi):
    p = 1 << t
    return (n - 1) * p + (((p >> 1) - c - psi) & (p - 1)) + 2


def implied_c(lag, n, t, psi):
    p = 1 << t
    d = lag - (n - 1) * p - 2
    if d < 0 or d >= p:
        return None
    return ((p >> 1) - psi - d) & (p - 1)


def quantised(lam, k, rho):
    """Measured lag when REF arrives rho clocks after a sample instant (0 <= rho < k)."""
    # first sample index at or after an arrival at offset x from the grid: ceil(x / k)
    jr = -(-rho // k)
    jf = -(-(rho + lam) // k)
    return k * (jf - jr)


def main():
    cells = plan()
    groups = {}
    for g, *_ in cells:
        groups[g] = groups.get(g, 0) + 1
    print("PLAN runs", len(cells), groups)

    tot = {}
    for g, kind, r, l, t in cells:
        key = g if g != "LONG" else "LONG T%d" % t
        tot[key] = tot.get(key, 0.0) + cell_seconds(kind, l, t)
    for key in tot:
        print("TIME %-10s %7.1f s" % (key, tot[key]))
    print("TIME total %7.1f s" % sum(tot.values()))
    print("LONGEST run %.3f s; LIMIT tap 22 L3 %d ms, tap 7 L3 %d ms"
          % (max(cell_seconds(kind, l, t) for _, kind, _, l, t in cells),
             run_limit_ms(3, 22), run_limit_ms(3, 7)))

    # worst-case samples per capture
    worst = 0
    for g, kind, r, l, t in cells:
        if kind == "T":
            continue
        n = NFF[l]
        p = 1 << t
        klog = t - 7 if t > 7 else 0
        np_ = 1 if t > 7 else 2
        hh = max((n + 2) * p, 64)
        cnt = 64 + (2 * np_ - 1) * (hh >> klog) + (((n + 1) * p) >> klog) + 128
        cnt = (cnt + 7) & ~7
        worst = max(worst, cnt)
    print("WORST samples per capture", worst)

    # ---- hand-trace numbers (constructed delta = 4; target-frame c = 10) ----
    delta = 4
    c_tr = 10
    c_g = c_tr - delta
    print("TRACE frame: c_tr", c_tr, "delta", delta, "c (GETCT frame)", c_g)

    # c-fixing cell: Visit-2 RAW #112, LAD f0 L0 T3 phi5, lag 15 on 4 edges
    t, n, phi, lag = 3, 2, 5, 15
    psi = (phi + delta) & ((1 << t) - 1)
    print("TRACE LAD T3 L0 phi5: psi", psi, "D", lag - (n - 1) * 8 - 2,
          "implied c mod 8", implied_c(lag, n, t, psi), "pred", pred(n, t, c_g, psi))
    # the same cell under every phase: one implied c (the ladder's per-tap test)
    v2_t3_l0 = {0: 12, 1: 11, 2: 10, 3: 17, 4: 16, 5: 15, 6: 14, 7: 13}
    print("TRACE LAD T3 L0 all phi implied c:",
          [implied_c(v2_t3_l0[f], 2, 3, (f + delta) & 7) for f in range(8)])
    # tap 7, RAW #324 / #329 / #334 (L3, phi 0 / 64 / 127)
    for phi, lag in ((0, 952), (64, 1016), (127, 953)):
        psi = (phi + delta) & 127
        print("TRACE LAD T7 L3 phi%d lag %d psi %d implied c %s pred %d"
              % (phi, lag, psi, implied_c(lag, 8, 7, psi), pred(8, 7, c_g, psi)))

    # long-tap cells: tap 22, 8 flip-flops, Visit-2 raw lags at P/4, P/2, 3P/4
    t, n = 22, 8
    p, k = 1 << t, 1 << 15
    for phi, lag in ((p >> 2, 30375936), (p >> 1, 33521664), (3 * (p >> 2), 32473088)):
        psi = (phi + delta) & (p - 1)
        pr = pred(n, t, c_g, psi)
        print("TRACE LONG T22 L3 phi %d psi %d pred %d lag %d diff %d |diff|<K %s"
              % (phi, psi, pr, lag, lag - pr, abs(lag - pr) < k))
    # wrap pair at tap 22, 8 flip-flops: true c = c_g, rho from 1 to 7
    phia = ((p >> 1) - c_tr) & (p - 1)
    for idx, phi in ((8, phia), (9, (phia + 1) & (p - 1))):
        psi = (phi + delta) & (p - 1)
        lam = pred(n, t, c_g, psi)
        for rho in (1, 7):
            meas = quantised(lam, k, rho)
            print("TRACE WRAP i%d phi %d psi %d model %d rho %d measured %d diff %d fits %s"
                  % (idx, phi, psi, lam, rho, meas, meas - lam, abs(meas - lam) < k))
    # wrap pair under alternatives
    alts = (("c + 1", c_g + 1), ("c - 1", c_g - 1), ("c + 128", c_g + 128), ("c - 128", c_g - 128))
    for name, ctrue in alts:
        out = []
        for idx, phi in ((8, phia), (9, (phia + 1) & (p - 1))):
            psi = (phi + delta) & (p - 1)
            meas = quantised(pred(n, t, ctrue, psi), k, 3)
            out.append((idx, meas - pred(n, t, c_g, psi), abs(meas - pred(n, t, c_g, psi)) < k))
        print("TRACE ALT %-8s wrap pair (index, lag - model, fits): %s" % (name, out))
    # no P/2 term: D = (-c - psi) mod P, at the eight spread phases and the pair
    offs = []
    for i in range(10):
        phi = i * (p >> 3) if i < 8 else (phia + (i - 8)) & (p - 1)
        psi = (phi + delta) & (p - 1)
        lam = (n - 1) * p + ((-c_g - psi) & (p - 1)) + 2
        offs.append(quantised(lam, k, 3) - pred(n, t, c_g, psi))
    print("TRACE ALT no P/2 term, lag - model at i0..9:", offs)

    # tap 10 cell, 2 flip-flops, Visit-2 raw 1272 at phi 256
    t, n, phi, lag = 10, 2, 256, 1272
    psi = (phi + delta) & 1023
    print("TRACE LONG T10 L0 phi256 psi", psi, "pred", pred(n, t, c_g, psi), "lag", lag)
    # SWEEP tap 8 (K 2): model at phi 0 and the wrap pair, quantised at rho 0 and 1
    t, n = 8, 2
    p, k = 256, 2
    for phi in (0, ((p >> 1) - c_tr) & 255, (((p >> 1) - c_tr) + 1) & 255):
        psi = (phi + delta) & 255
        lam = pred(n, t, c_g, psi)
        print("TRACE SWEEP T8 phi %d psi %d model %d measured(rho0) %d measured(rho1) %d"
              % (phi, psi, lam, quantised(lam, k, 0), quantised(lam, k, 1)))


if __name__ == "__main__":
    main()
