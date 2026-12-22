import re
from lib import *
R=load('headless_261222-155831.log'); print('whole',whole(R))
runs=[];cur=None
for t in R:
    if 'SETDACS $00 $11' in t:
        lad=[int(x) for x in re.search(r'\$FF: ([\d ]+);',t)[1].split()]
        bg=int(re.search(r'\$80: (\d+)',t)[1]); rep=[int(x) for x in re.search(r'again \$00 \$55 \$AA \$FF: ([\d ]+);',t)[1].split()]
        d8=[int(x) for x in re.search(r'4DAC8 \$FF (\d+) \$00 (\d+)',t).groups()]
        cur=dict(lad=lad,bg=bg,rep=rep,d8=d8,m={}); runs.append(cur)
    m=re.match(r'\s*1DAC(\d) sum/code per value: (.*)',t)
    if m: cur['m'][int(m[1])]=[int(x.split('/')[0]) for x in m[2].split()]
    m=re.match(r'\s*TT %00 row, every step.*?: ([\d ]+)',t)
    if m: cur['t00']=[int(x) for x in m[1].split()]
for k,r in enumerate(runs,1):
    lad=r['lad'];half=(lad[15]-lad[0])//510
    print('run',k,'half',half,'ladder rise min',min(b-a for a,b in zip(lad,lad[1:])),'4DAC8 err',r['d8'][0]-lad[15],r['d8'][1]-lad[0],'bg between',lad[7]<r['bg']<lad[8],'rep drift',[a-lad[i] for a,i in zip(r['rep'],(0,5,10,15))])
    for n,step in ((1,15),(2,5),(4,1)):
        err=[v-lad[i*step] for i,v in enumerate(r['m'][n])]
        print('   1DAC%d values'%n,len(err),'max |err|',max(map(abs,err)),'min dist from bg',min(abs(v-r['bg']) for v in r['m'][n]))
    z=r['t00']; z+=r.get('x',[]); print('   TT00 n',len(z),'spread',max(z)-min(z))
# arm X
X={}
for t in R:
    m=re.match(r'\s*(\S\S-\S) \(.*?\)\s+run (\d): took (.*?) ; took, r = 1 (.*?) ; ret (.*?) ; end (.*)',t)
    if m: X[(m[1],int(m[2]))]=[[int(x) for x in m[i].split()] for i in (3,4,5,6)]
w=[0,1,2,3,60,61,120,121,200,201]
for row in ['XC-E','XC-F','XZ-E','XZ-F','XZ-I','NP-F']:
    a=X[(row,1)]; same=all(X[(row,k)]==a for k in (2,3))
    took,t1,ret,end=a
    print(row,'runs same',same,'r1 same',took==t1,'took',sorted(set(took)) if len(set(took))<3 else 'took+w='+str({t+x for t,x in zip(took,w)}),
          'ret-w',sorted({r-x for r,x in zip(ret,w)}),'ret',sorted(set(ret))[:3],'end',sorted(set(end))[:3],'ret==10+w+took',all(r==8+x+t+0 for r,x,t in zip(ret,w,took)))
print('XZ-F == XC-F all runs',all(X[('XZ-F',k)]==X[('XC-F',k)] for k in (1,2,3)))
