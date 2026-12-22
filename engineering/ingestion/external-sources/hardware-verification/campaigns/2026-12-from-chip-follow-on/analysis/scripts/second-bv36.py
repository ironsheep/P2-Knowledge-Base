import re,math
from lib import *
R=load('headless_261222-160008.log'); print('whole',whole(R))
RQ={'clkfreq/8':(8,1,8),'clkfreq/4':(4,1,4),'clkfreq/3 (high 1, low 2)':(3,1,3),'clkfreq/3 (high 2, low 1)':(3,1,3),'clkfreq/2.5':(5,2,3),'clkfreq/2':(2,1,2)}
judged=0
for i,t in enumerate(R):
    m=re.match(r'\s*(clkfreq\S*(?: \(high \d, low \d\))?) (PERIODS|TICKS) X (\d+)(.*?): Z (.*)',t)
    if not m: continue
    name,mode,X,note,z=m[1],m[2],int(m[3]),m[4],m[5]
    nr=8 if X<2e7 else 2
    runs=[list(map(int,s.split())) for s in z.split('|')]
    if nr==8: runs+=[list(map(int,s.split())) for s in R[i+1].split('runs 5 on')[1].split('|')]
    assert len(runs)==nr
    r,q,T=RQ[name]; gate=1000001 if X<2e7 else X
    want=(gate*q+r-1)//r if mode=='PERIODS' else gate
    vals=[v for run in runs for v in run[1:]]
    dev=sorted({v-want for v in vals}); w1=sorted({run[0]-want for run in runs})
    ok= all(abs(d)<=2 for d in dev) if mode=='PERIODS' else all(-2*T<=d<=3*T for d in dev)
    if not note: judged+=len(vals)
    print(f'{name:26}{mode:8}X{X:>9} {note:18} judged {len(vals):3} dev {dev} in-tol {ok} window1 dev {w1}')
print('judged in main cells',judged)
for t in R:
    if ' want ' in t:
        if not ('runs 8/8, pad right before and after 8, in step 8, refused as other rates\' 8, Z read twice alike 8' in t or 'runs 2/2, pad right before and after 2, in step 2, refused as other rates\' 2, Z read twice alike 2' in t): print('CONTROL?',t)
# clocks of judged windows: W = X + d
for i,t in enumerate(R):
    pass
print('cells with controls held',sum('controls held' in t for t in R))
