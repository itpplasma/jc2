#!/usr/bin/env python3
"""Characteristic-zero coordinate-axis Fitting ideals and annihilators.
Prediction: all 60 punctured low axes at d=10..13, both roots, are empty.
This is NOT a theorem about points with two or more nonzero low coordinates.
"""
import argparse, heapq, itertools, json, sys, time
from check_r8_ten_generator_fitting import Presentation
sys.set_int_max_str_digits(0)
EXPECTED={10:([170,88,57,45,35,30],[32,17,11,9,7,6]),11:([168,84,57,43,34,29,25],[34,17,12,9,7,6,5]),12:([168,87,61,44,34,31,25,23],[36,19,14,10,7,7,5,5]),13:([170,85,57,43,37,30,26,23,21],[39,19,13,10,9,7,6,5,3])}

def axis(d,r,root=0,prime=0,commutators_only=False):
    start=time.time(); A=Presentation(d,root,fixed={r:1},prime=prime)
    D=A.D; zero=(0,0,0)
    def ground(v):
        assert all(x.is_ground for x in v)
        return [x.get(zero,D.zero) for x in v]
    M=[[ground(col) for col in mm] for mm in A.M]
    def mv(mm,v):return [sum((mm[j][i]*v[j] for j in range(10)),D.zero) for i in range(10)]
    heap=[]; serial=itertools.count()
    for name,w,v in A.seeds:
        if commutators_only and name.startswith('R'):continue
        heapq.heappush(heap,(w,next(serial),name,(),ground(v)))
    piv={};chosen=[]; det=D.one
    while heap:
        wt,_,seed,word,vec=heapq.heappop(heap)
        assert all(not x or (wt-A.weights[i])%r==0 for i,x in enumerate(vec))
        red=list(vec)
        for k,(pw,pv) in sorted(piv.items()):
            if red[k]:
                assert wt>=pw and (wt-pw)%r==0
                c=red[k]; red=[x-c*y for x,y in zip(red,pv)]
        k=next((i for i,x in enumerate(red) if x),None)
        if k is None:continue
        c=red[k];det*=c; piv[k]=(wt,[x/c for x in red])
        chosen.append((wt,seed,word,k,vec))
        if len(chosen)==10:break
        for j in range(3):
            heapq.heappush(heap,(wt+A.hw[j],next(serial),seed,(j,)+word,mv(M[j],vec)))
    rank=len(chosen)
    if rank<10:return {'d':d,'r':r,'root':root,'rank':rank,'seconds':time.time()-start}
    def reduce(v,wt):
        v=list(v)
        for k,(pw,pv) in sorted(piv.items()):
            if v[k]:
                assert wt>=pw and (wt-pw)%r==0
                cc=v[k];v=[x-cc*y for x,y in zip(v,pv)]
        assert not any(v)
    for name,w,v in A.seeds:
        if not commutators_only or name.startswith('C'):reduce(ground(v),w)
    for wt,_,_,_,v in chosen:
        for j in range(3):reduce(mv(M[j],v),wt+A.hw[j])
    perm=[row[3] for row in chosen]
    det*=(-1)**sum(perm[i]>perm[j] for i in range(10) for j in range(i+1,10))
    degree=sum(row[0] for row in chosen)-sum(A.weights)
    assert degree%r==0
    exp=degree//r
    mat=[[chosen[j][-1][i] for j in range(10)]+[D(int(i==j)) for j in range(10)] for i in range(10)]
    for j in range(10):
        k=next(i for i in range(j,10) if mat[i][j]);mat[j],mat[k]=mat[k],mat[j]
        cc=mat[j][j];mat[j]=[x/cc for x in mat[j]]
        for i in range(10):
            if i!=j and mat[i][j]:
                cc=mat[i][j];mat[i]=[x-cc*y for x,y in zip(mat[i],mat[j])]
    ann=[]
    for j in range(10):
        coeff=[mat[i][10+j] for i in range(10)]
        exps=[(chosen[i][0]-A.weights[j])//r for i,x in enumerate(coeff) if x]
        assert all((chosen[i][0]-A.weights[j])%r==0 for i,x in enumerate(coeff) if x)
        ann.append(max(0,max(exps)))
    out={'d':d,'r':r,'root':root,'prime':prime,'rank':rank,'fitting_exponent':exp,
         'annihilator_exponents':ann,'module_annihilator_exponent':max(ann),
         'seed_count':len(A.seeds),'commutators_only':commutators_only,
         'columns':[{'weight':wt,'seed':seed,'word':word,'pivot_row':k} for wt,seed,word,k,_ in chosen],
         'determinant':str(D.to_sympy(det)),'seconds':time.time()-start}
    if not commutators_only:assert ann[0]==max(ann)
    if not prime and not commutators_only and d in EXPECTED:
        assert (exp,max(ann))==(EXPECTED[d][0][r-1],EXPECTED[d][1][r-1])
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--d',type=int,default=10);ap.add_argument('--r',type=int);ap.add_argument('--root',type=int);ap.add_argument('--prime',type=int,default=0);ap.add_argument('--out');ap.add_argument('--commutators-only',action='store_true');a=ap.parse_args()
    result=[]
    for root in ([a.root] if a.root is not None else [0,1]):
        for r in ([a.r] if a.r else range(1,a.d-3)):
            o=axis(a.d,r,root,a.prime,a.commutators_only);result.append(o)
            print({k:o[k] for k in ['d','r','root','rank','fitting_exponent','module_annihilator_exponent','seconds'] if k in o},flush=True)
            assert o['rank']==10
    if a.out:open(a.out,'w').write(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
