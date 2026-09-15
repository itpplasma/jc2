#!/usr/bin/env python3
"""Exact polynomial Euclidean closure on a two-low-coordinate chart.
Prediction: d12, q7=1, q8 indeterminate is empty. This fixed test passes.
Other eager-elimination tests can hit the cap; use the graded-window checker.
Only scalar coefficients are inverted, never the remaining coordinate.
"""
import argparse,json,signal,time
from collections import deque
from check_r8_ten_generator_fitting import Presentation
from sympy.polys.rings import ring

def chart(d,r,h,root=0,prime=0):
    start=time.time();A=Presentation(d,root,low=(h,),fixed={r:1},prime=prime)
    R,t=ring('t',A.D);D=A.D
    def conv(v):
        ans=[]
        for f in v:
            assert all(m[1:]==(0,0,0) for m in f)
            ans.append(R.from_dict({(m[0],):c for m,c in f.items()}))
        return ans
    M=[[conv(v) for v in mm] for mm in A.M]
    def mv(mm,v):return [sum((mm[j][i]*v[j] for j in range(10)),R.zero) for i in range(10)]
    q=deque(conv(v) for _,_,v in A.seeds);piv={};events=[];operations=0
    print('BUILT',d,r,h,root,'seeds',len(q),'seconds',time.time()-start,flush=True)
    while q:
        v=q.popleft()
        while any(v):
            operations+=1;i=max(j for j,f in enumerate(v) if f)
            n=v[i].degree();lc=v[i].LC
            if i in piv and n>=piv[i][0]:
                pw,pv=piv[i];factor=lc*t**(n-pw)
                v=[x-factor*y for x,y in zip(v,pv)]
            else:
                v=[x/lc for x in v]
                if i in piv:q.append(piv[i][1])
                piv[i]=(n,v);events.append((i,n))
                for mm in M:q.append(mv(mm,v))
                break
        if len(piv)==10 and all(pw==0 for pw,_ in piv.values()):break
    assert len(piv)==10 and all(pw==0 for pw,_ in piv.values()),'nonunit remaining pivots'
    unit=[]
    for i in range(10):
        v=list(piv[i][1])
        for j in range(i):
            factor=v[j];v=[x-factor*y for x,y in zip(v,unit[j])]
        assert all(f==R(int(j==i)) for j,f in enumerate(v));unit.append(v)
    return {'d':d,'normalized':r,'parameter':h,'root':root,'prime':prime,'unit_fitting':True,'pivot_events':events,'operations':operations,'seconds':time.time()-start,'scalar_divisions_only':True}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--d',type=int,default=12);ap.add_argument('--r',type=int,default=7);ap.add_argument('--h',type=int,default=8);ap.add_argument('--root',type=int,default=0);ap.add_argument('--prime',type=int,default=0);ap.add_argument('--out');a=ap.parse_args()
    signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('40-second cap')));signal.alarm(40)
    o=chart(a.d,a.r,a.h,a.root,a.prime)
    if a.out:open(a.out,'w').write(json.dumps(o,indent=2)+'\n')
    print(o)
if __name__=='__main__':main()
