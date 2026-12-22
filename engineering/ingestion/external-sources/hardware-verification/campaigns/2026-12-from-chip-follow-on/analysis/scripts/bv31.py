"""BV-31: recompute counts and cell-for-cell agreements from the printed maps and tallies."""
import re, sys

lines = open(sys.argv[1], errors='replace').read().splitlines()
start = next(i for i, l in enumerate(lines) if '=== BV-31' in l)
close = next(i for i, l in enumerate(lines) if '--- end of report' in l)
print('report lines', close - start, 'title at', start + 1, 'closing at', close + 1)

maps, w1, sub = {}, {}, {}
key = None
for n, l in enumerate(lines, 1):
    m = re.search(r'k (\d) (\S+)\s+cells \(af 0\.\.7 x ar 0\.\.7\): (\S{64}) ;', l)
    if m:
        key = (int(m.group(1)), m.group(2))
        maps[key] = (m.group(3), n)
        continue
    m = re.search(r'W1 map: (\S{64}) ;', l)
    if m:
        w1[key[0]] = (m.group(1), n)
    m = re.search(r'read \(printed only\): ?(.*)$', l)
    if m and key:
        t = m.group(1).split()
        sub[key] = ({t[i]: int(t[i + 1]) for i in range(0, len(t), 2)}, n)

for (k, fw), (s, n) in maps.items():
    lost = {i for i, c in enumerate(s) if c == 'l'}
    rbl = {i for i, c in enumerate(w1[k][0]) if c == 'L'}
    cnt = {c: s.count(c) for c in sorted(set(s))}
    extra = ''
    if fw == 'WRS':
        x = {i for i, c in enumerate(s) if c == 'x'}
        extra = f'x cells == RB W1 L cells: {x == rbl}; f cells == RB W1 non-L: {({i for i in range(64) if s[i] == "f"}) == set(range(64)) - rbl}'
    elif fw not in ('RB',):
        extra = f'lost cells == RB W1 L cells: {lost == rbl}'
    print(f'L{n} k{k} {fw}: {cnt} | {extra} | sub {sub.get((k, fw), ({}, 0))}')
for k, (s, n) in w1.items():
    print(f'L{n} k{k} W1', {c: s.count(c) for c in sorted(set(s))})
