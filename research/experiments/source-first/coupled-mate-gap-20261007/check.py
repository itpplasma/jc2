#!/usr/bin/env python3
"""Exact regression controls, not independent review or an all-degree search."""
from __future__ import annotations

import hashlib
from pathlib import Path
import platform

import sympy as s

x, y, t, z, u, v = s.symbols("x y t z u v")


def zero(expr: s.Expr) -> None:
    assert s.cancel(expr) == 0, expr


def jac(f: s.Expr, g: s.Expr, a=x, b=y) -> s.Expr:
    return s.expand(s.diff(f, a) * s.diff(g, b) - s.diff(f, b) * s.diff(g, a))


def order(expr: s.Expr) -> int:
    num, den = s.fraction(s.cancel(expr))
    assert num != 0
    pn, pd = s.Poly(num, t), s.Poly(den, t)
    return min(m[0] for m, _ in pn.terms()) - min(m[0] for m, _ in pd.terms())


def leading(f: s.Expr) -> s.Expr:
    p = s.Poly(s.expand(f), x, y)
    d = p.total_degree()
    return s.Add(*(c * x**i * y**j for (i, j), c in p.terms() if i + j == d))


def local_controls() -> None:
    for e in (1, 2, 3, 5):
        for r in (2, 3, 5):
            X, Y = 1/t, t**(-r) + t**(e+1)*z
            P, Q = t**e + z, z
            dp = lambda f: s.diff(f, t) / (e*t**(e-1))
            dq = lambda f: s.diff(f, z) - dp(f)
            for f, a, b in ((P, 1, 0), (Q, 0, 1)):
                zero(dp(f)-a)
                zero(dq(f)-b)
            for f in (t, z, X, Y):
                zero(dp(dq(f))-dq(dp(f)))
            B = s.Matrix([[dp(X), dq(X)], [dp(Y), dq(Y)]])
            zero(B.det() + s.Rational(1, e))
            zero(jac(X, Y, t, z) + t**(e-1))
            assert [[order(B[i, j]) for j in range(2)] for i in range(2)] == [
                [-e-1, -e-1], [-r-e, -r-e]]
            zero(B[0, 0]*B[1, 1]-B[0, 1]*B[1, 0]+s.Rational(1, e))
            sub = {t: 1/x, z: x**(e+1)*(y-x**r)}
            assert sum(s.cancel(a.subs(sub, simultaneous=True)).is_polynomial(x, y)
                       for a in B) == 3
            assert not s.cancel(P.subs(sub, simultaneous=True)).is_polynomial(x, y)
    print("PASS: local coupled determinant/commutator controls; exactly one nonpolynomial entry")


def automorphism_controls() -> None:
    for m in range(2, 6):
        for k in range(2, 5):
            P, Q = x+y**m, y+(x+y**m)**k
            zero(jac(P, Q)-1)
            yi = v-u**k
            xi = u-yi**m
            yy = s.expand(yi.subs({u: P, v: Q}, simultaneous=True))
            zero(yy-y)
            zero(P-yy**m-x)
            pp = s.expand(xi+yi**m)
            zero(pp-u)
            zero(yi+pp**k-v)
            zero(leading(P)-y**m)
            zero(leading(Q)-y**(m*k))
            # A degree-lowering mate subtraction is valid in this positive control.
            zero(Q-P**k-y)
    print("PASS: two-shear automorphisms, four inverse identities and mate subtraction")


def sharp_non_keller_hosts() -> None:
    for a in range(1, 6):
        G = x**a+x**(2*a)*y
        chart = {x: 1/t, y: t**(2*a)*z-t**a}
        zero(G.subs(chart, simultaneous=True)-z)
        zero(jac(chart[x], chart[y], t, z)+t**(2*a-2))
        J = jac(G, y)
        zero(J-a*x**(a-1)*(1+2*x**a*y))
        assert not J.is_constant()
        assert order(s.diff(G, y).subs(chart, simultaneous=True)) == -2*a
        assert s.Poly(G, x, y).total_degree()-2 == 2*a-1
        assert order(chart[y]) == a
        assert order(J.subs(chart, simultaneous=True)) == 1-a
        assert a == (2*a-1)+(1-a)
        zero(leading(G)-x**(2*a)*y)
    # G=x+x^2 y is nonsingular, but still has no polynomial Keller mate.
    zero((1-2*x*y)*(1+2*x*y)+4*y**2*x**2-1)
    print("PASS: sharp whole-plane non-Keller hosts and their retained-Jacobian defect")


def bounded_mate_oracle() -> None:
    # Independent coefficient-equation check of one negative control; bounded only.
    G = x+x**2*y
    monomials = [x**i*y**j for i in range(7) for j in range(7-i)]
    c = s.symbols(f"c0:{len(monomials)}")
    H = sum(ci*mi for ci, mi in zip(c, monomials))
    equations = s.Poly(jac(G, H)-1, x, y).coeffs()
    A, b = s.linear_eq_to_matrix(equations, c)
    assert A.row_join(b).rank() > A.rank()
    zero(jac(x+y**3, y)-1)
    print("PASS: exact coefficient oracle rejects a mate of degree <=6; positive control passes")


def support_bound_oracle() -> None:
    for M in range(1, 7):
        for n in range(-3, M):
            for d in range(2, 10):
                for r in range(2, d+1):
                    weights = [M*(d-j)+n*(j-1) for j in range(r, d+1)]
                    weights += [M*i+n*(j-1) for i in range(d)
                                for j in range(1, d-i)]
                    gain = min(M, (r-1)*(M-n))
                    assert max(weights)-M == M*(d-2)-gain
                    assert gain >= 1
    print("PASS: multiplicity-sensitive support bound; strict gain is always positive")


if __name__ == "__main__":
    print(f"Python {platform.python_version()}; SymPy {s.__version__}")
    print("check.py sha256="+hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    local_controls()
    automorphism_controls()
    sharp_non_keller_hosts()
    bounded_mate_oracle()
    support_bound_oracle()
    print("All exact regression controls passed. Universal proof is in result.md; review remains pending.")
