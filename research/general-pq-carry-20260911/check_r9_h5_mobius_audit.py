#!/usr/bin/env python3
"""R9 exact controls for H5 Mobius normalization and CI shortcuts.

Coefficient identities and synthetic controls, not an H5/JC2 proof.
The identities were derived/explored before this published checker.
No claim of pre-registration before the earlier exploratory run.
Expected: the cubic primary term gains a factor 1+x; primary x^4
coefficients agree with the full fractional-power coefficient.
Requires Python and SymPy. No Groebner basis or floating point.
"""
import sympy as s
from time import perf_counter

COUNT = 0
START = perf_counter()

def require(ok, label):
    global COUNT
    if not bool(ok):
        raise AssertionError("FAIL: " + label)
    COUNT += 1
    print("PASS:", label)
    if perf_counter() - START > 40:
        raise TimeoutError("40-second cap")

def equal(a, b, label):
    require(s.cancel(a-b) == 0, label)

x, eps, r4 = s.symbols("x eps r4")
a10,a11,a20,a21,a22,a23,a30,a31,a32,a33,a34 = s.symbols(
    "a10 a11 a20 a21 a22 a23 a30 a31 a32 a33 a34")
P1=a10*eps+a11*(1-eps)
P2=sum(a*eps**(3-i)*(1-eps)**i
       for i,a in enumerate([a20,a21,a22,a23]))
P3=sum(a*eps**(4-i)*(1-eps)**i
       for i,a in enumerate([a30,a31,a32,a33,a34]))

aa=s.symbols("aa0:6")
D,v=5,7
B=(1-eps)**v*sum(aa[r]*eps**(D-r)*(1-eps)**r for r in range(D+1))
equal((1+x)**(v+D)*B.subs(eps,x/(1+x)),
      sum(aa[r]*x**(D-r) for r in range(D+1)),
      "exact full Mobius row-transfer dictionary")

for m,n in [(2,7),(3,7),(3,11)]:
    h=m*n; K=h-m-n; E=3*(m+n)-2
    p0=s.Rational(3*K+2,3); nu=p0/m
    ell3=6*K+1; q3=(ell3+1)//2
    v3=3*ell3-3*h; D3=6*h+2*ell3-q3-v3
    equal(D3,3*E+4,f"{m,n}: exact row degree")
    equal(v3+D3,15*p0+2*E-5,f"{m,n}: full outer exponent")
    Q1=s.cancel((1+x)*P1.subs(eps,x/(1+x)))
    Q2=s.cancel((1+x)**3*P2.subs(eps,x/(1+x)))
    Q3=s.cancel((1+x)**4*P3.subs(eps,x/(1+x)))
    coeffs=[nu,nu*(nu-1),s.binomial(nu,3)]
    polys=[P3,P2*P1,P1**3]
    expect=[Q3,Q2*Q1,(1+x)*Q1**3]
    all_transformed=0
    for j,(c,pol,goal) in enumerate(zip(coeffs,polys,expect),start=1):
        # Combine exponents before substitution: no arbitrary complex-power rules.
        source=eps**(2*E)*(1-eps)**(15*p0-9)*pol
        result=s.cancel((1+x)**(v3+D3)*
                        source.subs(eps,x/(1+x))/x**(2*E))
        equal(result,goal,f"{m,n}: primary summand {j} complete transform")
        all_transformed+=r4*c*result
    predicted=r4*(nu*a30+nu*(nu-1)*a20*a10+s.binomial(nu,3)*a10**3)
    equal(s.Poly(s.expand(all_transformed),x).nth(4),predicted,
          f"{m,n}: a_E includes the cubic contribution")
    require(s.binomial(nu,3)!=0,f"{m,n}: nonzero cubic coefficient")
    pp=p0-s.Rational(1,3)
    secondary=eps**(2*E+2)*(1-eps)**(15*pp-3)*P1
    sec=s.cancel((1+x)**(v3+D3)*
                 secondary.subs(eps,x/(1+x))/x**(2*E))
    equal(sec,x**2*Q1,f"{m,n}: first secondary mode has degree three")
    equal(s.Poly(sec,x).nth(4),0,f"{m,n}: secondary term contributes no a_E")

b,z,T0,T1=s.symbols("b z T0 T1")
M=s.Matrix([[T0,T1*b],[T1,T0]])
equal(M.det(),T0**2-b*T1**2,"finite-free generic norm")
require(M*M.adjugate()==M.det()*s.eye(2),"exact adjugate membership identity")

q,y=s.symbols("q y")
rows=[q*q-y*y,q**3-y**3]
require(all(s.expand(f.subs(y,q))==0 for f in rows),
        "axis-only control retains the whole mixed diagonal")
require(any(f.subs({q:1,y:0})!=0 for f in rows),"q-axis has no nonzero solution")
require(any(f.subs({q:0,y:1})!=0 for f in rows),"y-axis has no nonzero solution")
Mf=s.Matrix([[-q**3,q**4],[q**2,-q**3]])
equal(Mf.det(),0,"pure pivots do not force a nonzero mixed-fiber norm")
u=s.symbols("u")
equal((q-1).subs(q,u+1),u,"translation can raise the selected local order")
print(f"PASS: {COUNT} exact checks; {perf_counter()-START:.3f}s")
