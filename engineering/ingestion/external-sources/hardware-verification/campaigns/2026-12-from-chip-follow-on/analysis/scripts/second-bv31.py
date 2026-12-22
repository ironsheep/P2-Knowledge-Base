import re, sys
L = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
title = next(i for i, l in enumerate(L) if '=== BV-31' in l)
close = next(i for i, l in enumerate(L) if '--- end of report:' in l)
print('counted', close - title, 'printed', L[close].split('report: ')[1])
maps = {}
k = None
for i, l in enumerate(L):
    m = re.search(r'--- k = (\d)', l)
    if m:
        k = int(m.group(1))
    m = re.search(r'k (\d) (\w+) +cells \(af 0\.\.7 x ar 0\.\.7\): (\S+) ;(.*)$', l)
    if m:
        maps[(int(m.group(1)), m.group(2))] = m.group(3)
        cnt = {c: m.group(3).count(c) for c in set(m.group(3))}
        print('L%d k%s %s len %d' % (i + 1, m.group(1), m.group(2), len(m.group(3))), cnt)
    m = re.search(r'W1 map: (\S+) ;', l)
    if m:
        maps[(k, 'W1')] = m.group(1)
for k in (0,):
    rb = {i for i, c in enumerate(maps[(k, 'W1')]) if c == 'L'}
    print('k0 RB L cells', len(rb))
    for fw in ('RB', 'RDO', 'WRO', 'RDB', 'BLK'):
        s = {i for i, c in enumerate(maps[(k, fw)]) if c == 'l'}
        print(fw, 'lost set equals RB W1 L set:', s == rb)
    x = {i for i, c in enumerate(maps[(k, 'WRS')]) if c == 'x'}
    f = {i for i, c in enumerate(maps[(k, 'WRS')]) if c == 'f'}
    print('WRS x set equals RB L set:', x == rb, len(x), '; f set equals the rest:', f == set(range(64)) - rb, len(f))
    print('RB L count by af:', [sum(1 for i in rb if i // 8 == a) for a in range(8)])
