import re
from lib import *
R=load('headless_261222-160003.log'); print('whole',whole(R))
L=bytes.fromhex(re.search(r': ([0-9A-F]{128}) ;',[t for t in R if t.startswith('THE LIST')][0]).group(1))
# arm A raw rows
for t in R:
    m=re.match(r'\s*raw P (\d+), (.*), polled place (\d+), run (\d+), act X \+ (\d+): ([0-9A-F]+)$',t)
    if not m: continue
    P=int(m[1]); b=bits(m[6]); s=b.index(0)
    edges=[i-s for i in range(1,len(b)) if b[i]!=b[i-1]]
    want=[P*k for k in range(1,10)]
    fr=edges[1:10] if edges[0]<0 else edges[:10]
    ed=[e for e in edges if e>0]
    ok=ed[:9]==want[:9]
    rest=ed[9:]
    print(P,m[2],'train_ok',ok,'n',len(b),'s',s,'X+',m[5],'edges after stop start (rel 10P):',[e-10*P for e in rest][:6])
# arm B pad raw, decoded frame by frame
def dec(b,n):
    p=0;good=0;bad=None;gap=0
    for k,w in enumerate(L):
        try: i=b.index(0,p)
        except ValueError: return good,k,gap,'short'
        if i+10*n>len(b): return good,k,gap,'short'
        gap+=i-p
        fr=[0]+[(w>>j)&1 for j in range(8)]+[1]
        if all(b[i+j*n:i+(j+1)*n]==[fr[j]]*n for j in range(10)): good+=1
        elif bad is None: bad=k
        p=i+10*n
    return good,bad,gap,'low_after' if 0 in b[p:] else 'high_after'
raw={}
for t in R:
    m=re.match(r'\s*raw N (\d), (.*), run (\d+), sample (\d+) \+ (\d+): ([0-9A-F]+)$',t)
    if m: raw.setdefault((int(m[1]),m[2]),[]).append((int(m[5]),m[6]))
for (n,name),v in raw.items():
    h=''
    for off,x in v:
        assert off==len(h)*4,(n,name,off,len(h)*4); h+=x
    print('pad',n,name,'samples',len(h)*4,dec(bits(h),n))
# received words run 1
for t in R:
    m=re.match(r'\s*words N (\d), (.*), run 1, (\d+) seen \(before them (\w\w)\): ?([0-9A-F]*)$',t)
    if m:
        w=bytes.fromhex(m[5]); right=sum(1 for i in range(64) if i<len(w) and w[i]==L[i])
        first=next((i for i in range(64) if i>=len(w) or w[i]!=L[i]),None)
        print('rx',m[1],m[2],'seen',m[3],len(w),'right',right,'first',first,'z0',m[4])
# fixed rows
for t in R:
    m=re.match(r'\s*P (\d+), (.*), at X \+ 8P \+ 2 up: (.*?): (.*) ; act.s start to the pad.s move: (.*?) ;(.*)$',t)
    if m:
        v=m[4].split(); P=int(m[1])
        if 'high' in m[3]:
            cut=[int(x) for x in v if x not in('0','-') and int(x)<P]
            print('fixed',P,m[2],len(v),'cut rows',len(cut),cut[0],cut[-1])
        else: print('fixed',P,m[2],len(v),sorted(set(map(int,v)))[:1],v.count('0'))
