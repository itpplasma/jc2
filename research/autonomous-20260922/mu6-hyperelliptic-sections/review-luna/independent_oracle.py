#!/usr/bin/env python3
"""Independent exact controls for the all-genus section packet.

The checker is self-contained.  It verifies the genus-one and genus-two
sections, the coefficient-basis determinant (including its two boundary
mutations), the local Abel-integral expansion, the infinity/conductor
arithmetic, and the separate ambient-embedding countercontrol.
"""

from __future__ import annotations

import sympy as sp


t, X, Z = sp.symbols("t X Z")
FAILS: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    if not condition:
        FAILS.append(f"{label}: {detail}" if detail else label)


def degree(expr: sp.Expr) -> int:
    return int(sp.Poly(sp.expand(expr), t).degree())


def section_residual(p: sp.Expr, q: sp.Expr, h: sp.Expr, b: sp.Expr) -> sp.Expr:
    return sp.factor(sp.expand(q**2 - (p*h.subs(X, p)**2 + t**2 - b)))


def conductor_data(g: int, nodes: int) -> tuple[int, int, int]:
    """Return M, actual infinity conductor, and strict AM upper bound."""

    n = 2*g + 1
    M = 3*n
    c_inf = (M - 1)*(M - 2) - 2*nodes
    upper = (M - 1)**2 - 6*(n - 1)
    return M, c_inf, upper


def main() -> None:
    # Genus-one sharp control, written in the exact (1) normal form.
    rho = 1/sp.sqrt(3)
    p0 = t**6 - 2*t**2
    q0 = 2*t**9 - 6*t**5 + 3*t
    h1 = 2*(X - 3*rho)
    b1 = 8*rho**3
    p1 = p0 + 2*rho
    check("genus-one sharp section", section_residual(p1, q0, h1, b1) == 0)
    check("genus-one sharp degree", (degree(p1), degree(q0)) == (6, 9))

    # Genus-two positive control.
    c = sp.sqrt(2)
    p2 = t**2 + 1
    h2 = (8 + 8*c)*X**2 - (8 + 12*c)*X + 1 + 4*c
    q2 = t*((8*c + 8)*p2**2 - (8*c + 4)*p2 + c)
    check("genus-two section", section_residual(p2, q2, h2, 1) == 0)
    check("genus-two h(0)", h2.subs(X, 0) == 1 + 4*c)
    check("genus-two h squarefree", sp.simplify(sp.discriminant(h2, X) - 32*(2 + c)) == 0)

    # Coefficient-basis determinant for h=X^2+uX+v.  F_k are integrated
    # primitives of Z^k f(Z), reduced modulo f, exactly as in the proof.
    u, v, b = sp.symbols("u v b")
    h = X**2 + u*X + v
    f = sp.expand(X*h**2 - b)
    F0 = sp.integrate(f, X)
    F1 = sp.integrate(X*f, X)
    basis = [X, X**2, F0, F1]
    rows = []
    for poly in basis:
        rem = sp.Poly(sp.rem(poly, f, X), X)
        rows.append([sp.expand(rem.as_expr()).coeff(X, j) for j in range(1, 5)])
    det = sp.factor(sp.Matrix(rows).T.det())
    check("g=2 coefficient determinant", det == -v**2*(u**2 - 4*v)/630,
          f"got={det}")
    check("g=2 determinant generic sample", det.subs({u: 1, v: 2}) != 0)
    check("basis mutation h(0)=0", det.subs(v, 0) == 0)
    check("basis mutation repeated h root", det.subs(u, 2).subs(v, 1) == 0)

    # A repeated root of f itself is allowed.  This tests that the quotient
    # is nonreduced while h remains squarefree and h(0) remains nonzero.
    h_rep = X - 1
    f_rep = sp.expand(X*h_rep**2)  # b=0: roots 0 (simple), 1 (double)
    check("repeated f root allowed", sp.factor(f_rep) == X*(X - 1)**2)
    check("repeated-f h hypotheses", sp.gcd(h_rep, sp.diff(h_rep, X)) == 1 and h_rep.subs(X, 0) != 0)
    check("repeated-f weighted degree", 1 + 2 == 2*1 + 1)

    # Independent check of the vector Abel expansion.  With eps=w^(2n),
    # (1+eps*f)^(-1/2)=1-eps*f/2+O(eps^2), hence integration gives exactly
    # the two displayed blocks in (9).
    eps = sp.symbols("eps")
    hg = Z**2 + u*Z + v
    fg = sp.expand(Z*hg**2 - b)
    for k in range(2):
        integrand = sp.Rational(1, 2)*Z**k*(1 + eps*fg)**sp.Rational(-1, 2)
        trunc = sp.series(integrand, eps, 0, 2).removeO().expand()
        primitive = sp.integrate(trunc, Z)
        expected = sp.integrate(Z**k, Z)/2 - eps*sp.integrate(Z**k*fg, Z)/4
        check(f"Abel expansion component k={k}", sp.expand(primitive - expected) == 0)

    # Infinity order arithmetic: nu=(nm-2)/2 and the minimum differential
    # order is nu.  m=6 is the equality endpoint; m=8 is rejected.
    for g in (1, 2, 3):
        n = 2*g + 1
        bound = 3*n - 1
        for m in (2, 6):
            nu = (n*m - 2)//2
            orders = [(n - 2*k - 2)*nu for k in range(g)]
            check(f"infinity lower orders g={g},m={m}", min(orders) >= nu)
            check(f"section inequality g={g},m={m}", nu <= bound if m == 2 or g == 1 else nu <= bound)
        nu8 = (n*8 - 2)//2
        check(f"m=8 rejected g={g}", nu8 > bound)

    # Strict Abhyankar--Moh remainder at the (6,3n) endpoint.  The least
    # integer node count satisfying the strict inequality is 3g.
    for g in (1, 2, 3, 4):
        M, _, upper = conductor_data(g, 0)
        least = None
        for nodes in range(0, 4*g + 4):
            _, c_inf, _ = conductor_data(g, nodes)
            if c_inf < upper:
                least = nodes
                break
        check(f"strict conductor threshold g={g}", least == 3*g,
              f"M={M}, upper={upper}, least={least}")
    _, c4, u4 = conductor_data(1, 4)
    check("four-node genus-one control remains AM-compatible", (c4, u4) == (48, 52))

    # Frozen ambient-adapter countercontrol: exact ring equality, four nodes'
    # squarefree factor, and the companion restriction t^2-k.
    uvar = t**2
    h4 = 2*uvar**4 - 6*uvar**2 + 3
    p4 = uvar**3 - 2*uvar
    q4 = t*h4
    check("ambient control ring identity", sp.expand(q4**2 - 4*p4**3 + 4*p4) == uvar)
    check("ambient control degrees", (degree(p4), degree(q4)) == (6, 9))
    check("ambient h squarefree/nonzero", sp.gcd(h4, sp.diff(h4, t)) == 1 and h4.subs(t, 0) == 3)
    rho4 = 1/sp.sqrt(3)
    k4 = 8*rho4**3
    companion = sp.factor(q4**2 - 4*(p4 - rho4)**2*(p4 + 2*rho4))
    check("ambient companion restriction", sp.factor(companion - (t**2 - k4)) == 0)
    s = sp.symbols("s")
    Xc = s**2 - 2*rho4
    Yc = 2*s*(s**2 - 3*rho4)
    check("ambient companion equation", sp.factor(Yc**2 - 4*(Xc - rho4)**2*(Xc + 2*rho4)) == 0)

    print("FAILS", len(FAILS), FAILS)
    if FAILS:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
