#!/usr/bin/env python3
"""Exact finite-j determinant certificates for the R5 residual miner.

AUTHOR PROOF, j=2,3,4,5 ONLY; no uniform Res_j claim.
No Groebner basis. The prime computations certify nonzero minors of FIXED
characteristic-zero matrices, not an inference from a mod-p unit ideal.
At j=3,4,5 the cubic matrix has full ROW rank and the quadratic matrix
has full COLUMN rank, with augmented rank one larger. Both facts lift.

Predictions before the initial probes: b^(j-1) nonmember and b^j member.
The nonmembership prediction FAILED at j=4,5: the minimum exponent is 3.
Frozen replay predictions are the six determinants below, the j=2
resultants, and (rank,augmented rank)=(18,19),(46,47),(104,105) at N=2.

Uses the independently checked complete equation builder in
check_r5_resj_miner.py. Every run is capped at 58 seconds. The exposed
macaulay_mod function gives the controller a sparse finite-field matrix
for further probes without changing the polynomial presentation.
"""
from functools import lru_cache
import math,signal,time
import sympy as S
from check_r5_resj_miner import build

CERTIFICATES={
 3: dict(p=10000019,last=39,omit=[(28,31)],
         roots=[(9622665,1012208),(4663077,2575503)],rows=36,cols=65),
 4: dict(p=10000019,last=215,omit=[(108,115),(153,162),(194,202)],
         roots=[(8229965,785294),(3992281,882073)],rows=189,cols=290),
 5: dict(p=10000079,last=885,
         omit=[(350,366),(490,511),(619,639),(729,744),(825,836)],
         roots=[(6374808,4405243),(8170762,119403)],rows=798,cols=1027)
}

