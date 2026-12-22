import re, sys, collections
L = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
title = next(i for i, l in enumerate(L) if '=== BV-28' in l)
close = next(i for i, l in enumerate(L) if '--- end of report:' in l)
print('title line', title + 1, 'closing line', close + 1, 'counted', close - title, 'printed', L[close].split('report: ')[1])
h = lambda s: int(s.replace('$', '').replace('_', ''), 16)
pat = re.compile(r'(FREE|ALLBUSY) cog (\d): PASM2 C (\d) D after (\S+) probe (-?\d+) \| COGINIT\(\) (\S+) probe (-?\d+) \| COGSPIN\(\) (\S+) method (-?\d+)')
run = 0
rows = []
for i, l in enumerate(L):
    m = re.search(r'Cog0    run (\d):$', l)
    if m and i > title:
        run = int(m.group(1))
    m = pat.search(l)
    if m:
        s, n, c, d, p0, r1, p1, r2, p2 = m.groups()
        rows.append((run, s, int(n), int(c), h(d), int(p0), h(r1), int(p1), h(r2), int(p2), i + 1))
print('case rows', len(rows))
bad = []
neg = collections.Counter()
for run, s, n, c, d, p0, r1, p1, r2, p2, ln in rows:
    if p0 != n or p1 != n or p2 != n or d != n:
        bad.append(('probe/D', ln))
    for r in (r1, r2):
        if r != (n | (c << 31)):
            bad.append(('result!=n|C<<31', ln))
        if r & 0x80000000:
            neg[(s, n)] += 1
    want = 1 if (s == 'ALLBUSY' and n % 2) else 0
    if c != want:
        bad.append(('C pattern', ln))
print('mismatches', bad)
print('negative results with report from n:', sum(neg.values()), dict(neg))
