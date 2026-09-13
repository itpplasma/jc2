#!/usr/bin/env python3
"""Exact self-audit for the completed scalar invariant and its scoped theorems.

Requires SymPy. This verifies symbolic identities and sharp controls, not
unrestricted JC2, automatic gap reduction, or independent proof review.
All computations use characteristic zero; no zero/discriminant stratum is
removed by a numerical rank or saturation argument.
"""
from __future__ import annotations

from math import gcd
from functools import reduce

import sympy as sp

x, w, eps = sp.symbols("x w eps")
delta, rho, h, j = sp.symbols("delta rho h j", positive=True, integer=True)
gamma = sp.Symbol("gamma", nonzero=True)
passed: list[str] = []


def check_zero(expression: sp.Expr, label: str, *, gamma_relation: bool = False) -> None:
    """Clear explicit nonzero denominators and optionally use gamma**3=36."""
    numerator, denominator = sp.fraction(sp.cancel(expression))
    if gamma_relation:
        modulus = sp.Poly(gamma**3 - 36, gamma)
        numerator = sp.rem(sp.Poly(sp.expand(numerator), gamma), modulus).as_expr()
        # The expressions here have only nonzero monomial gamma denominators.
        # A zero denominator modulo the relation is never accepted.
        assert sp.rem(sp.Poly(sp.expand(denominator), gamma), modulus).as_expr() != 0
    assert numerator == 0, (label, sp.factor(numerator))
    passed.append(label)


def bracket(H: sp.Expr, N: sp.Expr, Q: sp.Expr, R: sp.Expr,
            variable: sp.Symbol, weight: sp.Expr, d: sp.Expr, r: sp.Expr) -> sp.Expr:
    """Normalized bracket; weight*variable*d/dvariable is x*d/dx."""
    def euler(f: sp.Expr) -> sp.Expr:
        return weight * variable * sp.diff(f, variable)
    return ((euler(N) + (r - 2*d)*N) * sp.diff(Q, w)
            - sp.diff(N, w) * (euler(Q) + (2*r - 3*d)*Q)
            - 2*((euler(H) - d*H)*sp.diff(R, w)
                 - sp.diff(H, w)*(euler(R) + (3*r - 4*d)*R)))


def exact_transport() -> None:
    H, N, F, C = [sp.Function(name)(x, w) for name in ("H", "N", "F", "C")]
    Q = (N**2-C)/H
    R = (F+N*Q/3)/(2*H)
    transport = ((delta-x*sp.diff(H, x)/H)*sp.diff(F, w)
                 + (x*sp.diff(F, x)+(3*rho-5*delta)*F)*sp.diff(H, w)/H)
    error = ((-10*delta+6*rho)*C*H*sp.diff(N, w)
             + (5*delta-3*rho)*H*N*sp.diff(C, w)
             + 2*x*C*sp.diff(H, w)*sp.diff(N, x)
             - 2*x*C*sp.diff(H, x)*sp.diff(N, w)
             - 3*x*H*sp.diff(C, w)*sp.diff(N, x)
             + 3*x*H*sp.diff(C, x)*sp.diff(N, w)
             + x*N*sp.diff(C, w)*sp.diff(H, x)
             - x*N*sp.diff(C, x)*sp.diff(H, w))/(3*H**2)
    check_zero(bracket(H, N, Q, R, x, 1, delta, rho)-transport-error,
               "full free-function transport identity")

    c = sp.Symbol("c")
    change = -c*x**j/2
    shift = bracket(H, 0, 0, change, x, 1, delta, rho)
    predicted = -c*(j+3*rho-4*delta)*x**j*sp.diff(H, w)
    check_zero(shift-predicted, "exact constant-remainder resonance shift")
    check_zero(predicted.subs(j, 4*delta-3*rho), "exceptional shift preserves full bracket")


def forced_row() -> None:
    G, n = [sp.Function(name)(w) for name in ("G", "n")]
    r = n**3/(6*G**2)
    leading_error = (((-10*delta+9*rho)*G*r*sp.diff(n, w)
                      + (5*delta-3*rho)*G*n*sp.diff(r, w)
                      - rho*n*r*sp.diff(G, w))/(3*G**2))
    completion = sp.Rational(5, 72)*n**4/G**3
    transported = (delta*sp.diff(completion, w)
                   + (4*rho-5*delta)*sp.diff(G, w)*completion/G)
    check_zero(leading_error-transported, "all-jet forced-row completion 5/72")


