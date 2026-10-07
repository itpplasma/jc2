#!/usr/bin/env python3
"""Exact, bounded regression oracles; not independent review or a JC2 proof."""
from __future__ import annotations

from functools import reduce
from hashlib import sha256
from math import gcd
from pathlib import Path
import platform

import sympy as s

X, Y, U, V, t, z = s.symbols('X Y U V t z')
checks = 0


def require(condition: bool, label: str) -> None:
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1


def zero(expr: s.Expr, label: str) -> None:
    require(s.cancel(expr) == 0, label)


def jac(f: s.Expr, g: s.Expr, x: s.Symbol = X, y: s.Symbol = Y) -> s.Expr:
    return s.expand(s.diff(f, x)*s.diff(g, y)-s.diff(f, y)*s.diff(g, x))


def wt(f: s.Expr, p: int, q: int) -> tuple[int, s.Expr]:
    poly = s.Poly(s.expand(f), X, Y)
    if poly.is_zero:
        raise ValueError('weight of zero is not used')
    w = max(p*i+q*j for (i, j), c in poly.terms())
    top = sum(c*X**i*Y**j for (i, j), c in poly.terms() if p*i+q*j == w)
    return w, s.expand(top)


def order(expr: s.Expr) -> int:
    num, den = s.fraction(s.cancel(expr))
    if num == 0:
        raise ValueError('order of zero is not used')
    return min(m[0] for m in s.Poly(num, t).monoms())-min(m[0] for m in s.Poly(den, t).monoms())


# Universal necessary intermediate: test genuine two-shear automorphisms.
for m in range(2, 5):
    for ell in range(2, 5):
        P = X+Y**m
        Q = Y+P**ell
        zero(jac(P, Q)-1, 'two-shear Keller identity')
        iy = V-U**ell
        ix = U-iy**m
        zero(ix.subs({U:P, V:Q}, simultaneous=True)-X, 'left inverse x')
        zero(iy.subs({U:P, V:Q}, simultaneous=True)-Y, 'left inverse y')
        zero(P.subs({X:ix, Y:iy}, simultaneous=True)-U, 'right inverse P')
        zero(Q.subs({X:ix, Y:iy}, simultaneous=True)-V, 'right inverse Q')
        for p in range(1, 5):
            for q in range(1, 5):
                if gcd(p, q) != 1:
                    continue
                for G in (P, Q):
                    W, top = wt(G, p, q)
                    if W > max(p, q):
                        mults = [n for f, n in s.factor_list(top)[1]]
                        require(reduce(gcd, mults) >= 2, 'weighted proper-power top')
print('PASS: genuine automorphisms, four inverse identities, weighted mate sanity controls')

# Integer-slope adapter: no missing-prime claim is made for these automorphisms.
for p in (2, 3, 4):
    B = X-2*Y**p
    P = Y+B**2
    Q = B+P**2
    kappa = jac(P, Q)
    zero(kappa+1, 'adapted two-shear Jacobian')
    for G in (P, Q):
        d = s.Poly(G, X, Y).total_degree()
        shifted = s.expand(G.subs(X, X+2*Y**p))
        require(s.Poly(shifted, X, Y).total_degree() < d, 'actual degree-decreasing shear')
        zero(shifted.subs(X, X-2*Y**p)-G, 'source shear inverse')
    # The arbitrary positive Euler weights avoid top cancellation.
    alpha, beta = s.Integer(2), s.Integer(8)
    lam = alpha+beta
    Ex = s.expand((alpha*P*s.diff(Q, Y)-beta*Q*s.diff(P, Y))/kappa)
    Ey = s.expand((-alpha*P*s.diff(Q, X)+beta*Q*s.diff(P, X))/kappa)
    zero(Ex*s.diff(P, X)+Ey*s.diff(P, Y)-alpha*P, 'Euler eigenfunction P')
    zero(Ex*s.diff(Q, X)+Ey*s.diff(Q, Y)-beta*Q, 'Euler eigenfunction Q')
    zero(s.diff(Ex, X)+s.diff(Ey, Y)-lam, 'Euler divergence')
    K0 = s.integrate(-Ey, X)
    rest = s.expand(Ex-lam*X-s.diff(K0, Y))
    require(not rest.has(X), 'polynomial Hamiltonian integrability')
    K = s.expand(K0+s.integrate(rest, Y))
    zero(s.diff(K, X)+Ey, 'Hamiltonian x derivative')
    zero(s.diff(K, Y)-Ex+lam*X, 'Hamiltonian y derivative')
    W, top = wt(K, p, 1)
    require(W == 6*p, 'Hamiltonian weighted degree')
    zero(top-((alpha*4-beta*2)/(kappa*6))*B**6, 'noncancelled Hamiltonian top')
print('PASS: arbitrary-positive-Euler adapter, polynomial Hamiltonian, integer-slope source descent')

