import re
from common import load, tail_check

L = load("160031")
tail_check(L, "=== BV-30")
ISS = (64, 88, 220)
rows = {}
for n, t in L:
    m = re.match(r"\s*(D|O|I) set (\d) .*?at (\d+) MHz \| (.*)", t)
    if m:
        arm, s, mhz = m.group(1), int(m.group(2)), int(m.group(3))
        for seg in re.split(r" \| (?=lane)", m.group(4)):
            mm = re.match(r"lane (\d) B (.*?) L (.*?) NEG n (\d)", seg)
            lane = int(mm.group(1))
            if "none" in mm.group(2):
                rows[(mhz, arm, s, lane)] = None
                continue
            b = [[int(a) for a in x.split()] for x in mm.group(2).split(" / ")]
            l = [int(a) for a in mm.group(3).split(" / ")]
            r = tuple(x - i for x, i in zip(b[0] + l[:1], ISS if len(b[0]) == 2 else (ISS[0], ISS[2])))
            twin = tuple(x - y for x, y in zip(b[1] + l[1:2], b[0] + l[:1]))
            rel = tuple(x - y for x, y in zip(b[2] + l[2:], b[0] + l[:1]))
            assert set(twin) == {1} and set(rel) == {0} and "|" not in seg, seg
            rows[(mhz, arm, s, lane)] = r
for mhz in (10, 20, 50, 100, 150, 200):
    out = []
    for arm in "DOI":
        for lane in (0, 1, 2):
            a, b, c = (rows[(mhz, arm, s, lane)] for s in (0, 1, 2))
            if a is None:
                continue
            assert a == c
            out.append("%s%d:%s->%s" % (arm, lane, sorted(set(a)), sorted(set(b))))
    print(mhz, "MHz", "  ".join(out), "lane3", sorted(set(rows[(mhz, "I", 0, 3)])))
# clock control and host time stamps
R = 1131
for n, t in L:
    m = re.search(r"====== (\d+) MHz ======.*this stay at its start (\d+), at its end (\d+)", t)
    if m:
        f = int(m.group(1))
        fits = lambda w: [x for x in (10, 20, 50, 100, 150, 200) if abs(w - R * x / 200) <= R * x / 200 / 10 + 3]
        print("L%d W %s/%s expected %.1f fits %s %s" % (n, m.group(2), m.group(3), R * f / 200, fits(int(m.group(2))), fits(int(m.group(3)))))
raw = open(__import__("common").ROOT + "headless_261222-160031.log").read().split("\n")
st = {}
for line in raw:
    m = re.match(r"\[.*T16:00:(\d+\.\d+)\] Cog0  HOST TIMER (\d+) MHz (starts|stops)(?:: (\d+) clocks were spent there, (\d+) ms)?", line)
    if m:
        if m.group(3) == "starts":
            st[m.group(2)] = float(m.group(1))
        else:
            d = (float(m.group(1)) - st[m.group(2)]) * 1000
            print("%s MHz stamps %.0f ms, label %s ms, over %.0f ms, clocks/label %.0f ms" % (
                m.group(2), d, m.group(5), d - int(m.group(5)), int(m.group(4)) / int(m.group(2)) / 1000))
