import re, sys
L = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
title = next(i for i, l in enumerate(L) if '=== BV-32' in l)
close = next(i for i, l in enumerate(L) if '--- end of report:' in l)
print('counted', close - title, 'printed', L[close].split('report: ')[1])

print('--- arm F: fit t = least + ((s - p - f) mod 8) on the printed run-1 least tables')
for i, l in enumerate(L):
    m = re.search(r'cog (\d) (RDLONG|WRLONG|SETQ #0 RDLONG) run 1 least (.*)$', l)
    if not m:
        continue
    groups = re.findall(r's(\d): ([\d ]+)', m.group(3))
    t = {(int(s), p): int(v) for s, vs in groups for p, v in enumerate(vs.split())}
    least = min(t.values())
    fits = [f for f in range(8) if all(t[(s, p)] == least + ((s - p - f) % 8) for s, p in t)]
    print('L%d cog %s %-15s cells %d least %d f %s' % (i + 1, m.group(1), m.group(2), len(t), least, fits))

print('--- arm S: rows')
rows = {}
for i, l in enumerate(L):
    m = re.search(r'X in slice (\d), (.*?) \| (.*?) : last OLD x ([-\d ]+) ; first NEW x ([-\d ]+) ; MIXED ([\d ]+) ; residues (\d+) ; window \( ([-\d]+), ([-\d]+) \) (.*)$', l)
    if not m:
        continue
    sl, w, r, o, n, mix, res, wo, wn, st = m.groups()
    num = lambda s: [None if v == '-' else int(v) for v in s.split()]
    rows[(int(sl), w, r)] = dict(o=num(o), n=num(n), mix=num(mix), wo=num(wo)[0], wn=num(wn)[0], st=st, ln=i + 1)
print('rows', len(rows), 'lines carrying a second run:', sum('run 2' in l and 'X in slice' in l for l in L))
for k, v in rows.items():
    if v['st'] == 'usable':
        bad = [p for p in range(14) if v['n'][p] - v['o'][p] != 8 or v['mix'][p]]
        if bad or max(v['o']) != v['wo'] or min(v['n']) != v['wn'] or v['wn'] - v['wo'] != 2:
            print('ROW CHECK FAILED', k, bad)
    else:
        print('not usable:', 'L%d' % v['ln'], k, v['st'])

def offs(a, b):
    return sorted({(b['o'][p] - a['o'][p], b['n'][p] - a['n'][p]) for p in range(14)})

for sl in (0, 7):
    for w in ('WRLONG X + 1', 'WRLONG X + 2', 'WRLONG X + 3', 'WRWORD X + 3'):
        a, b = rows[(sl, w, 'RDLONG X + 0')], rows[(sl, w, 'RDLONG X + 4')]
        print('slice', sl, 'write', w, 'L1 less L0, per-pair (dOLD, dNEW):', offs(a, b), 'windows', (a['wo'], a['wn']), (b['wo'], b['wn']))
    for r in ('RDLONG X + 1', 'RDLONG X + 2', 'RDLONG X + 3', 'RDWORD X + 3'):
        a, b = rows[(sl, 'WRLONG X + 0', r)], rows[(sl, 'WRLONG X + 4', r)]
        print('slice', sl, 'read', r, 'L0 window less L1 window, per pair:', offs(b, a), 'windows', (a['wo'], a['wn']), (b['wo'], b['wn']))
    a, b = rows[(sl, 'WRLONG X + 0', 'RDLONG X + 0')], rows[(sl, 'WRLONG X + 4', 'RDLONG X + 4')]
    print('slice', sl, 'aligned A1 less A0:', offs(a, b), (a['wo'], a['wn']), (b['wo'], b['wn']))
