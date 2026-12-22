import re,sys
LOGS='/workspaces/P2-Knowledge-Base/engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/'
def load(n):
    all_=open(LOGS+n).read().split('\n')
    rep=[]
    on=False
    for l in all_:
        m=re.match(r'\[[^\]]*\] Cog0  (.*)',l)
        if not m: continue
        t=m.group(1)
        if t.startswith('=== BV-'): on=True
        if on: rep.append(t)
    return rep
def whole(rep):
    i=[k for k,t in enumerate(rep) if t.startswith('--- end of report')]
    n=int(re.search(r'(\d+) lines above',rep[i[0]]).group(1))
    return (n, i[0], rep[-1])
def bits(hexs):
    out=[]
    for c in hexs:
        v=int(c,16); out+= [(v>>3)&1,(v>>2)&1,(v>>1)&1,v&1]
    return out