@lru_cache(None)
def monomials(weights,total):
    if total<0:return ()
    if not weights:return ((),) if total==0 else ()
    return tuple((a,)+tail for a in range(total//weights[0]+1)
                 for tail in monomials(weights[1:],total-a*weights[0]))

def reduce_polynomial(poly,p,x):
    def rat(v):
        den=int(v.denominator)%p
        if not den:raise ArithmeticError('bad reduction: coefficient denominator')
        return int(v.numerator)*pow(den,-1,p)%p
    out={m:rat(v) for m,v in poly.a.items()}
    for m,v in poly.b.items():out[m]=(out.get(m,0)+x*rat(v))%p
    return {m:v for m,v in out.items() if v}

def macaulay_mod(j,power,p,x,M=None):
    """Return monomial rows, ordered column specifications and sparse columns.
    No row or coefficient stratum is dropped; c is an ordinary free variable.
    """
    d=j+1;M=M or build(d);w=tuple(list(range(1,d-1))+[d]);T=power*(2*d-1)
    rows=monomials(w,T);index={m:i for i,m in enumerate(rows)}
    pd={e:reduce_polynomial(poly,p,x) for e,poly in M['E'].items()}
    spec=[(e,m) for e in M['E'] for m in monomials(w,T-e)]
    def column(k):
        e,shift=spec[k]
        return {index[tuple(a+b for a,b in zip(m,shift))]:v for m,v in pd[e].items()}
    target={index[m]:v for m,v in reduce_polynomial(M['b']**power,p,x).items()}
    return rows,spec,column,target

class Elimination:
    def __init__(self,p):self.p=p;self.basis={};self.rows=[];self.det=1
    def add(self,v,insert=True):
        p=self.p;v=dict(v)
        while v:
            i=min(v)
            if i not in self.basis:
                if insert:
                    self.rows.append(i);self.det=self.det*v[i]%p
                    a=pow(v[i],-1,p);self.basis[i]={k:a*b%p for k,b in v.items()}
                return True
            a=v[i]
            for k,b in self.basis[i].items():
                value=(v.get(k,0)-a*b)%p
                if value:v[k]=value
                elif k in v:del v[k]
        return False
    def determinant(self):
        inversions=sum(a>b for i,a in enumerate(self.rows) for b in self.rows[i+1:])
        return self.det*(-1 if inversions%2 else 1)%self.p


def exact_norm_oracle():
    """Independent characteristic-zero determinant, using regular representation.
    Test the candidate that the j=3 tail norm uses only construction primes.
    The candidate FAILS: a nontrivial numerator remains after their removal.
    """
    from sympy.polys.matrices import DomainMatrix
    from sympy.polys.domains import QQ
    j=3;d=4;M=build(d);C=M['C'];w=(1,2,4);T=21
    rows=monomials(w,T);index={m:i for i,m in enumerate(rows)}
    spec=[(e,m) for e in M['E'] for m in monomials(w,T-e)]
    cert=CERTIFICATES[j];skip={a for lo,hi in cert['omit'] for a in range(lo,hi+1)}
    selected=[a for a in range(cert['last']+1) if a not in skip]
    data={}
    def put(i,k,v):
        if v:data.setdefault(i,{})[k]=v
    for col,k in enumerate(selected):
        e,shift=spec[k];poly=M['E'][e]
        for m in set(poly.a)|set(poly.b):
            row=index[tuple(a+b for a,b in zip(m,shift))]
            a=poly.a.get(m,QQ.zero);b=poly.b.get(m,QQ.zero)
            put(2*row,2*col,a);put(2*row,2*col+1,C.q*b)
            put(2*row+1,2*col,b);put(2*row+1,2*col+1,a+C.p*b)
    N=len(rows);norm=DomainMatrix(data,(2*N,2*N),QQ).det()
    p=cert['p']
    assert int(norm.numerator)%p*pow(int(norm.denominator),-1,p)%p == \
           cert['roots'][0][1]*cert['roots'][1][1]%p
    construction=-3*d*S.Rational(3,4*d-3)**(2*d-2)*S.prod((4*d-r)**2-12*d for r in range(1,2*d-1))
    primes=set(S.factorint(S.numer(construction)))|set(S.factorint(S.denom(construction)))
    remaining=abs(int(norm.numerator))
    for prime in sorted(primes):
        if prime<2:continue
        while remaining%prime==0:remaining//=prime
    assert remaining>1
    assert len(str(norm.numerator))==454 and len(str(norm.denominator))==628
    print('PASS exact 72x72 rational norm; reuse of construction prime support REFUTED',flush=True)


def check():
    x,q,c=S.symbols('x q1 c');M=build(3)
    expected=[1025,7323721655258186443534573944585584640000]
    for root,res in zip((S.Rational(1,5),S.Rational(2,5)),expected):
        pp=[S.Poly(R.expr().subs({x:root,q:1}),c).clear_denoms()[1].primitive()[1]
            for R in M['E'].values()]
        assert S.resultant(pp[0].as_expr(),pp[1].as_expr(),c)==res
        # q1=0 has b=0 identically, so this split loses no zero stratum.
        assert S.expand(M['b'].expr().subs({x:root,q:0}))==0
        print('PASS j=2 root',root,'resultant',res,'and q1=0 target',flush=True)
    for j,cert in CERTIFICATES.items():
        M=build(j+1);p=cert['p'];d=j+1
        assert S.isprime(p)
        skip={a for l,h in cert['omit'] for a in range(l,h+1)}
        selected=[a for a in range(cert['last']+1) if a not in skip]
        for root,det in cert['roots']:
            assert (12*(2*d-1)**2*root**2-12*d*(2*d-1)*root+d*(3*d-1))%p==0
            rows,spec,column,target=macaulay_mod(j,3,p,root,M)
            assert len(rows)==cert['rows'] and len(spec)==cert['cols']
            assert len(selected)==len(rows)
            elimination=Elimination(p)
            assert all(elimination.add(column(k)) for k in selected)
            assert set(elimination.rows)==set(range(len(rows)))
            assert elimination.determinant()==det
            assert not elimination.add(target,False)
            print('PASS j=%d xbar=%d cubic %dx%d minor det=%d mod %d'
                  %(j,root,len(rows),len(rows),det,p),flush=True)
            rows2,spec2,column2,target2=macaulay_mod(j,2,p,root,M)
            small=Elimination(p)
            assert all(small.add(column2(k)) for k in range(len(spec2)))
            assert small.add(target2,False)
            assert len(spec2)=={3:18,4:46,5:104}[j]
            print('PASS j=%d xbar=%d quadratic rank %d, augmented %d'
                  %(j,root,len(spec2),len(spec2)+1),flush=True)
    exact_norm_oracle()
    print('PASS fixed-j characteristic-zero certificates; no claim for j>=6')

if __name__=='__main__':
    def expired(*_):raise TimeoutError('58-second certificate budget exceeded')
    signal.signal(signal.SIGALRM,expired);signal.alarm(58);t=time.monotonic()
    check();print('elapsed %.3fs'%(time.monotonic()-t))
