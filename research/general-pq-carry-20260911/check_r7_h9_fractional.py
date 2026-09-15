#!/usr/bin/env python3
"""R7-H9 fractional checkpoint: predictions before execution.
P6: for every r>=2,p>=0, the stated physical rational control satisfies
    J(B,U)=t^p, gamma=p-1/r, and a genuine fixed-order H-pole.
P7: the algebraic kernel B^gamma has zero trace, checked with the
    multiplication matrix rather than assumed root-of-unity cancellation.
P8: the primitive zero-root-resonant boundary remains source-soluble;
    the source-order resonance and stated no-gap fixtures are insoluble.
Regressions only, no GB or numerical root selection; hard cap 55 seconds.
"""
from __future__ import annotations
import math, signal, time
import sympy as s
START=time.monotonic(); COUNT=0
x,t,v=s.symbols('x t v')

def check(test,label):
    global COUNT
    if not test: raise AssertionError('FAIL: '+label)
    COUNT+=1

def eq(expr,label): check(s.cancel(expr)==0,label)

def jac(B,U): return s.diff(B,x)*s.diff(U,t)-s.diff(B,t)*s.diff(U,x)

def physical_controls():
    for r,p in [(r,p) for r in range(2,6) for p in range(2)]+[(2,2),(3,2)]:
        H=x**r*t-1
        if r==2:
            B=t*H**3; X=x/H**2; L=3*p; power=2
            W,E,pole=4,6,2
        else:
            B=t*H**(r-1); X=x/H; L=(r-1)*p+r-3; power=r
            W,E,pole=r,r*(r-1),r-2
        U=B**p*sum(s.binomial(L,j)*(-1)**(L-j)*B**j*X**(power*j+1)/s.Integer(power*j+1)
                  for j in range(L+1))
        eq(jac(B,U)-t**p,f'direct rational bracket r={r},p={p}')
        eq(-x*s.diff(B,x)+r*t*s.diff(B,t)-r*B,'physical B weight')
        eq(-x*s.diff(U,x)+r*t*s.diff(U,t)-(r*p-1)*U,'physical U weight')
        eq(B*X**power-1-1/H,'inverse identity')
        check(math.gcd(W,E)==r,'full endpoint gcd')
        N=s.cancel(U.subs({x:1,t:v}))
        num,den=s.fraction(N)
        check(s.degree(num,v)-s.degree(den,v)==s.Rational(r*p-1,r)*W,'infinity resonance')
        value=s.cancel((v-1)**pole*N).subs(v,1)
        check(value.is_finite and value!=0,'genuine off-source pole')
    print('PASS: all-r/all-p formula regressions, exact physical derivatives')

def trace_oracle():
    B=s.symbols('B', nonzero=True)
    for r in range(2,8):
        M=s.zeros(r)
        for j in range(r-1): M[j+1,j]=1
        M[0,r-1]=B
        eq(s.trace(M**r)-r*B,'Kummer multiplication normalization')
        for p in range(3):
            eq(s.trace(M**(r*p-1)),'nontrivial character trace zero')
        check(s.trace(s.eye(r))==r,'trace fixes base scalars')
    print('PASS: independent companion-matrix trace oracle')

def source_image(A,d,T,p,cap):
    # From the derivative definition of the homogeneous bracket, with
    # V forced divisible only by rad(A), including every zero coefficient.
    rad=s.Poly(A,v).sqf_part().as_expr()
    images=[]
    for j in range(cap-s.degree(rad,v)+1):
        V=rad*v**j
        images.append(s.cancel(d*s.diff(V,v)-T*s.diff(A,v)*V/A))
    maxdeg=max([p]+[int(s.degree(f,v)) for f in images if f!=0])
    M=s.Matrix([[s.expand(f).coeff(v,k) for f in images] for k in range(maxdeg+1)])
    rhs=s.Matrix([s.Integer(k==p) for k in range(maxdeg+1)])
    return M.rank()==M.row_join(rhs).rank()

def zero_resonance_controls():
    B=t*(x*t-1)**2; U=1/(x*t-1)
    eq(jac(B,U)-t,'primitive zero-root exception is real')
    check(source_image(v*(v-1)**2,1,1,1,3),'retained degree-two primitive source')
    check(not source_image(v**2*(v-1),1,1,1,3),'source-order resonance excluded')
    check(not source_image(v*(v-1),3,2,0,2),'nonintegral infinity degree')
    check(not source_image(v*(v-1),1,1,0,2),'constant primitive no-gap')
    check(not source_image(v**2*(v-1)**2,1,2,2,8),'unit-slope no-gap extension')
    print('PASS: zero-root exception retained, forbidden source images rejected')

def main():
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55s cap')))
        signal.alarm(55)
    physical_controls(); trace_oracle(); zero_resonance_controls()
    print(f'PASS: {COUNT} exact checks in {time.monotonic()-START:.3f}s; NO UNIVERSAL H9 CLAIM')
if __name__=='__main__': main()
