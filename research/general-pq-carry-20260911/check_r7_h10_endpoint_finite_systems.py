#!/usr/bin/env python3
"""R7 H10: independent checks for the quadratic-source child obstruction.

Predictions, stated before execution:
P1. Direct critical-face monomial enumeration permits an eta^0 T^2
    Jacobian source only at n=m+1, for every tested coprime 2<=m<n.
P2. The complete substitution eta=1/tau, T=z*tau^2 has determinant 1
    in ordered coordinates (z,tau); the old linear source becomes a
    quadratic tau source, a unit after z is centered at gamma!=0.
P3. The H9 edge (3,5)->(2,3) produces pole degree 1 and a simple root
    away from z=0; its child conflicts with n=3m-1 for every m>=2.
P4. The exact (2,3) source-degree-2 control survives. Analogous (2,5)
    and (2,7) controls have source degrees 3 and 4, not 2. The H9
    n=3m-1 contact controls remain valid and do not have the parent
    vertex (3,5). No fixed sampling proves the universal theorem.
P5. The rational hidden-defect control passes both endpoint windows
    but fails polynomial descent. Triangular automorphisms are kept.

No Groebner basis, no remote access, and no repository-wide gate.
Python 3.10+, SymPy; hard 45-second limit where SIGALRM is supported.
"""
from __future__ import annotations
import math
import signal
import time
import sympy as S

COUNT = 0
START = time.monotonic()
eta, T, z, tau, x, y, gamma = S.symbols('eta T z tau x y gamma')

def check(ok: bool, label: str) -> None:
    global COUNT
    if not ok:
        raise AssertionError('FAIL: ' + label)
    COUNT += 1

def zero(expr, label: str) -> None:
    check(S.cancel(expr) == 0, label)

def jac(f, g, a, b):
    return S.diff(f, a)*S.diff(g, b)-S.diff(f, b)*S.diff(g, a)

def critical_face(h: int, a: int, b: int, degree: int):
    # Reconstruct the entire exposed face from its original exponent lattice.
    return [(k, i) for i in range(1, h+1)
            for k in range(h+1)
            if b*i-a*k == h*degree]

def lattice_oracle() -> None:
    for m in range(2, 35):
        for n in range(m+1, 90):
            if math.gcd(m, n) != 1:
                continue
            # Solve sum of the original top weights = transformed source
            # weight. Do not use the contact-divisibility conclusion.
            slope = S.Rational(m+n-1, m+n-3)
            a, b = int(slope.q), int(slope.p)
            degree = b-a
            ff = critical_face(m, a, b, degree)
            gg = critical_face(n, a, b, degree)
            hits = [(k, i, l, j) for k, i in ff for l, j in gg
                    if k+l == 1 and i+j == 3 and k*j-i*l != 0]
            check(bool(hits) == (n == m+1), f'critical source slots {(m,n)}')
            check((m+n)*degree == 3*b-a, f'critical weight {(m,n)}')
    # A separate literal SymPy derivative oracle, not just exponent arithmetic.
    for m, n in [(2,3), (2,5), (2,7), (3,4), (3,7), (3,8), (4,5), (4,11)]:
        w = S.Rational(m+n-1, m+n-3)
        a, b, degree = int(w.q), int(w.p), int(w.p-w.q)
        ff = critical_face(m,a,b,degree)
        gg = critical_face(n,a,b,degree)
        av = S.symbols(f'a0:{len(ff)}')
        bv = S.symbols(f'b0:{len(gg)}')
        f = sum(A*eta**k*T**i for A,(k,i) in zip(av,ff))
        g = sum(B*eta**k*T**i for B,(k,i) in zip(bv,gg))
        literal = S.expand(jac(f,g,eta,T)).coeff(eta,0).coeff(T,2)
        check((literal != 0) == (n == m+1), f'differentiated source {(m,n)}')
    print('PASS: critical-face lattice and direct-derivative oracles')

