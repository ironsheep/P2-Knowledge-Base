"""BV-32: recompute arm F's fit and arm S's windows and splits from the printed lines."""
import re, sys

lines = open(sys.argv[1], errors='replace').read().splitlines()

# report line count
start = next(i for i, l in enumerate(lines) if '=== BV-32' in l)
close = next(i for i, l in enumerate(lines) if '--- end of report' in l)
print('report lines', close - start, 'title at file line', start + 1, 'closing at', close + 1)

# arm F
tabs = {}
for n, l in enumerate(lines, 1):
    m = re.search(r'cog (\d) (RDLONG|WRLONG|SETQ #0 RDLONG) run 1 least \| (.*)', l)
    if m:
        cells = {}
        for part in m.group(3).split('|'):
            s, vals = part.strip().split(':')
            cells[int(s[1:])] = [int(v) for v in vals.split()]
        tabs[(int(m.group(1)), m.group(2))] = (cells, n)
for (cog, op), (c, n) in sorted(tabs.items(), key=lambda kv: (kv[0][1], kv[0][0])):
    least = min(min(v) for v in c.values())
    fits = {f: sum(c[s][p] == least + ((s - p - f) % 8) for s in range(8) for p in range(8)) for f in range(8)}
    f = max(fits, key=fits.get)
    print(f'L{n} cog {cog} {op}: cells {sum(len(v) for v in c.values())} least {least} f {f} fits {fits[f]} (f-cog) mod 8 {(f - cog) % 8}')

# arm S
def nums(s):
    return [None if t == '-' else int(t) for t in s.split()]

rows = []
for n, l in enumerate(lines, 1):
    m = re.search(r'X in slice (\d), (.*?) : last OLD x (.*?) ; first NEW x (.*?) ; MIXED (.*?) ; residues (\d+) ; window \( (\S+), (\S+) \) (.*)', l)
    if m:
        old, new, mix = nums(m.group(3)), nums(m.group(4)), nums(m.group(5))
        rows.append(dict(n=n, sl=int(m.group(1)), name=m.group(2), old=old, new=new, mix=mix, res=int(m.group(6)),
                         win=(m.group(7), m.group(8)), note=m.group(9)))
print('case/control rows', len(rows), 'lines', rows[0]['n'], '-', rows[-1]['n'])
print('rows carrying a "run 2" difference:', sum('run 2' in l for l in lines[77:148]))
for r in rows:
    o = [v for v in r['old'] if v is not None]
    w = [v for v in r['new'] if v is not None]
    mine = (str(max(o)) if o else '-', str(min(w)) if w else '-')
    if mine != r['win']:
        print('WINDOW DIFFERS', r['n'], mine, r['win'])
    r['gap'] = {nw - od for od, nw in zip(r['old'], r['new']) if od is not None and nw is not None}
    if r['note'] == 'usable' and (r['gap'] != {8} or max(o) >= min(w) or min(w) - max(o) != 2):
        print('NOT width-2/one-a-turn', r['n'], r['gap'], r['win'])
    if any(r['mix']):
        print('MIXED row L%d slice %d %s min %d max %d pairs>0 %d' % (r['n'], r['sl'], r['name'], min(r['mix']), max(r['mix']), sum(x > 0 for x in r['mix'])))

def find(sl, w, rd):
    return next(r for r in rows if r['sl'] == sl and r['name'] == f'{w} | {rd}')

def place(r):
    assert r['note'] == 'usable', r['n']
    return int(r['win'][0]) + 1

for sl in (0, 7):
    print('slice', sl, 'calibration A0', place(find(sl, 'WRLONG X + 0', 'RDLONG X + 0')),
          'A1', place(find(sl, 'WRLONG X + 4', 'RDLONG X + 4')))
    for w in ('WRLONG X + 1', 'WRLONG X + 2', 'WRLONG X + 3', 'WRWORD X + 3'):
        a, b = find(sl, w, 'RDLONG X + 0'), find(sl, w, 'RDLONG X + 4')
        print(f'  write {w}: L0 L{a["n"]} place {place(a)}, L1 L{b["n"]} place {place(b)}, split {place(b) - place(a)}')
    for rd in ('RDLONG X + 1', 'RDLONG X + 2', 'RDLONG X + 3', 'RDWORD X + 3'):
        a, b = find(sl, 'WRLONG X + 0', rd), find(sl, 'WRLONG X + 4', rd)
        print(f'  read {rd}: L0 L{a["n"]} place {place(a)}, L1 L{b["n"]} place {place(b)}, split {place(a) - place(b)}')

for label, rd_prefix in (('block write', 'SETQ #8 WRLONG'), ('block read', 'SETQ #8 RDLONG')):
    out = []
    lad = []
    for k in range(9):
        if label == 'block write':
            r = find(0, 'SETQ #8 WRLONG X + 0', f'RDLONG X + {4 * k}')
        else:
            r = find(0, f'WRLONG X + {4 * k}', f'SETQ #8 RDLONG X + 0, its long {k}')
        lad.append((place(r), r['n']))
    base = lad[0][0]
    print(label, [p - base if label == 'block write' else base - p for p, _ in lad], 'lines', [n for _, n in lad])
a, b = find(0, 'WRLONG X, WRLONG X + 4 from X + 0', 'RDLONG X + 0'), find(0, 'WRLONG X, WRLONG X + 4 from X + 0', 'RDLONG X + 4')
print('DU', place(b) - place(a), a['n'], b['n'])

# verdict lines
v = [n for n, l in enumerate(lines, 1) if 'VERDICT VO-J-063' in l]
print('VO-J-063 verdict lines', len(v), v[0], '-', v[-1],
      'all SPLIT-1', all('SPLIT-1' in lines[i - 1] for i in v),
      'own-clock 1..1', all('aligned access\'s 1..1' in lines[i - 1] for i in v))
