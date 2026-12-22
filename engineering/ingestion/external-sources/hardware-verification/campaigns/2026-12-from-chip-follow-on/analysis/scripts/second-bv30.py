import re,datetime as dt
from lib import *
R=load('headless_261222-160031.log'); print('whole',whole(R))
issue={'B':[64,88],'L':[220]}
clk=None;rows={}
for t in R:
    m=re.match(r'====== (\d+) MHz',t)
    if m: clk=int(m[1])
    m=re.match(r'\s*([DOI]) set (\d).*? at (\d+) MHz \| lane (\d) B (.*?) L (.*?) NEG n (\d) \| lane (\d) B (.*?) L (.*?) NEG n (\d)',t)
    if m:
        for base in (4,8):
            lane=int(m[base]);
            def v(s): return None if s.startswith('none') else [[int(x) for x in p.split()] if '|' not in p else p for p in s.split(' / ')]
            rows[(int(m[3]),m[1],int(m[2]),lane)]=(v(m[base+1]),v(m[base+2]),int(m[base+3]))
bad=[]
for mhz in (10,20,50,100,150,200):
    out=[]
    for arm in 'DOI':
        for lane in (0,1,2):
            if rows[(mhz,arm,0,lane)][0] is None: continue
            lat=[]
            for s in (0,1,2):
                B,L,n=rows[(mhz,arm,s,lane)]
                base=(B[0][0]-64,B[0][1]-88,L[0][0]-220)
                if not (B[1]==[B[0][0]+1,B[0][1]+1] and B[2]==B[0] and L[1][0]==L[0][0]+1 and L[2]==L[0] and n==0): bad.append((mhz,arm,s,lane,B,L))
                lat.append(base)
            out.append(f'{arm} lane{lane}: without {lat[0]} with {lat[1]} again {lat[2]} shift {[b-a for a,b in zip(lat[0],lat[1])]}')
    print(mhz,'MHz'); print('  '+'\n  '.join(out))
print('twin/neg violations',bad)
# clock control from printed first-rise samples
W={}
cur=None
for t in R:
    m=re.match(r'====== (\d+) MHz',t)
    if m: cur=int(m[1])
    if 'first rise on P4' in t:
        for name,f,w in re.findall(r'(200 MHz before|stay start|stay end|200 MHz after) (\d+ \d+ \d+) / (\d+ \d+ \d+)',t):
            val=sum(map(int,w.split()))-sum(map(int,f.split())); W[(cur,name)]=val
for (c,n),v in W.items():
    ref=(W[(c,'200 MHz before')]+W[(c,'200 MHz after')])/2
    if n.startswith('stay'):
        fits=[l for l in (10,20,50,100,150,200) if abs(v-ref*l/200)<=ref*l/200/10+3]
        print('clock',c,n,'W',v,'expect',ref*c/200,'fits',fits)
# host time stamps
prev=None
for l in open(LOGS+'headless_261222-160031.log'):
    m=re.match(r'\[(.*?)\] Cog0  HOST TIMER (\d+) MHz (starts|stops)(.*)',l)
    if m:
        ts=dt.datetime.fromisoformat(m[1])
        if m[3]=='starts': prev=ts
        else:
            clocks=int(re.search(r'(\d+) clocks',m[4])[1]); ms=clocks/(int(m[2])*1000)
            print('timer',m[2],'stamps ms',round((ts-prev).total_seconds()*1000),'clocks/label+40',round(ms+40))
