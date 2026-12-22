import re
from common import load, tail_check

L = load("160003")
tail_check(L, "=== BV-29")
LIST = bytes.fromhex(next(t for n, t in L if t.startswith("THE LIST")).split(": ")[1].split(" ;")[0])
print("list words", len(LIST))


def bits(hexs):
    out = []
    for ch in hexs:
        v = int(ch, 16)
        out += [(v >> 3) & 1, (v >> 2) & 1, (v >> 1) & 1, v & 1]
    return out


def decode(s, per):
    words, bad, i = [], 0, 0
    while i < len(s):
        if s[i]:
            i += 1
            continue
        if i + 10 * per > len(s):
            break
        cells = [s[i + k * per:i + (k + 1) * per] for k in range(10)]
        if any(len(set(c)) != 1 for c in cells) or cells[0][0] != 0 or cells[9][0] != 1:
            bad += 1
        words.append(sum(cells[1 + k][0] << k for k in range(8)))
        i += 9 * per + max(1, per // 2)
    return words, bad


# transmit pad, run 1, decoded from the printed raw samples
raw = {}
for n, t in L:
    m = re.match(r"\s*raw N (\d), %11110 on P4(.*?), run 1, sample \d+ \+ (\d+): (\w+)", t)
    if m:
        raw.setdefault((int(m.group(1)), m.group(2).strip(", ")), []).append((n, m.group(4)))
for (per, tag), chunks in raw.items():
    w, bad = decode(bits("".join(c for n, c in chunks)), per)
    diff = [i for i in range(min(len(w), 64)) if w[i] != LIST[i]]
    print("L%d-%d N=%d %s: %d frames, malformed %d, wrong words %s" % (chunks[0][0], chunks[-1][0], per, tag or "back to back", len(w), bad, diff[:5]))
# printed received words, run 1
for n, t in L:
    m = re.match(r"\s*words N (\d), (.*?), run 1, (\d+) seen \(before them (\w\w)\): ?(\w*)", t)
    if m:
        w = bytes.fromhex(m.group(5))
        inplace = sum(1 for i in range(min(len(w), 64)) if w[i] == LIST[i])
        first = next((i for i in range(min(len(w), 64)) if w[i] != LIST[i]), None)
        print("L%d N=%s %s: seen %s (printed %d) in place %d first wrong %s" % (n, m.group(1), m.group(2), m.group(3), len(w), inplace, first))
# arm A
for n, t in L:
    m = re.match(r"\s*P (\d+), (.*?): act at X \+ 10P \+ (.*?) ; pad falls at the stop's end \+ (.*?) ; rows (.*)", t)
    if m:
        a = [int(x) for x in m.group(3).split()]
        f = m.group(4).split()
        df = sorted({int(y) - x for x, y in zip(a, f) if y != "-"})
        print("L%d P=%s %-20s act %d..%d pad-act %s rows %s" % (n, m.group(1), m.group(2), min(a), max(a), df or "no fall", m.group(5)))
    m = re.match(r"\s*P (\d+), (.*?), at X \+ 8P \+ 2 up: (.*?): (.*?) ; act's start to the pad's move: (\S+)", t)
    if m:
        P = int(m.group(1))
        v = [int(x) for x in m.group(4).split()]
        ds = [8 * P + 2 + j for j in range(len(v))]
        if "high" in m.group(3):
            full = next(d for d, x in zip(ds, v) if x >= P)
            print("L%d P=%d %s: rows %d, cut(1..P-1) %d, first whole d = 10P+%d" % (n, P, m.group(2), len(v), sum(0 < x < P for x in v), full - 10 * P))
        else:
            early = [d - 9 * P for d, x in zip(ds, v) if x < 0]
            print("L%d P=%d %s: rows %d, rise before the stop bit in %d rows%s" % (n, P, m.group(2), len(v), len(early), (" (act 9P%d..9P%d)" % (min(early), max(early))) if early else ""))
