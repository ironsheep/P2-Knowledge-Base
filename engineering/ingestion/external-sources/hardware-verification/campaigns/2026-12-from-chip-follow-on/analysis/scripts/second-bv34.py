import re
from lib import *
R=load('headless_261222-155957.log'); print('whole',whole(R))
F={};name=None
for i,t in enumerate(R):
    m=re.match(r'\s*(WAIT.*?) (POLL|PAD)\s*: (?:F = (\d+)|TESTP first reads P4.s new level at x = (\d+))',t)
    if m: F[(m[1],m[2])]=int(m[3] or m[4])
    m=re.match(r'\s*(WAIT.*?) (SETQ|PLAIN)\s*: r WAITING',t)
    if m:
        a,b,v=re.match(r'\s*by x = (-?\d+)\.\.(\d+): (.*)',R[i+1]).groups()
        xs=range(int(a),int(b)+1); v=v.split(); assert len(v)==len(xs)
        f=F[(m[1],'POLL')]
        waiting={int(r) for x,r in zip(xs,v) if x<=f-8}; near={int(r) for x,r in zip(xs,v) if f-8<x<f}
        sett={int(r)-x for x,r in zip(xs,v) if x>=f}
        N=re.search(r'\((\d+) rollovers x (\d+)',m[1]); extra=''
        if N: n=int(N[1])*int(N[2]); extra=f' r-len {min(waiting)-n} F-len {f-n}'
        if (m[1],'PAD') in F: extra+=f' TESTP {F[(m[1],"PAD")]}'
        print(f'{m[1]:28} {m[2]:5} F={f} waiting {waiting} near {near} set q {sett} r-F {min(waiting)-f}{extra}')
    if 'NEVER:' in t: print('  ',t.strip())
