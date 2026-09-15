#!/usr/bin/env python3
"""Exact audits for the R8-5 note. No Groebner basis and no finite-to-uniform inference."""
from __future__ import annotations
import math
import time
from fractions import Fraction
import sympy as S

START = time.monotonic()
CHECKS = 0
x, y, u, t, d, z, e = S.symbols('x y u t delta z epsilon')


def require(condition: bool, message: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1
    if time.monotonic() - START > 50:
        raise RuntimeError('Checker exceeded its 50-second internal budget')


def equal(a, b, message: str) -> None:
    require(S.cancel(S.expand(a - b)) == 0, message)


def jac(f, g, a=x, b=y):
    return S.diff(f, a)*S.diff(g, b) - S.diff(f, b)*S.diff(g, a)


def ceil(q: Fraction) -> int:
    return -((-q.numerator) // q.denominator)


def min_a(j: int, rho: int, h: int) -> int:
    a = max(0, ceil(Fraction(j, rho)))
    while (rho*a-j) % h:
        a += 1
    return a


def row_dimension(j: int, rho: int, h: int, slopes, infinity) -> int:
    cap = math.floor(infinity*j)
    if cap < 0:
        return 0
    a = min_a(j, rho, h)
    return max(0, 1 + (cap-a)//h - sum(ceil(s*j) for s in slopes))


# Independent oracle: derivative-constraint matrices in the actual monomial basis.
# This does not assume the factorization or dimension formula being checked.
for rho, h in [(2, 1), (4, 1), (5, 2), (7, 3)]:
    for j in range(-3, 9):
        slopes = [Fraction(1, 3), Fraction(1, 2)]
        infinity = Fraction(3, 1)
        cap = math.floor(infinity*j)
        powers = [a for a in range(max(0, cap+1))
                  if rho*a >= j and (rho*a-j) % h == 0]
        conditions = []
        for alpha, slope in zip([S.Integer(1), S.Integer(2)], slopes):
            for order in range(max(0, ceil(slope*j))):
                conditions.append([S.diff(u**a, u, order).subs(u, alpha)
                                   for a in powers])
        rank = S.Matrix(conditions).rank() if conditions and powers else 0
        oracle = len(powers) - rank
        require(oracle == row_dimension(j, rho, h, slopes, infinity),
                f'Row dimension rho={rho}, h={h}, j={j}')
        for a in powers:
            b = (rho*a-j)//h
            require(b >= 0, 'Descent exponent is nonnegative')
            equal((x**a*y**b).subs({x:u*t**rho, y:t**(-h)}, simultaneous=True),
                  u**a*t**j, 'Descent from source monomial')


# Chain-rule identities: all Jacobians are differentiated from P,Q definitions.
P, Q = x*x + x*y + y**3, x**3 + 2*y + x*y*y
R = jac(P, Q)
for rho, h, a, b, A, B in [(2, 1, 1, 3, 6, 9),
                           (4, 1, 1, 2, 3, 5),
                           (5, 2, 2, 3, 4, 7)]:
    p = rho-h-1
    F = P.subs({x:u*t**rho, y:t**(-h)}, simultaneous=True)
    G = Q.subs({x:u*t**rho, y:t**(-h)}, simultaneous=True)
    Rh = R.subs({x:u*t**rho, y:t**(-h)}, simultaneous=True)
    equal(jac(F, G, u, t), -h*t**p*Rh, 'Chart Jacobian from definitions')
    sub = {u:1+d**a, t:d**(-b)*z}
    f = d**A*F.subs(sub, simultaneous=True)
    g = d**B*G.subs(sub, simultaneous=True)
    omega = d*jac(f, g, d, z)-A*f*S.diff(g,z)+B*S.diff(f,z)*g
    equal(omega, -h*a*d**(A+B+a-b*(p+1))*z**p
          *Rh.subs(sub, simultaneous=True), 'Finite endpoint chain rule')
    sub = {u:e**(-a), t:e**b*z}
    f = e**A*F.subs(sub, simultaneous=True)
    g = e**B*G.subs(sub, simultaneous=True)
    omega = e*jac(f,g,e,z)-A*f*S.diff(g,z)+B*S.diff(f,z)*g
    equal(omega, h*a*e**(A+B+b*(p+1)-a)*z**p
          *Rh.subs(sub, simultaneous=True), 'Infinity endpoint chain rule')


# The sharp boundary control is an actual descended nonconstant residual.
rho, h, L = 4, 1, 4
RL = x*(x*y**4-1)**2
Rh = S.expand(RL.subs({x:u*t**rho, y:t**(-h)}, simultaneous=True))
equal(Rh, u*(u-1)**2*t**L, 'Sharp residual descent')
# sigma=1/2, Sigma=1/4+1/2=3/4; both windows hold exactly at equality.
equal(Rh.subs({u:1+d*d, t:d**(-1)*z}, simultaneous=True),
      (1+d*d)*z**4, 'Boundary finite window')
equal(Rh.subs({u:e**(-4), t:e**3*z}, simultaneous=True),
      (1-e**4)**2*z**4, 'Boundary infinity window')
Q_control = S.integrate(1+RL, y)
equal(jac(x,Q_control), 1+RL, 'A nonconstant Jacobian realizes boundary control')
require(row_dimension(4,4,1,[Fraction(1,2)],Fraction(3,4)) == 1,
        'Equality admits a row')
require(row_dimension(4,4,1,[Fraction(1,2)],Fraction(2,3)) == 0,
        'Strict inequality rejects that row')

# H5 thresholds are checked symbolically, not for a finite set of m,n.
m, n = S.symbols('m n', integer=True, positive=True)
equal(3*m+3*n+1-3*(0+1), 3*(m+n)-2, 'H5 finite threshold')
equal(6*m+6*n+2*(0+1)-1, 6*(m+n)+1, 'H5 infinity threshold')
for j in range(1, 40):
    require(row_dimension(j,2,1,[Fraction(3)],Fraction(2)) == 0,
            'H5 row audit (not a proof by cases)')

# Named hostile families whose formulas are explicit in AGENTS.md.
Pauto = x+y**4
Qauto = y+Pauto**3
equal(jac(Pauto,Qauto), 1, 'Triangular automorphism must survive')
base = x+y*y
equal(jac(base**2,base**3), 0, 'Composition has zero, not nonzero, source')
C = x*x*y*(y+1)**3
D = x*y*(y+1)
equal(jac(C,D), C, 'Abhyankar Jacobian is C, not constant')
require(S.Poly(C,x,y).total_degree() > 0, 'Abhyankar nonconstant residual')

print(f'PASS: {CHECKS} exact audits; {time.monotonic()-START:.3f} s; no Groebner basis.')
print('SCOPE: proofs are in the note; audits do not prove universal H9 collapse.')
