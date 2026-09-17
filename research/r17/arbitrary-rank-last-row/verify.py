#!/usr/bin/env python3
"""Exact regressions for R17. Finite tests do not prove the universal notes."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import platform
import sympy as s

x, y, z, h, p, Z = s.symbols('x y z h p Z')
checks = 0
categories: dict[str, int] = {}
records: list[dict] = []

def eq(a, b=0, category='identity'):
    global checks
    assert s.cancel(a-b) == 0, (category, s.factor(a-b))
    checks += 1
    categories[category] = categories.get(category, 0)+1

def truth(value, category):
    global checks
    assert value, category
    checks += 1
    categories[category] = categories.get(category, 0)+1

def jac(P, Q):
    return s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)

def native(F, L, D):
    P = y*F.subs(h, y*L.subs(z,x*y))+D
    px = s.diff(P,x).subs(x,z/y).subs(y,h/L)
    py = s.diff(P,y).subs(x,z/y).subs(y,h/L)
    eq(px, s.diff(D,x).subs(x,z*L/h)+h**3*s.diff(L,z)*s.diff(F,h)/L**3, 'native_px')
    eq(py, F+h*s.diff(F,h)*(L+z*s.diff(L,z))/L, 'native_py')
    return P

def norm_record(F, L, D):
    # Norm of the literal native P_x on the residual P_y=0 algebra.
    r=s.degree(F,h)
    G=s.gcd(F,s.diff(F,h))
    A=s.cancel(F/G); B=s.cancel(s.diff(F,h)/G)
    C=s.expand(L*A+(L+z*s.diff(L,z))*h*B)
    if F.subs(h,0)==0:
        C=s.cancel(C/h)
    k=s.degree(C,h)
    truth(k>0, 'positive_norm_rank')
    H=s.cancel(s.diff(D,x).subs(x,z*L/h)+h**3*s.diff(L,z)*s.diff(F,h)/L**3)
    Hnum,Hden=s.fraction(H)
    a=s.Poly(C,h).LC()
    num=s.resultant(C,Hnum,h)/a**s.degree(Hnum,h)
    den=s.resultant(C,Hden,h)/a**s.degree(Hden,h)
    N=s.factor(s.cancel(num/den))
    n,d=s.fraction(N)
    truth(n!=0, 'nonzero_norm')
    Ar=s.expand((r+1)*L+r*z*s.diff(L,z))
    # Every zero away from the exceptional parameters is an actual critical point.
    rem=s.Poly(n,z)
    bad=s.Poly(L*Ar,z)
    while True:
        g=s.gcd(rem,bad)
        if g.degree()==0: break
        rem=rem.exquo(g)
    truth(rem.degree()>0, 'admissible_critical_zero')
    truth(s.degree(n,z)>=s.degree(d,z), 'no_norm_zero_infinity')
    good=s.Poly(Ar,z).exquo(s.gcd(s.Poly(Ar,z),s.Poly(L,z)))
    truth(good.degree()>0, 'leading_coefficient_root_outside_L')
    records.append({'F':str(F),'L':str(L),'D':str(D),'norm_rank':int(k),
                    'norm':str(N),'admissible_zero_degree':int(rem.degree())})

# Independent native derivative comparisons, including multiple repeated clusters,
# zero roots, and vanishing middle coefficients.
Fs=[(h-1)**2*(h+2)**3, (h-1)*(h+1), h**3+1,
    h**2*(h-1)**2, h**4, (h-1)**2*(h+1)**2]
Ls=[z-1,(z-1)**2,(z-1)**2*(z+2),z**2+1]
Ds=[x, x**2+3*x, s.Integer(7)]
for F in Fs:
    for L in Ls:
        for D in Ds:
            native(F,L,D)

for F,L,D in [
    ((h-1)**2*(h+1)**2,z-1,x),
    ((h-1)**2*(h+2)**3,z-1,x),
    ((h-1)*(h+1),(z-1)**2,x),
    ((h-1)**2*(h+1), (z-1)**2*(z+2), x),
    (h**3+1,z-1,x**2+x),
    (h**2*(h-1)**2,z-1,x),
    (h**2*(h-1)*(h+1),(z-1)**2,x),
]:
    norm_record(s.expand(F),s.expand(L),D)

# The norm proof deliberately distinguishes D constant: a submersion exists.
F=h-1; L=z-1; D=s.Integer(0)
P=s.expand(native(F,L,D))
eq(P,x*y**3-y**2-y,'constant_D_control')
eq(s.diff(P,x),y**3,'constant_D_control')
eq(s.diff(P,y).subs(y,0),-1,'constant_D_control')
# This P has no critical point, so "all D imply critical" is false.

# Zero-root F with nonlinear D has explicit affine critical points on y=0.
for F in [h,h**3,h**2*(h-1)**2]:
    P=y*F.subs(h,y*(x*y-1))+(x-2)**3
    eq(s.diff(P,x).subs({x:2,y:0}),0,'zero_root_F')
    eq(s.diff(P,y).subs({x:2,y:0}),0,'zero_root_F')

# Monomial F, D'=lambda: critical curve Ar=0 and exact polynomial in y.
for r in range(1,7):
    L=z-1
    gamma=s.Rational(r+1,2*r+1)
    P=y*(y*(x*y-1))**r+3*x
    eq(s.diff(P,y).subs(x,gamma/y),0,'monomial_F')
    expected=3+r*y**(r+2)*(gamma-1)**(r-1)
    eq(s.diff(P,x).subs(x,gamma/y),expected,'monomial_F')
    truth(s.degree(expected,y)==r+2 and expected.subs(y,0)!=0,'monomial_F')

# Constant L falsifier to any unguarded theorem; all four inverse identities.
U,V=s.symbols('U V')
for F in [h**3,(h-1)**2*(h+2),h**4+1]:
    P=y*F.subs(h,2*y)+3*x+5; Q=y
    A=(U-5-V*F.subs(h,2*V))/3; B=V
    eq(jac(P,Q),3,'constant_L_automorphism')
    eq(A.subs({U:P,V:Q},simultaneous=True),x,'four_inverse')
    eq(B.subs({U:P,V:Q},simultaneous=True),y,'four_inverse')
    eq(P.subs({x:A,y:B},simultaneous=True),U,'four_inverse')
    eq(Q.subs({x:A,y:B},simultaneous=True),V,'four_inverse')

# Exact valuation inequalities for repeated L and degenerate h=0 clusters.
for ell in range(1,13):
    for m in range(1,13):
        val=-2*ell+s.Rational(2,m)
        truth(val<=0,'local_valuation')
        truth((val==0)==(ell==1 and m==1),'local_valuation')

# Rational/binomial cluster controls: exact J=1, not polynomial Q.
for m in range(2,9):
    for ell in range(1,8):
        c=(m-1)*ell-m
        if c==0: continue
        P=x**((m-1)*ell)*y**m
        Q=x*y/(c*P)
        eq(jac(P,Q),1,'rational_cluster')
        truth(s.denom(s.cancel(Q))!=1,'rational_cluster')


# E1: compress the entire original-fibre mate into its characteristic determinant.
def determinant_case(P,Q):
    f=s.Poly(P-p,y)
    d=f.degree(); a=f.LC(); g=f.as_expr()/a
    def rem(v):
        num,den=s.fraction(s.cancel(v))
        num=s.rem(num,g,y); den=s.rem(den,g,y)
        return s.cancel(s.rem(num*s.invert(den,g,y),g,y))
    def column(v):
        v=s.Poly(rem(v),y)
        return s.Matrix([v.nth(i) for i in range(d)])
    def mul(v):
        return s.Matrix.hstack(*[column(v*y**j) for j in range(d)])
    q=rem(Q); k=s.factor(jac(P,Q))
    truth(k!=0 and not k.has(x,y),'constant_J_determinant')
    MQ=mul(q)
    C=s.Matrix.hstack(*[column(q**j) for j in range(d)])
    I=s.factor(C.det())
    R=s.factor(MQ.charpoly(Z).as_expr())
    truth(I!=0,'mate_primitive_control')
    eq(rem(s.diff(R,x).subs(Z,q)-k*s.diff(R,Z).subs(Z,q)/s.diff(P,y)),
       0,'determinant_transport')
    eq(mul(s.diff(R,x).subs(Z,q)).det(), (k/a)**d*I**2,'norm_index')
    eq(s.discriminant(R,Z),I**2*s.discriminant(g,y),'discriminant_index')
    if d>1:
        eq(s.diff(s.trace(MQ),x),0,'trace_transport')
        truth(s.degree(s.diff(R,x),Z)<=d-2,'whole_row_degree')
    return s.factor(R),s.factor(I)

for d in range(2,5):
    P=x+y**d
    determinant_case(P,y+P**2)
q0=x+y**2
R,I=determinant_case(q0**2+y,q0)
eq(R,Z**4-2*p*Z**2-Z+p**2+x,'nontrivial_automorphism_determinant')
P=x+(y**2-1)**3
R,I=determinant_case(P,y)
eq(R,(Z**2-1)**3+x-p,'two_repeated_clusters_automorphism')
R,I=determinant_case(y**2,-x/(2*y))
eq(R,Z**2-x**2/(4*p),'rational_nonterminal_determinant')
eq(I,-x/(2*p),'rational_nonterminal_determinant')
# This last rational pair has degree two over C(P,Q), not degree one.

# E3b: nonconstant R(x,xy) does NOT preserve MC's criticality conclusion.
P0=x*y**3-y**2-y
Pshift=s.expand(P0.subs(y,y+x))
Rextra=3*z**2+3*x**2*z+x**4-2*z-x**2-x
eq(Pshift,P0+Rextra.subs(z,x*y),'mixed_remainder_falsifier')
eq(Pshift.subs(y,y-x),P0,'mixed_remainder_falsifier')
eq(s.diff(Pshift,x)-s.diff(Pshift,y),(x+y)**3,'mixed_remainder_falsifier')
eq(s.diff(Pshift,y).subs(y,-x),-1,'mixed_remainder_falsifier')
# If both partials vanished, the difference forces y=-x, contradicting -1.

out={'status':'PASS','checks':checks,'categories':categories,'norm_cases':records,
     'python':platform.python_version(),'sympy':s.__version__,
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'scope':'Exact regressions, not an all-rank proof or terminal JC2 result.'}
Path(__file__).with_name('verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='norm_cases'},indent=2))
