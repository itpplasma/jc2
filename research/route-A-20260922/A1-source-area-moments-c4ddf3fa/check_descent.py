#!/usr/bin/env python3
"""Independent exact controls for the finite residue-descent paper.

This does not certify the general paper proof. It tests the source map,
complete divisor matrix, direct curve residues and the local decoder by
separate exact calculations, with retained-component and submersion guards.
Run: python3 check_descent.py (requires SymPy).
"""
from __future__ import annotations
import hashlib
from pathlib import Path
import sympy as S

s, t, v, z, T, p = S.symbols('s t v z T p')
count = 0


def require(test: bool, what: str) -> None:
    global count
    if not test:
        raise AssertionError(what)
    count += 1


def equal(a: S.Expr, b: S.Expr, what: str) -> None:
    require(S.cancel(a-b) == 0, what)


def jac(A: S.Expr, B: S.Expr) -> S.Expr:
    return S.diff(A, s)*S.diff(B, t)-S.diff(A, t)*S.diff(B, s)


def integral_0(poly: S.Expr, variable: S.Symbol) -> S.Expr:
    antiderivative = S.integrate(S.expand(poly), variable)
    return S.expand(antiderivative-antiderivative.subs(variable, 0))


def alpha_source(P: S.Expr, n: int) -> S.Expr:
    return integral_0(P.subs(t,v)**n, v).subs(v,t)


# One reducible fibre. The complete divisor matrix is recovered from the
# actual source functions s=T/h(z), f_rho=z-rho, not from lambda's formula.
for roots, k in [([1],1),([1],3),([1,2],2),([1,2,3],3)]:
    h = S.prod(z-r for r in roots)
    a = len(roots)
    P = S.expand(s*h.subs(z,s**k*t))
    I = integral_0(h**(k-1),z)
    R = I.subs(z,s**k*t)/P**k
    equal(jac(P,R),1,'actual rational mate')
    source_functions = [T/h]+[z-r for r in roots]
    V = S.zeros(a+1,a+1)
    for j,F in enumerate(source_functions):
        logarithmic = S.cancel(S.diff(F,z)/F)
        for i,r in enumerate(roots):
            V[i,j] = S.limit((z-r)*logarithmic,z,r)
        num,den = S.fraction(S.cancel(F))
        V[a,j] = S.degree(den,z)-S.degree(num,z)
    require(V.rank()==a,'complete divisor rank')
    require(V*S.ones(a+1,1)==S.zeros(a+1,1),'whole-fibre relation')
    require(len(V.nullspace())==1,'no extra complete-divisor relation')
    require(V.nullspace()[0]==S.ones(a+1,1),'kernel is fibre diagonal')
    for n in range(k):
        W = alpha_source(P,n)
        pulled = S.cancel(W.subs({s:T/h,t:z*h**k/T**k},simultaneous=True)
                          *S.diff(T/h,z))
        # Calculate finite residues from the actual pulled source primitive.
        observed = []
        for r in roots:
            observed.append(S.limit((z-r)*pulled,z,r))
        # At infinity: - pulled(1/w)/w^2. The w^-1 coefficient is - the
        # z^-1 coefficient at infinity, obtained by a direct Laurent series.
        w = S.Symbol('w')
        infinity_form = S.cancel(-pulled.subs(z,1/w)/w**2)
        observed.append(S.expand(S.series(infinity_form,w,0,1).removeO()).coeff(w,-1))
        lambda_vector = S.Matrix([0]+[-I.subs(z,r) if n==k-1 else 0
                                      for r in roots])
        require(all(S.cancel(x)==0 for x in S.Matrix(observed)-V*lambda_vector),
                'direct complete curve residues equal divisor decoder')
        require((S.Matrix(observed)==S.zeros(a+1,1))==(n<k-1),
                'first actual nonzero residue has sharp depth')
    if a==1:
        # Omitting s=0 (where R is regular) loses the non-diagonal comparison.
        # A single listed pole coefficient would falsely look fibre-constant.
        require(I.subs(z,roots[0])!=0,'regular-component omission is dangerous')
        require(V*S.Matrix([0,-I.subs(z,roots[0])])!=S.zeros(2,1),
                'complete matrix detects omitted regular component')

# Genuine polynomial mate with artificial poles at several finite values.
# All principal parts are diagonal and the correction recovers exactly t.
P = s+t**2
specs = [(0,[2,-3,5]),(2,[-1,4])]
psi = sum(coef/(P-c)**j for c,coeffs in specs for j,coef in enumerate(coeffs,1))
R = t+psi
M = max(len(coeffs) for _,coeffs in specs)
equal(jac(P,R),1,'several-fibre rational mate')
equal(R-psi,t,'literal source-polynomial correction')
for c,coeffs in specs:
    local = R.subs(s,p+c-t**2)
    series = S.expand(S.series(local,p,0,1).removeO())
    for j in range(1,M+1):
        equal(series.coeff(p,-j),coeffs[j-1] if j<=len(coeffs) else 0,
              'actual principal coefficient extraction')
    for n in range(M):
        local_beta = (c+p)**(n+1)*S.diff(local,p)/S.Integer(n+1)
        residue = S.expand(S.series(local_beta,p,0,1).removeO()).coeff(p,-1)
        predicted = -sum(S.binomial(n,j-1)*c**(n+1-j)*coef
                         for j,coef in enumerate(coeffs,1) if j<=n+1)
        equal(residue,predicted,'direct local beta residue across base values')
for n in range(M):
    pulled = S.expand(alpha_source(P,n).subs(s,T-t**2)*(-2*t))
    primitive = S.integrate(pulled,t)
    equal(S.diff(primitive,t),pulled,'actual positive moments exact')

# Removing the source-submersion guard makes FD false. This P is primitive
# and has rational mate 1/s, but a multiple component in P=0 and critical
# points on s=0. All moments are nonetheless exact on its generic curve.
Pbad=s**2*t
Rbad=1/s
equal(jac(Pbad,Rbad),1,'rational mate alone does not supply submersion')
require(S.diff(Pbad,s).subs(s,0)==0 and S.diff(Pbad,t).subs(s,0)==0,
        'source critical locus rejects mutated entrance')
for n in range(5):
    pulled=S.cancel(alpha_source(Pbad,n).subs(t,T/s**2))
    equal(pulled,T**(n+1)/(S.Integer(n+1)*s**2),'mutant exact moment formula')
    equal(S.diff(-T**(n+1)/(S.Integer(n+1)*s),s),pulled,
          'mutant moments pass but no polynomial mate at critical point')

print(f'PASS: {count} exact descent, complete-divisor, pole and mutation checks')
print('Scope: these controls do not prove FD, LR, VK, or universal A1.')
print('sha256(check_descent.py):',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
