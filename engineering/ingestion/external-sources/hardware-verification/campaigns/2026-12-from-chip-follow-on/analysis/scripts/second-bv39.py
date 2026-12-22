#!/usr/bin/env python3
# Independent recomputation of every BV-39 case line.
import re, collections
LOG = ('/workspaces/P2-Knowledge-Base/engineering/ingestion/external-sources/'
       'hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/headless_261222-164134.log')
raw = open(LOG).read().splitlines()
lines = [l.split('Cog0  ', 1)[1] for l in raw if 'Cog0  ' in l]
start = next(i for i, l in enumerate(lines) if l.startswith('=== BV-39'))
end = next(i for i, l in enumerate(lines) if l.startswith('--- end of report'))
print('report lines counted', end - start, '; stated', lines[end])
print('INIT lines', sum(bool(re.search(r'Cog\d  INIT ', l)) for l in raw))
print('SETUP-FAILED / PROBE-DID-NOT-STOP / ANOTHER',
      sum(('SETUP-FAILED' in l) or ('PROBE-DID' in l) or ('ANOTHER' in l) for l in lines))

SETS = {'ONLY': set(), 'NONE': set(), 'EVENS': {2, 4, 6}, 'ALL': set(range(1, 8))}

def cpred(running, idv):
    if idv & 1:
        return 0 if any(a not in running and a + 1 not in running for a in (0, 2, 4, 6)) else 1
    return 1 if len(running) == 8 else 0

def hx(s):
    return int(s.replace('$', '').replace('_', ''), 16)

bad = []
rc = collections.Counter()
for l in lines[start:end]:
    m = re.match(r'(ONLY|EVENS|ALL) +running cog (\d): PASM2 C (\d) D (\S+) report (-?\d+) old (\w+) \| '
                 r'COGINIT\(\) (\S+) report (-?\d+) old (\w+) \| COGSPIN\(\) (\S+) report (-?\d+) old (\w+)$', l)
    if m:
        s, n, c, d, r1, o1, ci, r2, o2, cs, r3, o3 = m.groups()
        n, c = int(n), int(c)
        running = SETS[s] | {n, 0}
        rc['lines'] += 1
        rc['calls'] += 3
        if c != cpred(running, n): bad.append(('C', l))
        if hx(d) != n: bad.append(('D', l))
        for r, o in ((r1, o1), (r2, o2), (r3, o3)):
            if int(r) == n and o == 'stopped': rc['replaced'] += 1
            else: bad.append(('what', l))
        for v in (ci, cs):
            if hx(v) != n | (c << 31): bad.append(('spin', l))
            else: rc['spin_ok'] += 1
        rc['C%d_%s' % (c, 'odd' if n & 1 else 'even')] += 1
print('arm R', dict(rc))

ri = collections.defaultdict(collections.Counter)
for l in lines[start:end]:
    m = re.match(r'(NONE|EVENS|ALL) +id (\d+): PASM2 C (\d) D (\S+) report (-?\d+)(.*?) \| COGINIT\(\) (\S+) report (-?\d+)(.*)$', l)
    if not m:
        continue
    s, i, c, d, r1, t1, ci, r2, t2 = m.groups()
    i, c = int(i), int(c)
    g = ri['id8' if i == 8 else 'id9-15']
    running = SETS[s] | {0}
    g['lines'] += 1
    g['calls'] += 2
    if c != cpred(running, i): bad.append(('C', l))
    if hx(d) != i: bad.append(('D', l))
    g['D=id'] += hx(d) == i
    if hx(ci) != i | (c << 31): bad.append(('spin', l))
    else: g['spin=id|C31'] += 1
    had = (i & 7) in (SETS[s] - {0})
    for r, t in ((r1, t1), (r2, t2)):
        beats = 'id-8 old BEATS' in t
        if int(r) == -1 and 'others beat on' in t and beats == had: g['nothing'] += 1
        else: bad.append(('what', l))
        g['had_old' if had else 'free_target'] += 1
    g['C=%d' % c] += 1
for k, v in ri.items():
    print(k, dict(v))
print('mismatches', len(bad))
for b in bad[:20]:
    print(b)