def syzygy_and_congruence() -> None:
    D, T, S, A, L, b, M, J, Cbar = sp.symbols("D T S A L b M J Cbar", nonzero=True)
    G, n = D*T**3, gamma**2*D*T**2*S/6
    q, r = gamma*D*T*S**2, D*S**3
    a, u, v = T*A, 3*S*A/gamma+T*L, gamma**2*S*L/3
    m = T*L-3*S*A/gamma
    xi = S**3*A-gamma*T*S**2*L+2*T**2*b
    check_zero(2*n*u-a*q-G*v, "complete first-square syzygy", gamma_relation=True)
    check_zero(2*(G*b+a*r)-(n*v+u*q)/3-D*T*xi,
               "first invariant equals DT Xi", gamma_relation=True)
    check_zero(r-u**2+a*v-(D*S**3-m**2),
               "second square retains all free parameters", gamma_relation=True)
    substitutions = {A: T**2*b/S**3-gamma*M/(2*S),
                     L: 3*T*b/(gamma*S**2)-M/(2*T)}
    check_zero(xi.subs(substitutions), "full Xi-zero parameterization", gamma_relation=True)
    check_zero(m.subs(substitutions)-M, "M recovered without a fixed ansatz", gamma_relation=True)
    check_zero((2*a*b-u*v/3).subs(substitutions)+gamma**2*S*M**2/(9*T),
               "quadratic tangent terms cancel", gamma_relation=True)
    check_zero(n**4/G**3-gamma**2*D*S**4/T,
               "saturated quartic term", gamma_relation=True)
    completed = D*J-gamma**2*S*M**2/(9*T)+sp.Rational(5, 72)*gamma**2*D*S**4/T
    completed = completed.subs(M**2, D*S**3-D*T*Cbar)
    target = D*(J+gamma**2*S*Cbar/9)-gamma**2*D*S**4/(24*T)
    check_zero(completed-target, "produced completed-invariant factor congruence", gamma_relation=True)


def arbitrary_second_row() -> None:
    G, n, a, u, a2, u2, b2 = [sp.Function(name)(w)
                               for name in ("G", "n", "a", "u", "a2", "u2", "b2")]
    q, r = n**2/G, n**3/(6*G**2)
    v = (2*n*u-a*q)/G
    b = n**2*(3*G*u-2*a*n)/(6*G**3)
    c2 = r-u**2+a*v
    v2 = (2*n*u2-a2*q-c2)/G
    Hx, Nx = G+eps*a+eps**2*a2, n+eps*u+eps**2*u2
    Qx, Rx = q+eps*v+eps**2*v2, r+eps*b+eps**2*b2
    check_zero(2*(G*b+a*r)-(n*v+u*q)/3, "general first invariant normalization")
    square = sp.expand(Nx**2-Hx*Qx-eps**2*Rx)
    for degree in range(3):
        check_zero(square.coeff(eps, degree), f"full second-jet square coefficient {degree}")
    second = sp.expand(bracket(Hx, Nx, Qx, Rx, eps, h, delta, 2*h)).coeff(eps, 2)
    phi = (2*(G*b2+a*b+a2*r)-(n*v2+u*v+u2*q)/3
           + sp.Rational(5, 72)*n**4/G**3)
    target = delta*sp.diff(phi, w)+(8*h-5*delta)*sp.diff(G, w)*phi/G
    check_zero(second-target, "second bracket with arbitrary second corrections and moving R")


def arithmetic_checks() -> tuple[int, int]:
    multiplicities = 0
    for e in range(1, 9):
        for d in range(0, 25):
            if d < e:
                assert all(d-e != a*(d+3*e) for a in range(-6, 7))
                multiplicities += 1
            if d >= 2*e:
                assert 0 < d-e < d+3*e
                assert all(d-e != a*(d+3*e) for a in range(-6, 7))
                multiplicities += 1
    degrees = 0
    for dt in range(1, 10):
        for ds in range(dt):
            for dd in range(dt+1, 15):
                g, er, mn, jq = dd+3*dt, dd+3*ds, dd+2*dt+ds, dd+dt+2*ds
                assert 4*er > g and 4*mn > 3*g and 2*jq > g
                degrees += 1
    passed.append("prime-multiplicity and strict degree-cut arithmetic")
    return multiplicities, degrees


