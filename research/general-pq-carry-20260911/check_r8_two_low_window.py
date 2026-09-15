#!/usr/bin/env python3
"""Good-prime certificates of characteristic-zero two-low finite colength.
Predictions: q1,q2 zero windows start at 41,43,46,49 for d10..13;
the q_(d-5),q_(d-4) windows start at 37,37,41,43. Both roots retained.
Only full-rank minors are lifted; no modular deficiency is promoted.
"""
import argparse,json,signal,time
from functools import lru_cache
from check_r8_ten_generator_fitting import Presentation

@lru_cache(None)
def mons(r,h,t):
    if t<0:return ()
    return tuple((a,(t-r*a)//h) for a in range(t//r+1) if (t-r*a)%h==0)

def window(d,r,h,root=0,prime=30071,maxweight=150):
    assert 1<=r<h<=d-4
    st=time.time();A=Presentation(d,root,low=(r,h),prime=prime);p=prime
    print('BUILT',d,r,h,root,'seedcount',len(A.seeds),'seconds',time.time()-st,flush=True)
    columns=[]
    for name,wt,vec in A.seeds:
        cc=vec
        for c in range(min(9,(maxweight-wt)//A.hw[2])+1):
            bb=cc
            for b in range(min(9,(maxweight-wt-c*A.hw[2])//A.hw[1])+1):
                aa=bb
                for a in range(min(9,(maxweight-wt-c*A.hw[2]-b*A.hw[1])//A.hw[0])+1):
                    W=wt+a*A.hw[0]+b*A.hw[1]+c*A.hw[2]
                    sparse=[]
                    for i,f in enumerate(aa):
                        for m,coeff in f.items():
                            assert m[2:]==(0,0,0)
                            assert W==A.weights[i]+r*m[0]+h*m[1]
                            sparse.append((i,m[0],m[1],int(coeff)%p))
                    if sparse:columns.append((W,name,(a,b,c),sparse))
                    aa=A.mv(A.M[0],aa)
                bb=A.mv(A.M[1],bb)
            cc=A.mv(A.M[2],cc)
    out=[];zeros=0
    for T in range(3*d-5,maxweight+1):
        basis=[(i,a,b) for i,w in enumerate(A.weights) for a,b in mons(r,h,T-w)]
        idx={m:j for j,m in enumerate(basis)};piv={};chosen=[];det=1
        for W,name,powers,vec in columns:
            if len(piv)==len(basis):break
            for a,b in mons(r,h,T-W):
                v={idx[(i,x+a,y+b)]:k for i,x,y,k in vec}
                while v:
                    i=min(v)
                    if i in piv:
                        k=v[i]
                        for j,x in piv[i].items():
                            z=(v.get(j,0)-k*x)%p
                            if z:v[j]=z
                            elif j in v:del v[j]
                    else:
                        k=v[i];inv=pow(k,-1,p);piv[i]={j:x*inv%p for j,x in v.items()}
                        det=det*k%p;chosen.append((name,powers,(a,b),i));break
                if len(piv)==len(basis):break
        full=len(piv)==len(basis)
        print(T,len(basis),len(piv),flush=True)
        if full:
            perm=[v[-1] for v in chosen]
            det=det*((-1)**sum(perm[i]>perm[j] for i in range(len(perm)) for j in range(i+1,len(perm))))%p
            assert det
            out.append({'weight':T,'dimension':len(basis),'determinant_mod_p':det,'columns':chosen})
            zeros+=1
        else:out=[];zeros=0
        if zeros>=max(r,h):break
    assert zeros>=max(r,h),'No sufficient zero window certified'
    return {'d':d,'r':r,'h':h,'root':root,'prime':p,'zero_window':out,'cutoff':out[0]['weight'],'seconds':time.time()-st}

def main():
    a=argparse.ArgumentParser();a.add_argument('--d',type=int,default=12);a.add_argument('--r',type=int,default=7);a.add_argument('--h',type=int,default=8);a.add_argument('--root',type=int,default=0);a.add_argument('--prime',type=int,default=30071);a.add_argument('--maxweight',type=int,default=80);a.add_argument('--out');a=a.parse_args()
    signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('40-second cap')));signal.alarm(40)
    o=window(a.d,a.r,a.h,a.root,a.prime,a.maxweight)
    if a.out:open(a.out,'w').write(json.dumps(o,indent=2)+'\n')
    print('PASS',o['d'],o['root'],'cutoff',o['cutoff'],'seconds',o['seconds'])
if __name__=='__main__':main()
