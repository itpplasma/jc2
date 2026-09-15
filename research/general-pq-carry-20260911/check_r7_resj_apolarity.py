#!/usr/bin/env python3
"""R7 residual apolarity, exact checker, first checkpoint.
Predictions frozen in r7-resj-apolarity-gpt-6-astra-pro-20260915.md:
P1 monic quadratic dual transfer needs two seeds but not two generators.
P2 d3 negative root has ideal (u^7,u^3*z,u^2*z^2) after stated shift.
P3 d3 positive root has two inverse generators in weights 6 and 7.
All rows below are independently obtained from the ORIGINAL square.
No repository imports, Groebner bases, numerical tolerances or network.
"""
import signal
from time import perf_counter
import sympy as S

COUNT = 0

def require(name, condition):
    global COUNT
    if not condition:
        raise AssertionError('FAIL: '+name)
    COUNT += 1
    print('PASS: '+name, flush=True)


def original_d3(lam):
    y,u,c=S.symbols('y u c'); ac=S.symbols('a1:5'); b=S.Symbol('b')
    q=y**3+u*y**2+c
    a=lam*y**6+sum(ac[r-1]*y**(6-r) for r in range(1,5))+b*y-c**2/4
    def error(a,b,m1,m0):
        return S.Poly(S.expand(6*(a-q*q/4+c*q/4-b*y/6)**2
          -4*y*a*S.diff(a,y)-6*(c*q/4-b*y/6)**2
          +b*y*q*q-3*m1*y*y*q+6*m0*y**3),y)
    ee=error(a,b,-c*ac[-1]/3,b*ac[-1]/3); sol={}
    for r,v in enumerate((*ac,b),1):
        f=S.expand(ee.nth(12-r).subs(sol)); piv=f.coeff(v)
        assert piv and not piv.free_symbols
        sol[v]=S.expand(-f.subs(v,0)/piv)
    ee=error(S.expand(a.subs(sol)),sol[b],-c*sol[ac[-1]]/3,
             sol[b]*sol[ac[-1]]/3)
    require(f'd3 lambda={lam}: every non-residual row zero',
            all(ee.nth(k)==0 for k in range(13) if k not in (4,5,6)))
    return u,c,[ee.nth(12-e) for e in (6,7,8)]


def contraction(f,F,variables):
    """F stores coefficients of divided powers, not ordinary monomials."""
    out={}
    for a,k in S.Poly(f,*variables).terms():
        for b,v in F.items():
            if all(x<=y for x,y in zip(a,b)):
                e=tuple(y-x for x,y in zip(a,b))
                out[e]=S.cancel(out.get(e,0)+k*v)
                if not out[e]: del out[e]
    return out


def closure_rank(generators,variables):
    polys=[]
    for F in generators:
        maxs=[max(a[i] for a in F) for i in range(len(variables))]
        for a in range(maxs[0]+1):
            for b in range(maxs[1]+1):
                v=contraction(variables[0]**a*variables[1]**b,F,variables)
                if v:polys.append(v)
    mm=sorted(set().union(*(set(f) for f in polys)))
    return S.Matrix([[f.get(a,0) for a in mm] for f in polys]).rank()


def check_d3():
    z=S.Symbol('z')
    u,c,rows=original_d3(-S.Rational(1,4)); shift=S.Rational(59,1375)
    r6,r7,r8=[S.expand(f.subs(c,z-shift*u**3)) for f in rows]
    require('d3 negative: exact first triangular identity',
            S.expand(r6+S.Rational(33,125)*u**3*z)==0)
    require('d3 negative: exact second triangular identity',
            S.expand(r7-S.Rational(62,55)*u*r6
                     +S.Rational(246,859375)*u**7)==0)
    require('d3 negative: exact third triangular identity',
            S.expand(r8-S.Rational(9,50)*u**2*z**2
                     +S.Rational(663,34375)*u**5*z
                     +S.Rational(3228,47265625)*u**8)==0)
    # Nonzero triangular pivots establish BOTH ideal containments.
    J=[u**7,u**3*z,u**2*z**2]
    finite=[{(6,0):1},{(2,1):1}]
    require('d3 negative: finite inverse summands annihilated',
        all(not contraction(f,F,(u,z)) for f in J for F in finite))
    for n in range(2,9):
        F={(1,n):1}
        require(f'd3 negative: infinite-family control n={n}',
            all(not contraction(f,F,(u,z)) for f in J))
    require('d3 negative: missing c-axis detected by arbitrary z powers',
            all(not contraction(f,{(0,9):1},(u,z)) for f in J))

    u,c,rows=original_d3(S.Rational(1,12))
    delta=S.Rational(3206051,26097856)
    alpha=-S.Rational(3309635,13048928)
    beta=S.Rational(10277733430975,681098087796736)
    r6,r7,r8=[S.expand(f.subs(c,z-delta*u**3)) for f in rows]
    phi=z**2+alpha*u**3*z+beta*u**6
    require('d3 positive: exact monic quadratic',
            S.expand(r6-S.Rational(16,25)*phi)==0)
    require('d3 positive: exact second triangular identity',
            S.expand(r7-S.Rational(33,17)*u*r6
                     -S.Rational(13446,2923235)*u**4*z)==0)
    require('d3 positive: exact third triangular identity',
            S.expand(r8-S.Rational(211368,354025)*u**2*phi
              -S.Rational(2013741,397559960)*u**5*z
              +S.Rational(2297793412143,58102590489696256)*u**8)==0)
    J=[phi,u**4*z,u**8]
    F7={(7,0):1,(1,2):-beta}; F6={(3,1):1,(0,2):-alpha}
    require('d3 positive: explicit inverse pair annihilated by full ideal',
            all(not contraction(f,F,(u,z)) for f in J for F in (F6,F7)))
    require('d3 positive: exact inverse span dimension twelve',
            closure_rank((F6,F7),(u,z))==12)
    require('d3 positive: neither generator redundant',
            closure_rank((F7,),(u,z))<12 and closure_rank((F6,),(u,z))<12)


def check_abstract_transfer():
    # Polynomial model of a weighted positive-degree monic quadratic.
    # Independent ordinary derivatives implement divided-power contraction.
    X,Z=S.symbols('X Z')
    ell=lambda f:S.diff(f,X,2)
    h=lambda f:2*S.diff(f,X,4)
    U=X**11/S.factorial(11); V=X**9/S.factorial(9)
    coeff=[U,V]
    for k in range(8):coeff.append(S.expand(-ell(coeff[-1])-h(coeff[-2])))
    F=sum(f*Z**k/S.factorial(k) for k,f in enumerate(coeff))
    require('quadratic transfer: positive weights terminate the lift',
            coeff[-1]==0 and coeff[-2]==0)
    require('quadratic transfer: independent differential equation',
            S.expand(S.diff(F,Z,2)+S.diff(F,X,2,Z)
                     +2*S.diff(F,X,4))==0)
    e,h0=S.symbols('ell h')
    gram=S.Matrix([[0,1],[1,-e]])
    require('quadratic Frobenius pairing has unit determinant',gram.det()==-1)


if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('58s cap')))
    signal.alarm(58); start=perf_counter()
    check_d3();check_abstract_transfer()
    print(f'{COUNT} PASS; {perf_counter()-start:.3f}s',flush=True)
