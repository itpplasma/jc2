#!/usr/bin/env python3
"""Exact regressions for 002-adapter-transport.md.
Predictions frozen before execution:
P1: sequential substitutions equal x=A(t)+z*t**R, y=t**(-H).
P2: every retained nonconstant exponent of A is >R when all source k>0.
P3: the determinant is -H*t**(R-H-1); the source exponent recurs by bk-a.
P4: the Hermite/binomial coefficient matrix equals direct full expansion.
P5: inverse substitution recovers every source coefficient, including zeros.
P6: maximal (not minimal) radial degree selects the R7 contact face.
P7: an injective translation need not preserve an independently chosen order.
P8: the same scalar cancels the entire highest-y face, not only one entry.
These finite regressions are not the universal proofs, which are in the note.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import gcd
import sympy as s

x,y,z,t=s.symbols('x y z t')
PASS=0

def check(name: str, condition) -> None:
    global PASS
    if not bool(condition):
        raise AssertionError('FAIL '+name)
    PASS+=1
    print('PASS '+name)

def equal(a,b):
    return s.expand(a-b)==0

@dataclass(frozen=True)
class Step:
    a: int
    b: int
    center: s.Expr

def collapsed(rho: int, h: int, center, steps: list[Step]):
    A=s.sympify(center); R=rho; H=h
    for step in steps:
        if step.a<1 or step.b<1 or gcd(step.a,step.b)!=1:
            raise ValueError('nonprimitive or nonpositive adapter')
        A=s.expand(A.subs(t,t**step.b)+step.center*t**(step.b*R))
        R=step.b*R-step.a
        H*=step.b
        if R-H<=0:
            raise ValueError('outside the retained positive-source chain')
    return A,R,H

def sequential(rho: int,h: int,center,steps: list[Step]):
    uu,tt=s.symbols('u0 t0')
    X=s.sympify(center)+uu*tt**rho; Y=tt**(-h)
    for j,st in enumerate(steps,1):
        vv,ss=s.symbols(f'u{j} t{j}')
        X=s.expand(X.subs({uu:st.center+vv*ss**(-st.a),tt:ss**st.b},simultaneous=True))
        Y=s.expand(Y.subs(tt,ss**st.b))
        uu,tt=vv,ss
    return X.subs({uu:z,tt:t},simultaneous=True),Y.subs(tt,t)

def coeffs(expr):
    out={}
    for term in s.Add.make_args(s.expand(expr)):
        if term==0:
            continue
        pw=term.as_powers_dict()
        i=int(pw.get(z,0)); j=int(pw.get(t,0))
        out[i,j]=out.get((i,j),0)+term/(z**i*t**j)
    return {key:s.expand(val) for key,val in out.items() if s.expand(val)!=0}

def image_monomial(i,j,A,R,H):
    return s.expand((A+z*t**R)**i*t**(-H*j))

def matrix_entry(i,j,a,k,A,R,H):
    if not 0<=a<=i:
        return s.Integer(0)
    exponent=k-R*a+H*j
    if exponent<0:
        return s.Integer(0)
    return s.binomial(i,a)*s.Poly(A**(i-a),t).coeff_monomial(t**exponent)

fixtures=[(4,1,1,[]),(4,1,1,[Step(5,4,s.Integer(1))]),
          (7,2,1,[Step(1,2,s.Integer(2)),Step(2,3,s.Integer(0)),Step(1,1,s.Integer(-1))]),
          (5,1,0,[Step(1,2,s.Integer(0)),Step(1,1,s.Integer(3))])]
for idx,(rho,h,center,steps) in enumerate(fixtures):
    A,R,H=collapsed(rho,h,center,steps)
    X,Y=sequential(rho,h,center,steps)
    check(f'chain {idx}: X',equal(X,A+z*t**R))
    check(f'chain {idx}: Y',equal(Y,t**(-H)))
    check(f'chain {idx}: centers above R',all(k==0 or k>R for (k,),c in s.Poly(A,t).terms() if c!=0))
    det=s.diff(X,z)*s.diff(Y,t)-s.diff(X,t)*s.diff(Y,z)
    check(f'chain {idx}: full determinant',equal(det,-H*t**(R-H-1)))
    k=rho-h
    for st in steps:
        k=st.b*k-st.a
    check(f'chain {idx}: source exponent',k==R-H)
    for i,j in [(0,0),(0,3),(1,0),(2,1),(3,2)]:
        direct=image_monomial(i,j,A,R,H)
        data=coeffs(direct)
        rebuilt=0
        for a in range(i+1):
            lo=R*a-H*j
            hi=R*a-H*j+(i-a)*max(s.Poly(A,t).degree(),0)
            for k0 in range(int(lo),int(hi)+1):
                c=matrix_entry(i,j,a,k0,A,R,H)
                if c!=0:
                    rebuilt+=c*z**a*t**k0
        check(f'chain {idx}: binomial {i},{j}',equal(direct,rebuilt))
        back=s.expand(direct.subs(z,(x-A)*t**(-R)))
        check(f'chain {idx}: inverse {i},{j}',equal(back,x**i*t**(-H*j)))

# A complete source pair; common-power hypotheses are deliberately NOT assigned.
P=x+y**2; Q=y+P**3
A,R,H=collapsed(4,1,1,[Step(5,4,s.Integer(1))])
F=s.expand(P.subs({x:A+z*t**R,y:t**(-H)},simultaneous=True))
G=s.expand(Q.subs({x:A+z*t**R,y:t**(-H)},simultaneous=True))
check('automorphism full source chain rule',equal(s.diff(F,z)*s.diff(G,t)-s.diff(F,t)*s.diff(G,z),-H*t**(R-H-1)))

# Defect transport in the R7 MAXIMUM-degree convention, including off-face terms.
HH=z*z+1; KK=z**3+s.Rational(3,2)*z
F=HH*t**2+t; G=KK*t**3+z/t
DD=s.expand(G**2-F**3)
rows=coeffs(DD); top=max(k for a,k in rows)
check('max radial convention',top==6)
face=sum(c*z**a for (a,k),c in rows.items() if k==top)
check('complete defect face',equal(face,KK**2-HH**3))
check('contact defect angular degree',s.degree(face,z)==2)
check('opposite minimum is not the R7 face',min(k for a,k in rows)!=6)
check('translation changes order',s.Poly((x-1).subs(x,1+z),z).terms()==[((1,),s.Integer(1))])

# Whole-face scalar cancellation; no claims about the Jacobian of this fixture.
m,n,U,V=2,3,2,3
P=2*x**(m*U)*y**(m*V)+x+y
Q=3*x**(n*U)*y**(n*V)+x*y+1
Lam=s.Rational(3**m,2**n)
DD=s.expand(Q**m-Lam*P**n)
check('entire top-y source face cancelled',s.degree(DD,y)<m*n*V)
shift=s.expand(DD.subs({x:1+z*t**4,y:t**(-1)},simultaneous=True))
check('translated cancelled polar exponent absent',all(k>-m*n*V for (a,k) in coeffs(shift)))
print(f'{PASS} PASS; 0 FAIL')