def sharp_controls() -> None:
    # A proper-power leading polynomial really has a nonzero homogeneous
    # completed-invariant solution. It must not be called primitive.
    T = w**2+1
    H = T**5+gamma*T**2*eps/2
    N = gamma**2*T**4/6+2*T*eps
    Q = gamma*T**3+gamma**2*eps/6
    R = T**2
    check_zero(N**2-H*Q-eps**2*R, "proper-power control: exact full square", gamma_relation=True)
    check_zero(bracket(H, N, Q, R, eps, 3, 5, 6),
               "proper-power control: full bracket zero", gamma_relation=True)
    phi = -gamma**2*T/24
    check_zero(5*sp.diff(phi, w)+(24-25)*sp.diff(T**5, w)*phi/T**5,
               "proper-power control survives the homogeneous ODE", gamma_relation=True)

    # Primitive example from the max common-factor family. It satisfies the
    # full square and first bracket; it does not satisfy the second bracket.
    # The theorem excludes *all* permitted second corrections, not just zero.
    T, S, E = w*(w-1), w+1, w+2
    D = T**2*S*E**2
    G, n, q, r = D*T**3, gamma**2*D*T**2*S/6, gamma*D*T*S**2, D*S**3
    H = G+gamma*T**2*S*E*eps/2
    N = n+2*T*S**2*E*eps
    Q = q+gamma**2*S**3*E*eps/6
    R = r
    multiplicities = [power for _, power in sp.sqf_list(G, w)[1]]
    assert reduce(gcd, multiplicities) == 1
    g = sp.degree(G, w)
    assert all(sp.degree(f, w) < g for f in (n, q, r))
    check_zero(N**2-H*Q-eps**2*R, "primitive sample: complete square", gamma_relation=True)
    B = sp.Poly(sp.expand(bracket(H, N, Q, R, eps, 1, 2, 2)), eps)
    check_zero(B.nth(0), "primitive sample: leading bracket", gamma_relation=True)
    check_zero(B.nth(1), "primitive sample: first bracket", gamma_relation=True)
    numerator = sp.fraction(sp.cancel(B.nth(2)))[0]
    remainder = sp.rem(sp.Poly(sp.expand(numerator), gamma), sp.Poly(gamma**3-36, gamma)).as_expr()
    assert remainder != 0
    passed.append("primitive sample has a genuine second-row obstruction")


def order_one_scalar_obstruction() -> None:
    """Check the universal primitive 2:3 order-one obstruction identities."""
    Df = sp.Function("D")(w)
    Tf = sp.Function("T")(w)
    Sf = sp.Function("S")(w)
    alpha = sp.Function("alpha")(w)
    lam = sp.Function("lambda")(w)
    R1 = sp.Function("R1")(w)
    G = Df*Tf**3
    r = Df*Sf**3
    q = gamma*Df*Tf*Sf**2
    n = gamma**2*Df*Tf**2*Sf/6
    H1 = Tf*alpha
    N1 = 3*Sf*alpha/gamma + Tf*lam
    Q1 = gamma**2*Sf*lam/3
    check_zero(n*q - 6*G*r,
               "order-one obstruction: leading invariant", gamma_relation=True)
    check_zero(2*n*N1 - H1*q - G*Q1,
               "order-one obstruction: complete square syzygy",
               gamma_relation=True)
    F1 = 2*G*R1 + 2*H1*r - (n*Q1 + N1*q)/3
    Xi = Sf**3*alpha - gamma*Tf*Sf**2*lam + 2*Tf**2*R1
    check_zero(F1 - Df*Tf*Xi,
               "order-one obstruction: DT divisibility", gamma_relation=True)
    J1 = (bracket(G + eps*H1, n + eps*N1, q + eps*Q1,
                  r + eps*R1, eps, 1, 2, 3)
          .expand().coeff(eps, 1))
    check_zero(J1 - 2*sp.diff(F1, w),
               "order-one obstruction: bracket is 2F1-prime",
               gamma_relation=True)
    passed.append("primitive 2:3 order-one scalar obstruction identities")


def main() -> None:
    exact_transport()
    forced_row()
    syzygy_and_congruence()
    arbitrary_second_row()
    counts = arithmetic_checks()
    sharp_controls()
    order_one_scalar_obstruction()
    for label in passed:
        print(f"PASS: {label}")
    print(f"Symbolic/control checks: {len(passed)}")
    print(f"Finite arithmetic checks: {counts[0]} multiplicity cases; {counts[1]} degree cases")
    print("AUTHOR-PROOF SELF-AUDIT ONLY; unrestricted JC2 and automatic gap reduction remain OPEN")


if __name__ == "__main__":
    main()
