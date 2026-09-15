#!/usr/bin/env python3
"""Exact checks for the joint H9/H10 incoming-edge exclusion.

Predictions, fixed BEFORE execution:
 P1. Q=d^3*t^2*(d^2*t+eta) has weight 1 for (-1,2).
 P2. The physical Jacobian in angular coordinates is minus
     tau^2*(A*N'-2*A'*N), where A=v^2*(v+eta).
 P3. Res_{v=-eta} v/A^3 = -15/eta^7, nonzero for eta != 0.
 P4. At eta=1, the polynomial source operator has rank 6 on degree <=6;
     adjoining the source v raises its rank to 7. A^2 spans its kernel.
 P5. Family C cannot contact at (3,4) or (3,5), but can at (2,3).
 P6. Complete homogeneous C-contact controls DO have nonzero source.
 P7. A different fractional-index rational-source control remains soluble.
All computations are exact; finite examples are regressions, not the
all-m proof. No Groebner basis or truncated marked system is used.
"""
from __future__ import annotations
import time
import sympy as s

start = time.monotonic()
checks = 0

def check(name: str, condition: bool) -> None:
    global checks
    if not condition:
        raise AssertionError(f"FAIL: {name}")
    checks += 1
    print(f"PASS: {name}")

def jac(f, g, x, y):
    return s.diff(f, x)*s.diff(g, y)-s.diff(f, y)*s.diff(g, x)

d, t, eta, tau, v = s.symbols('d t eta tau v', nonzero=True)
Q = d**3*t**2*(d**2*t+eta)
check('P1 weighted Euler identity', s.expand(-d*s.diff(Q,d)+2*t*s.diff(Q,t)-Q)==0)
A = s.expand(Q.subs({d:tau**-1,t:tau**2*v}, simultaneous=True)/tau)
check('angular face built from physical Q', s.expand(A-v**2*(v+eta))==0)
N = s.Function('N')(v)
physical_det = jac(tau**-1,tau**2*v,tau,v)
check('angular determinant', s.simplify(physical_det+1)==0)
angular = jac(tau*A,tau**2*N,tau,v)/physical_det
check('P2 source operator and sign', s.simplify(angular+tau**2*(A*s.diff(N,v)-2*s.diff(A,v)*N))==0)
rhs = s.cancel(v/A**3)
# Oracle 1: local Laurent coefficient built by translating the pole.
w = s.symbols('w')
coefficient = s.expand(s.series(rhs.subs(v,w-eta),w,0,0).removeO()).coeff(w,-1)
# Oracle 2: a rational pole's residue from differentiating its regular factor.
residue = s.simplify(s.diff(s.cancel((v+eta)**3*rhs),v,2).subs(v,-eta)/2)
check('P3 Laurent residue', s.simplify(coefficient+15/eta**7)==0)
check('independent differentiated residue', s.simplify(residue-coefficient)==0)
# Independent finite linear algebra from the differential operator definition.
A1=A.subs(eta,1)
columns=[]
for k in range(7):
    L=s.Poly(s.expand(A1*s.diff(v**k,v)-2*s.diff(A1,v)*v**k),v)
    columns.append(s.Matrix([L.nth(j) for j in range(9)]))
M=s.Matrix.hstack(*columns)
b=s.Matrix([int(j==1) for j in range(9)])
check('P4 operator rank', M.rank()==6)
check('P4 augmented source rank', M.row_join(b).rank()==7)
ker=s.Matrix([s.Poly(A1**2,v).nth(j) for j in range(7)])
check('P4 exact kernel A squared', M*ker==s.zeros(9,1))
# Physical contact arithmetic, symbolically in all m.
m=s.symbols('m',integer=True,positive=True)
n=3*m-1
contact=lambda W,E:s.expand(n*W-(n-m)*E-1)
check('P5 direct r4 contact has defect m',contact(3,4)==m)
check('P5 direct r5 contact has defect 1-m',contact(3,5)==1-m)
check('P5 (2,3) contact is possible',contact(2,3)==0)
# Do NOT refute sourced contacts: only their incoming common edge is excluded.
for mm in range(2,6):
    dd=3; nn=dd*mm-1
    coeff=[s.S.Zero]*(dd+1); coeff[dd]=s.S.One
    for j in range(dd,0,-1):
        coeff[j-1]=-coeff[j]*s.Rational(mm*j-1,mm*(dd-j+1))
    X=d**nn*t**(nn-mm)
    f=d*t*(X-1)
    g=t*sum(coeff[j]*X**j for j in range(dd+1))
    check(f'P6 actual C-contact control m={mm}',s.expand(jac(f,g,d,t)+coeff[0]*t)==0 and coeff[0]!=0)
# Fractional index r=3: rational source, actual pole, not marked descent.
H=d**3*t-1
B=t*H**2
U=d/H
check('P7 fractional rational source survives',s.cancel(jac(B,U,d,t)-1)==0)
check('P7 pole is genuine',s.cancel(U).as_numer_denom()[1].has(H) or s.Poly(s.cancel(U).as_numer_denom()[1],d,t).total_degree()>0)
print(f'PASS: {checks} exact checks in {time.monotonic()-start:.3f}s')
