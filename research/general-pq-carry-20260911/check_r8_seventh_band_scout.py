#!/usr/bin/env python3
"""Exact fixed-degree scout for the proposed seventh triangular band.

PREDICTION (scouting only, not a theorem): in H_(d,r)=A_d/(q_<r),
q_r^7 vanishes when 7r>4d and 5r<=3d.  We test representative cases
with every later q_i and source c retained, at both leading roots.
We also test a hostile point where q_r^6 survives, proving exponent six
cannot replace seven in the conjectured band.

The sibling core reconstructs the corrected residuals from the original
square and checks its independent ascending-y oracle.  This file then builds
the COMPLETE homogeneous Macaulay row space at the target weight over the
exact quadratic coefficient field.  No Groebner basis or modular rank is used.
"""
from itertools import product
import argparse, json, time
from check_r8_ten_generator_fifth_support import build


def exponents(weights,total):
    out=[]
    def rec(i,rem,a):
        if i==len(weights)-1:
            w=weights[i]
            if rem%w==0: out.append(tuple(a+[rem//w]))
            return
        w=weights[i]
        for n in range(rem//w+1): rec(i+1,rem-n*w,a+[n])
    if total>=0: rec(0,total,[])
    return out


def reduce_membership(rows,target,D):
    """Exact RREF membership over the coefficient field."""
    piv={}
    for row in rows:
        v=list(row)
        for k,p in sorted(piv.items()):
            if v[k]:
                c=v[k]; v=[x-c*y for x,y in zip(v,p)]
        k=next((i for i,x in enumerate(v) if x),None)
        if k is None: continue
        c=v[k]; v=[x/c for x in v]
        for kk,p in list(piv.items()):
            if p[k]:
                a=p[k]; piv[kk]=[x-a*y for x,y in zip(p,v)]
        piv[k]=v; piv=dict(sorted(piv.items()))
    v=list(target)
    for k,p in sorted(piv.items()):
        if v[k]:
            c=v[k]; v=[x-c*y for x,y in zip(v,p)]
    return len(piv), not any(v)


def check(d,r,N,root,oracle=True):
    low=tuple(range(r,d-3))
    R,X,E,b,_=build(d,root,low,oracle=oracle)
    D=R.domain
    weights=list(range(r,d-3))+[d-3,d-2,d]
    T=N*r
    mons=exponents(weights,T); pos={m:i for i,m in enumerate(mons)}
    rows=[]
    for e in range(2*d,min(4*d-3,T+1)):
        if not E[e]: continue
        for a in exponents(weights,T-e):
            g=E[e]*R.from_dict({a:D.one})
            v=[D.zero]*len(mons)
            for mon,c in g.items(): v[pos[mon]]=c
            if any(v): rows.append(v)
    target=[D.zero]*len(mons)
    target[pos[(N,)+(0,)*(len(weights)-1)]]=D.one
    rank,member=reduce_membership(rows,target,D)
    return {'d':d,'r':r,'N':N,'root':root,'weight':T,
            'ambient_dim':len(mons),'row_count':len(rows),'rank':rank,
            'member':bool(member),'original_square_oracle':bool(oracle)}


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--out'); args=ap.parse_args()
    t0=time.time(); results=[]
    positive=[(10,6),(17,10),(20,12)]
    for d,r in positive:
        assert 7*r>4*d and 5*r<=3*d
        for root in (0,1):
            z=check(d,r,7,root,oracle=(root==0)); results.append(z)
            assert z['member']; print('PASS q^7',d,r,'root',root,z['rank'],z['ambient_dim'],flush=True)
    # Hostile control: d=17,r=10 is in the strict proposed seventh band,
    # yet q_r^6 survives.  Thus a sixth-power replacement is false here.
    for root in (0,1):
        z=check(17,10,6,root,oracle=False); results.append(z)
        assert not z['member']; print('PASS q^6 survives 17 10 root',root,z['rank'],z['ambient_dim'],flush=True)
    payload={'status':'EXACT COMPUTATION','prediction':'7r>4d and 5r<=3d suggests q_r^7=0',
             'results':results,'seconds':time.time()-t0}
    if args.out:
        open(args.out,'w').write(json.dumps(payload,indent=2)+'\n')
    print('PASS all fixed systems seconds',round(payload['seconds'],3),flush=True)

if __name__=='__main__': main()
