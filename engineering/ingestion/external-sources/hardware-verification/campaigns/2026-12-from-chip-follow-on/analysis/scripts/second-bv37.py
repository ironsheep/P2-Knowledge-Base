import re,collections
from lib import *
R=load('headless_261222-160021.log'); print('whole',whole(R))
tot=collections.Counter();bad=[];mode=None
for t in R:
    m=re.match(r'\s*(%\d{5}).*?: (.*) ; X ',t)
    if m: mode=m[1]
    if t.startswith('  --- arm') or t.startswith('--- arm M'): pass
    if 'raw, run' in t:
        items=re.findall(r' (\d+):([0-9A-F,]+)/([0-9A-F])/([0-9A-F])(?:\*(\d+))?',t)
        for st,d,c,inn,n in items:
            ds=d.split(',')*(4 if ',' not in d else 1)
            exp=sum((int(x,16)>>31)<<(3-j) for j,x in enumerate(ds))
            n=int(n or 1)
            if mode:
                tot[(mode,'items')]+=4*n; tot[(mode,'Z31=1')]+=bin(exp).count('1')*n
                if exp!=int(c,16): bad.append((mode,st,d,c))
    for side in re.findall(r'(?:before|after) ([0-9A-F]{8})/([0-9A-F])/',t) if mode else []:
        if (0xF if int(side[0],16)>>31 else 0)!=int(side[1],16): bad.append((mode,'rest',side))
    if 'RQPIN() ' in t and 'at rest' in t:
        pas=re.search(r'before ([0-9A-F]{8})',t)[1]
        vals=re.findall(r'[0-9A-F]{8}',t.split('; RQPIN() ')[1])
        tot[(mode,'spin')]+=len(vals); tot[(mode,'spin=D')]+=sum(v==pas for v in vals); tot[(mode,'spin bit31')]+=sum(int(v,16)>>31 for v in vals)
for k in sorted(tot): print(k,tot[k])
print('run-1 raw / rest reads where C != Z[31]:',bad)
for t in R:
    if t.startswith('VERDICT') or 'row: C' in t:
        if 'row: C' in t and ('C 0 in 0' not in t or 'runs alike 3 of 3' not in t or 'C 1 in 0' not in t): print('ROW?',t)
        if t.startswith('VERDICT'): print(t)
