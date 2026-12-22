"""Checks of the first reader's added BV-33 figures (run after bv33.py's definitions)."""
import sys, os, io, contextlib
here = os.path.dirname(os.path.abspath(__file__))
g = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(here, "bv33.py")).read(), g)
pts, ex, res, err4, fmt, GRID, NC, ONE = [g[k] for k in ("pts", "ex", "res", "err4", "fmt", "GRID", "NC", "ONE")]
for op, names in enumerate((["X", "Y"], ["length", "angle"], ["log"], ["number"])):
    for k, nm in enumerate(names):
        a = [err4(res[op][NC + i][k], ex[op][NC + i][k]) for i in range(GRID[op], GRID[op] + 4096)]
        print("random", op, nm, fmt(max(a)), fmt(min(a)), "<=1", sum(abs(e) <= 10000 for e in a),
              "below", sum(e < 0 for e in a), "above", sum(e > 0 for e in a), "mean %.3f" % (sum(a) / 40960000))
edges = [1, 4, 16, 64, 256] + [1 << b for b in range(10, 31, 2)] + [1 << 32]
worst = [0] * (len(edges) - 1)
for i in range(GRID[1], GRID[1] + 4096):
    length = ex[1][NC + i][0] / ONE
    for b in range(len(worst)):
        if edges[b] <= length < edges[b + 1]:
            worst[b] = max(worst[b], abs(err4(res[1][NC + i][1], ex[1][NC + i][1])))
print("angle by length", ["%.2f" % (w / 1e4) for w in worst])
big = [ex[3][NC + i][0] / ONE for i in range(GRID[3], GRID[3] + 4096) if abs(err4(res[3][NC + i][0], ex[3][NC + i][0])) >= 10000]
low = max(abs(err4(res[3][NC + i][0], ex[3][NC + i][0])) for i in range(GRID[3], GRID[3] + 4096) if ex[3][NC + i][0] < (ONE << 30))
import math
print("QEXP random points at 1 LSB or more:", len(big), "least exact 2^%.3f" % math.log2(min(big)), "| worst below 2^30", low / 1e4)
for d in (30, 31):
    print("QEXP whole part", d, max(abs(err4(res[3][NC + i][0], ex[3][NC + i][0])) for i in range(GRID[3], GRID[3] + 4096) if pts[3][NC + i][0] >> 27 == d) / 1e4)
