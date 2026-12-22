import re
from lib import *
R=load('headless_261222-160025.log'); print('whole',whole(R))
N=16; 
for i,t in enumerate(R):
    m=re.match(r'\s*RATE 1:(\d+), an edge every (\d+) samples',t)
    if not m: continue
    n,sp=int(m[1]),int(m[2])
    v=R[i+1].split(': ',1)[1].split()
    assert len(v)==64
    def model(e,ph):
        k=-((ph-e)//n)   # ceil((e-ph)/n)
        while k-sp>=2: k-=sp
        while k<2: k+=sp
        return k
    es=[e for e in range(128) if all(model(e,ph)==abs(int(x)) for ph,x in enumerate(v))]
    print('1:%d offsets e matching all 64 first-edge indexes (run 1):'%n,es)
    print('   ',t.strip()[:200])
