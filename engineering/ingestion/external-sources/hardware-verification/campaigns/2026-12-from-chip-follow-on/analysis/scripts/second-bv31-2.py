#!/usr/bin/env python3
# Independent recomputation of BV-31-2 from its headless log.
import re, sys
LOG = ('/workspaces/P2-Knowledge-Base/engineering/ingestion/external-sources/'
       'hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261222-164129.log')
raw = open(LOG).read().splitlines()
lines = [l.split('Cog0  ', 1)[1] for l in raw if 'Cog0  ' in l]
start = next(i for i, l in enumerate(lines) if l.startswith('=== BV-31'))
end = next(i for i, l in enumerate(lines) if l.startswith('--- end of report'))
print('report lines counted', end - start, '; stated', lines[end])
print('INIT lines', sum('INIT' in l for l in raw))

k = None
maps, w1, vals, vmaps = {}, {}, {}, {}
row = None
for l in lines[start:end]:
    m = re.match(r'--- k = (\d+)', l)
    if m:
        k = int(m.group(1))
        continue
    m = re.match(r'  k (\d+) (\w+) +cells .*?: (\S{64}) ;', l)
    if m:
        row = (int(m.group(1)), m.group(2))
        maps[row] = m.group(3)
        continue
    m = re.search(r'W1 map: (\S{64})', l)
    if m:
        w1[row[0]] = m.group(1)
    m = re.match(r' +value (\S): trials (\d+) first cell (\d+) ; target (\S+) cog 0 (\S+) ; other (\S+) cog 0 (\S+) = (\S+)', l)
    if m:
        vals.setdefault(row, []).append(m.groups())
    m = re.match(r' +values by cell, repetition (\d) \(\* no room\): (\S{64})', l)
    if m:
        vmaps.setdefault(row, []).append(m.group(2))

for key, m in maps.items():
    print(key, {c: m.count(c) for c in sorted(set(m))})
print()
for k in (3, 0, 7):
    lost = [c for c in range(64) if w1[k][c] == 'L']
    print('k', k, 'RB W1 L cells', len(lost))
    for f in ('WRS', 'WRO', 'RDO', 'RDB', 'BLK', 'RFL', 'NOP'):
        m = maps[(k, f)]
        other = [c for c in range(64) if m[c] in 'xl']
        print('   ', f, 'x-or-l cells', len(other), 'equal to RB L set', other == lost)
    for f in ('WRS', 'WRO'):
        reps = vmaps[(k, f)]
        print('   ', f, 'value maps identical across reps', len(set(reps)) == 1, 'n', len(reps))
        for v in vals[(k, f)]:
            sym = v[0]
            cells = [c for c in range(64) if reps[0][c] == sym]
            print('      ', v, 'cells', len(cells), 'trials', len(cells) * 4,
                  'cells all RB-L', all(w1[k][c] == 'L' for c in cells),
                  'cells none RB-L', not any(w1[k][c] == 'L' for c in cells))
# cell grid at k=0, WRS
print('k0 WRS by af (rows) x ar:')
for af in range(8):
    print('  af', af, maps[(0, 'WRS')][af*8:af*8+8], w1[0][af*8:af*8+8])