def substitution_oracle() -> None:
    etanew, Tnew = 1/tau, z*tau**2
    zero(jac(etanew,Tnew,z,tau)-1, 'complete child chart determinant')
    # Each old monomial individually obeys the chain rule, including negatives.
    monomials = [eta**k*T**i for k,i in [(0,-4),(1,-1),(0,2),(2,3),(5,3),(3,2)]]
    for f in monomials:
        for g in monomials:
            ff = f.subs({eta:etanew,T:Tnew}, simultaneous=True)
            gg = g.subs({eta:etanew,T:Tnew}, simultaneous=True)
            rhs = jac(f,g,eta,T).subs({eta:etanew,T:Tnew}, simultaneous=True)
            zero(jac(ff,gg,z,tau)-rhs, 'literal child chain rule')
    for k in range(5):
        for i in range(-5,2):
            if (k,i) != (0,1):
                check(2*i-k < 2, 'all lower linear-source terms stay below degree 2')
    h = z**2*(z-gamma)
    zero(h.subs(z,gamma), 'child face root')
    zero(S.diff(h,z).subs(z,gamma)-gamma**2, 'child face simple nonzero root')
    zero((eta**5*T**3-eta**3*T**2*gamma).subs(
        {eta:etanew,T:Tnew}, simultaneous=True)-tau*h, 'parent edge to child')
    old_source = (1+eta+eta**2)*T + eta*T**0 + T**-3
    transformed = S.expand(old_source.subs({eta:etanew,T:Tnew}, simultaneous=True))
    zero(transformed.coeff(tau,2)-z, 'source coefficient at child')
    zero(transformed.coeff(tau,2).subs(z,gamma)-gamma, 'child source is a unit')
    m = S.symbols('m', integer=True, positive=True)
    zero((3*m-1)-(m+1)-2*(m-1), 'family-C contradiction identity')
    print('PASS: whole-series chart, negative modes and family-C arithmetic')

def controls() -> None:
    A=eta*T
    f=A**2+T
    for n, value, p in [(3,-S.Rational(3,2),2),
                         (5,-S.Rational(15,8),3),
                         (7,-S.Rational(35,16),4)]:
        g=sum(S.binomial(S.Rational(n,2),k)*A**(n-2*k)*T**k
              for k in range((n+1)//2))
        zero(jac(f,g,eta,T)-value*T**p, f'exact simple-root source control n={n}')
    # Preserve actual full sourced controls for C's isolated (2,3) vertex.
    for m in [2,3,4]:
        d=3
        n=d*m-1
        a=n-m
        q=[S.Integer(0)]*(d+1)
        q[d]=S.Integer(1)
        for j in range(d,0,-1):
            q[j-1]=-q[j]*S.Rational(m*j-1,m*(d-j+1))
        f=eta**(d*m)*T**((d-1)*m)-eta*T
        g=sum(q[j]*eta**(n*j)*T**(1+a*j) for j in range(d+1))
        zero(jac(f,g,eta,T)+q[0]*T, f'full C contact control m={m}')
        check(q[0]!=0, f'nonzero contact source m={m}')
        check(S.degree(f,T)==2*m and S.degree(g,T)==2*n,
              f'control is W=2, not parent W=3, m={m}')
        zero(g.subs(eta,0)-q[0]*T, 'contact control does not descend at toric origin')
    f=x+y**3
    g=y+f**2
    zero(jac(f,g,x,y)-1, 'triangular automorphism retained')
    zero(jac(x**2*y*(y+1)**3,x*y*(y+1),x,y)-x**2*y*(y+1)**3,
         'Abhyankar has nonconstant source, outside lemma')
    u,t,delta,eps=S.symbols('u t delta eps')
    hidden=(u-1)**4*t/u**7
    zero(hidden.subs({u:1+delta,t:delta**-3*z}, simultaneous=True)
         -delta*z/(1+delta)**7, 'finite invisible rational defect')
    zero(hidden.subs({u:1/eps,t:eps**2*z}, simultaneous=True)
         -eps**5*(1-eps)**4*z, 'infinity invisible rational defect')
    check(S.denom(S.cancel(hidden))==u**7, 'rational defect violates descent')
    print('PASS: source-degree, contact, automorphism and descent controls')

def main() -> None:
    if hasattr(signal,'SIGALRM'):
        def timeout(signum, frame):
            raise TimeoutError('45-second checker limit')
        signal.signal(signal.SIGALRM, timeout)
        signal.alarm(45)
    lattice_oracle()
    substitution_oracle()
    controls()
    print(f'PASS: {COUNT} exact checks in {time.monotonic()-START:.3f}s; '
          'family C AUTHOR PROOF; families A and B OPEN')

if __name__=='__main__':
    main()