# Independent coefficient equation for the nonintegral-weight cofactor obstruction.
for p, q in ((3, 2), (5, 2), (5, 3), (7, 4)):
    B = Y**p-X**q
    L, D = p+q, p*q
    mons = [X**i*Y**j for i in range(L//p+1) for j in range(L//q+1) if p*i+q*j == L]
    require(mons == [X*Y], 'only weight-p-plus-q monomial')
    A = s.symbols('A')
    C = (s.Rational(1, 2)-s.Rational(D, L))/2
    # X_B(T)=B_Y*T_X-B_X*T_Y = -Jac(B,T).
    equations = s.Poly(-jac(B, A*X*Y)-C*B, X, Y).coeffs()
    require(s.solve(equations, [A]) == [], 'nonintegral-binomial cofactor inconsistency')
print('PASS: exact nonintegral-binomial cofactor equations')

# Degree cost of a repeated positive-weight binomial, checked independently by expansion.
for p, q in ((2, 1), (3, 1), (3, 2), (4, 3)):
    B = Y**p-X**q
    for r in (2, 3):
        for a, b in ((0, 0), (2, 0), (1, 2)):
            top = s.expand(X**a*Y**b*B**r)
            d = s.Poly(top, X, Y).total_degree()
            W, recovered = wt(top, p, q)
            zero(recovered-top, 'binomial weighted homogeneity')
            require(W <= p*d-r*p*(p-q), 'repeated-binomial degree cost')
            # A literal Laurent chart is only a valuation control, never a Keller source.
            ell = p+q*p+2
            chart = {X:t**(-p), Y:t**(-q)+z*t**ell}
            derivative = s.diff(top, Y).subs(chart, simultaneous=True)
            require(order(derivative) > -W+q, 'repeated-root derivative cancellation')
print('PASS: repeated-binomial support cost and strict derivative-order gain')

# Complete old finite hosts transported by a genuine polynomial source shear.
for a in (1, 2, 3):
    for m in (2, 3):
        oldx = X-Y**m
        G = s.expand(oldx**a+oldx**(2*a)*Y)
        H = Y
        ys = t**(2*a)*z-t**a
        xs = t**(-1)+ys**m
        sub = {X:xs, Y:ys}
        zero(G.subs(sub, simultaneous=True)-z, 'whole-source output residue')
        source_volume = jac(xs, ys, t, z)
        zero(source_volume+t**(2*a-2), 'same source volume after shear')
        J = jac(G, H)
        zero(J-a*oldx**(a-1)*(1+2*oldx**a*Y), 'retained ramification factor')
        target_volume = jac(z, ys, t, z)
        zero(target_volume-J.subs(sub, simultaneous=True)*source_volume, 'exact chain rule')
        require(order(target_volume)+1 == a, 'actual missing index, not volume index')
        require(order(J.subs(sub, simultaneous=True)) == 1-a, 'non-Keller Jacobian valuation')
        d = s.Poly(G, X, Y).total_degree()
        require(d == 2*a*m+1 and 2*a-1 <= d-3, 'refined numerical bound survives control')
        _, top = wt(G, 1, 1)
        mults = [n for f, n in s.factor_list(top)[1]]
        require(reduce(gcd, mults) >= 2, 'proper-power ordinary top survives control')
        if a == 1:
            coeff = 1-2*oldx*Y+4*m*Y**(m+1)
            zero(coeff*s.diff(G, X)+4*Y**2*s.diff(G, Y)-1, 'global submersion Bezout identity')
            zero(J.subs(Y, 0)-1, 'entire retained line looks etale')
            zero(J.subs({X:1+(-s.Rational(1, 2))**m, Y:-s.Rational(1, 2)}), 'off-line retained critical point')
print('PASS: full-host controls, nonsingular component, retained-line test, off-line critical point')

# Explicit profiles: tests compare inequalities, not realizations of Keller maps.
M, n, d = 3, 2, 6
old_bound = M*(d-2)-min(M, (6-1)*(M-n))
new_bound = M*(d-3)-n-1
require(old_bound == 9 and new_bound == 6, 'strict fixed-frame improvement')
require(gcd(M, n) == 1 and min(M, n) >= 2, 'cofactor adapter also rejects e=1 profile')
require(1 <= 1*(5-3), 'mixed-sign numerical residual is nonempty')
print('PASS: old/new numerical separation and nonempty mixed-sign residual')

# Positive-weight rigidity cannot be transferred to a mixed-weight space.
for p, q in ((1, 1), (2, 1), (3, 2), (1, 3)):
    for k in range(8):
        i, j = 1+q*k, 1+p*k
        require(p*i-q*j == p-q, 'unbounded mixed-weight homogeneous monomials')
print('PASS: mixed-weight cofactor space has arbitrarily high ordinary-degree monomials')

# Cheap proposed-pivot calibration, not a global obstruction theorem.
G = s.expand((X-Y**2)+(X-Y**2)**2*Y)
polar = s.diff(G, Y)
quotient_remainder = s.rem(s.diff(G, X)-1, polar, X)
require(s.expand(quotient_remainder) != 0, 'full polar curve rejects retained-line-only control')
print('PASS: full-polar quotient identity distinguishes the clean-retained-line control')

deg, mu, eta, bs = s.symbols('deg mu eta bs')
zero((deg-2)*(deg-2-mu)-1-(deg-3)*(eta-1)-bs-((deg-3)*(deg-mu-eta)-bs-mu),
     'concurrent global-slack algebra, not source geometry')
print('PASS: concurrent global-slack rearrangement; geometric inputs not re-certified')
print(f'Checks: {checks}; all exact regressions passed.')
print(f'Python {platform.python_version()}; SymPy {s.__version__}')
print(f'check.py sha256={sha256(Path(__file__).read_bytes()).hexdigest()}')
print('Universal statements require result.md; author continuation, independent review pending.')
