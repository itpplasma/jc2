#!/usr/bin/env python3
"""R7 prefix continuation; predictions before computation.
P1 d=5: R10,R11,R12,R13 span weights36..40 at both embeddings of sqrt(15).
   Fixed minors below are nonzero; the CI Hilbert series has length572/top35.
P2 The original-square constructor agrees with an independent Poly-in-y
   oracle at d=4..6, including c=0, c!=0, and the zero point.
No rational Groebner bases. SymPy builds the exact original equations;
NumPy performs INTEGER modular elimination (p=30071, products <2**31).
Imports the definition-checked previous checkpoint from this same branch.
"""
import signal
from time import perf_counter
import numpy as np
import sympy as S
from check_r7_finite_colength_astra import build, columns, original_poly_oracle

P = 30071
RANGES5 = {
 36: ((0,280),(328,397),(469,512)),
 37: ((0,306),(361,433),(517,560)),
 38: ((0,333),(396,472),(568,611)),
 39: ((0,361),(433,513),(622,665)),
 40: ((0,392),(473,556),(680,723)),
}
DETS5 = {3131:(11186,7508,805,23699,15934),
         26940:(15311,23039,6223,682,14600)}
COUNT=0

def require(name, condition):
    global COUNT
    if not condition: raise AssertionError('FAIL: '+name)
    COUNT += 1
    print('PASS: '+name, flush=True)

def determinant_mod(a, p=P):
    a=np.asarray(a,dtype=np.int64).copy()
    n,m=a.shape
    if n!=m: raise ValueError('Square minor required')
    det=1
    for k in range(n):
        nz=np.flatnonzero(a[k:,k])
        if not len(nz):return 0
        i=k+int(nz[0])
        if i!=k:
            a[[i,k]]=a[[k,i]]
            det=-det
        z=int(a[k,k]); det=det*z%p
        a[k,k:]=a[k,k:]*pow(z,-1,p)%p
        a[k+1:,k:]=(a[k+1:,k:]-a[k+1:,k:k+1]*a[k:k+1,k:])%p
    return det%p

def check_prefix5(data):
    R,vs,rows,*_=data
    for root,expected in DETS5.items():
        require(f'd5 embedding {root}',(root*root-15)%P==0)
        for i,t in enumerate(range(36,41)):
            mon,cc=columns((1,2,3,5),{e:rows[e] for e in range(10,14)},t,root,P)
            ids=[j for lo,hi in RANGES5[t] for j in range(lo,hi+1)]
            mat=np.asarray(cc,dtype=np.int64)[ids].T
            require(f'd5 weight {t}: prescribed size',len(ids)==len(mon))
            require(f'd5 root {root}, weight {t}: determinant',
                    determinant_mod(mat)==expected[i] and expected[i]!=0)
    t=S.Symbol('t')
    h=S.Poly(S.cancel(S.prod(1-t**e for e in range(10,14))/
                       S.prod(1-t**e for e in (1,2,3,5))),t)
    require('CI5 Hilbert length572 and top35',h.eval(1)==572 and h.degree()==35)

def main():
    start=perf_counter()
    for n in (3,5,7):
        a=S.Matrix(n,n,lambda i,j:(i+2)**j+(3 if i==j else 0))
        require(f'independent determinant oracle n={n}',
                determinant_mod(np.array(a.tolist(),dtype=np.int64)%P)==int(a.det())%P)
    for d in range(4,7):
        data=build(d)
        dense=tuple((-1)**i*(i+1) for i in range(d-2))
        pts=(dense+(0,),dense+(2,),(0,)*(d-1),(0,)*(d-2)+(1,))
        require(f'original-square oracle d={d}',all(original_poly_oracle(data,v) for v in pts))
        if d==5:check_prefix5(data)
    print(f'{COUNT} PASS, 0 FAIL; {perf_counter()-start:.3f} seconds')

if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('58 second cap')))
    signal.alarm(58)
    main()
