#!/usr/bin/env python3
"""Exact discriminators for the logarithmic-Jacobian root trace theorem.

Predictions fixed before execution:
1. Full primitive reconstruction gives (3/8)*x^(3rho) times the complete
   normalized bracket, with every free first derivative retained.
2. A=x+w^2/x^2, B=w/x has J=1/x and a double specialization root; its
   exact moving-root period obeys the identity and has no logarithm.
3. A=w^2-1+x, B=w has J=1 and two distinct specialization roots. Its
   exact period is valid; replacing J=1 by 1/x would force a nonzero
   residue and hence cannot be hidden in a Laurent-series derivative.

These checks have behavioral oracles (actual Jacobians and actual root
periods). They do not prove the universal theorem or unrestricted JC2.
"""
from __future__ import annotations

import sympy as sp

checks: list[str] = []


def zero(expr: sp.Expr, name: str) -> None:
    reduced = sp.cancel(expr)
    assert reduced == 0, (name, reduced)
    checks.append(name)


def reconstruction() -> None:
    H, N, Q, s, delta, rho = sp.symbols("H N Q s delta rho")
    HX, NX, QX, HW, NW, QW = sp.symbols("HX NX QX HW NW QW")

    def X(expr: sp.Expr) -> sp.Expr:
        return (sp.diff(expr, H)*HX + sp.diff(expr, N)*NX
                + sp.diff(expr, Q)*QX + sp.diff(expr, s)*rho*s)

    def W(expr: sp.Expr) -> sp.Expr:
        return (sp.diff(expr, H)*HW + sp.diff(expr, N)*NW
                + sp.diff(expr, Q)*QW)

    R = (N**2-H*Q)/s
    A0 = H**2+s*N
    B0 = H**3+sp.Rational(3,2)*s*H*N+sp.Rational(3,8)*s**2*Q
    weighted = (X(A0)-2*delta*A0)*W(B0)-W(A0)*(X(B0)-3*delta*B0)
    bracket = ((NX+(rho-2*delta)*N)*QW
               -NW*(QX+(2*rho-3*delta)*Q)
               -2*((HX-delta*H)*W(R)
                   -HW*(X(R)+(3*rho-4*delta)*R)))
    zero(weighted-sp.Rational(3,8)*s**3*bracket,
         "complete free-jet weighted 2:3 reconstruction")


def controls() -> None:
    x, w, t = sp.symbols("x w t", nonzero=True)

    def jac(A: sp.Expr, B: sp.Expr) -> sp.Expr:
        return sp.diff(A,x)*sp.diff(B,w)-sp.diff(A,w)*sp.diff(B,x)

    A = x+w**2/x**2
    B = w/x
    zero(jac(A,B)-1/x, "genuine 1/x single-cluster Jacobian")
    zero(sp.cancel(x**2*A)-(w**2+x**3),
         "integral normalization has repeated specialization root")
    F = sp.integrate(B*sp.diff(A,w),w)
    a, b = -sp.I*t**3, sp.I*t**3
    zero(A.subs({x:t**2,w:a}), "first exact moving root")
    zero(A.subs({x:t**2,w:b}), "second exact moving root")
    period = F.subs({x:t**2,w:b})-F.subs({x:t**2,w:a})
    zero(sp.diff(period,t)+(b-a)*2*t/t**2,
         "exact ramified period obeys logarithmic transport")
    zero(period+sp.Rational(4,3)*sp.I*t**3,
         "single-cluster period is Laurent-Puiseux without logarithm")

    A = w**2-1+x
    B = w
    zero(jac(A,B)-1, "genuine regular-Jacobian two-cluster control")
    F = sp.integrate(B*sp.diff(A,w),w)
    a, b = -t, t
    zero(A.subs({x:1-t**2,w:a}), "first root of two-cluster control")
    zero(A.subs({x:1-t**2,w:b}), "second root of two-cluster control")
    period = F.subs(w,b)-F.subs(w,a)
    zero(sp.diff(period,t)+(b-a)*(-2*t),
         "regular-Jacobian two-cluster period has exact transport")
    separation = 2*sp.sqrt(1-x)
    zero(sp.residue(separation,x,0),
         "regular Jacobian imposes no cluster residue contradiction")
    zero(sp.residue(separation/x,x,0)-2,
         "logarithmic Jacobian separates the two-cluster control")


def hypothesis_controls() -> None:
    x, w, y, c = sp.symbols("x w y c", nonzero=True)

    def jac(A: sp.Expr, B: sp.Expr, v: sp.Symbol) -> sp.Expr:
        return sp.diff(A,x)*sp.diff(B,v)-sp.diff(A,v)*sp.diff(B,x)

    A, B = x*(w**2-1), w/(x*(w**2-1))
    zero(jac(A,B,w)-1/x, "rational companion violates the cluster conclusion")
    integrand = B*sp.diff(A,w)
    zero(sp.residue(integrand,w,1)-1,
         "rational companion requires a logarithm at the first root")
    zero(sp.residue(integrand,w,-1)+1,
         "rational companion requires a logarithm at the second root")
    A, B = (w**2-1)/x**2, w/x
    zero(jac(A,B,w)-2/x**4, "higher Jacobian pole permits two clusters")

    P, Q = x*y**2+c*y, -1/y
    zero(jac(P,Q,y)-1, "rational original-source companion has unit Jacobian")
    zero(sp.expand(x*P.subs(y,w/x)-w*(w+c)),
         "rational source control has distinct hatted roots")
    zero(sp.residue(P*sp.diff(Q,y),y,0)-c,
         "rational source primitive has a nonzero logarithmic residue")

    # Reconstruct Psi by its defining polynomial integrals on genuine
    # automorphisms; check both partial derivatives independently.
    u, v = sp.symbols("u v")
    for n, k in ((2,1),(3,2),(4,2)):
        P = x+y**n
        Q = y+P**k
        integrand_y = (P*sp.diff(Q,y)).subs(y,v)
        integrand_x = (P.subs(y,0)*sp.diff(Q,x).subs(y,0)).subs(x,u)
        Psi = sp.integrate(integrand_y,(v,0,y))+sp.integrate(integrand_x,(u,0,x))
        zero(jac(P,Q,y)-1, f"actual polynomial Keller control n={n}, k={k}")
        zero(sp.diff(Psi,y)-P*sp.diff(Q,y),
             f"polynomial primitive y derivative n={n}, k={k}")
        zero(sp.diff(Psi,x)-P*sp.diff(Q,x)-y,
             f"polynomial primitive x derivative n={n}, k={k}")
        hatted = sp.expand(x**n*P.subs(y,w/x))
        zero(hatted.subs(x,0)-w**n,
             f"actual zero endpoint remains one root n={n}, k={k}")


def main() -> None:
    reconstruction()
    controls()
    hypothesis_controls()
    for name in checks:
        print("PASS:",name)
    print(f"Exact identity and control checks: {len(checks)}")
    print("Self-audit only; the written trace/Hensel proof carries the theorem.")


if __name__ == "__main__":
    main()
