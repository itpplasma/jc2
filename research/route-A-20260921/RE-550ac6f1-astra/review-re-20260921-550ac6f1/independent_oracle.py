#!/usr/bin/env python3
"""Independent oracle for the retained-extension Route-A control.

This uses Newton power sums plus a Bezout inverse modulo the generic
polynomial, rather than the author's complete multiplication matrices.  It
checks the chart/normalization identities, the all-a differential trace, and
the retained critical coframe defect.  It is not a Keller-source proof.
"""
from __future__ import annotations

import json
import platform

import sympy as sp


U, V, X, x, y, t, v = sp.symbols("U V X x y t v")


def check(ok: bool, label: str, labels: list[str]) -> None:
    if not ok:
        raise AssertionError(label)
    labels.append(label)


def newton_sums(a: int, upto: int) -> tuple[sp.Poly, list[sp.Expr]]:
    """Power sums for the monic generic equation, through ``upto``."""
    n = a + 1
    K = sp.QQ.frac_field(U, V)
    f = sp.Poly(X**n + X / U - V / U, X, domain=K)
    coeff = [sp.S.Zero] * (n + 1)
    coeff[n - 1] = 1 / U
    coeff[n] = -V / U
    sums: list[sp.Expr] = [sp.Integer(n)]
    for k in range(1, upto + 1):
        if k <= n:
            rhs = sum(coeff[j] * sums[k - j] for j in range(1, k))
            rhs += k * coeff[k]
        else:
            rhs = sum(coeff[j] * sums[k - j] for j in range(1, n + 1))
        sums.append(sp.cancel(-rhs))
    return f, sums


def trace_over_roots(a: int, power: int, f: sp.Poly,
                     sums: list[sp.Expr]) -> sp.Expr:
    """Trace X^power/F'(X) using a Bezout inverse and Newton sums."""
    K = f.domain
    fp_monic = sp.Poly(sp.diff(f.as_expr(), X), X, domain=K)
    inv = sp.invert(fp_monic, f)
    # The displayed field equation is F=U*f, hence F'=U*f'.
    residue = sp.Poly(X**power, X, domain=K).mul(inv).mul_ground(1 / U).rem(f)
    value = sp.S.Zero
    for (degree,), coefficient in residue.terms():
        value += coefficient * sums[degree]
    return sp.cancel(value)


def audit_index(a: int, labels: list[str]) -> None:
    f, sums = newton_sums(a, 2 * a + 1)
    s_low = trace_over_roots(a, a - 1, f, sums)
    s_mid = trace_over_roots(a, a, f, sums)
    s_high = trace_over_roots(a, 2 * a, f, sums)
    check(s_low == 0, f"S[a-1]=0 at a={a}", labels)
    check(s_mid == 1 / U, f"S[a]=1/U at a={a}", labels)
    check(s_high == -1 / U**2, f"S[2a]=-1/U^2 at a={a}", labels)
    check(sums[a] == -a / U, f"Tr(x^a)=-a/U at a={a}", labels)

    # lambda=-U X^(a-1)dX, with dX=(dV-X^(a+1)dU)/F'.
    dU_coeff = sp.cancel(U * s_high)
    dV_coeff = sp.cancel(-U * s_low)
    check(dU_coeff == -1 / U and dV_coeff == 0,
          f"trace(lambda) at a={a}", labels)
    check(sp.diff(dV_coeff, U) - sp.diff(dU_coeff, V) == 0,
          f"trace(lambda) closed at a={a}", labels)
    check(sp.residue(dU_coeff, U, 0) == -1,
          f"nonzero logarithmic residue at a={a}", labels)


def audit_geometry(a: int, labels: list[str]) -> None:
    P = y
    Q = x**(a + 1) * y + x
    jac = sp.expand(sp.diff(P, x) * sp.diff(Q, y)
                    - sp.diff(P, y) * sp.diff(Q, x))
    fp = 1 + (a + 1) * x**a * y
    check(jac == -fp, f"Jacobian sign at a={a}", labels)
    check(sp.expand(Q.subs(y, 0) - x) == 0,
          f"retained sheet at a={a}", labels)

    # The two normalization charts and the overlap.
    chart = {x: 1 / t, y: -t**a + t**(a + 1) * v}
    check(sp.expand(P.subs(chart) - t**a * (-1 + t * v)) == 0,
          f"normalization U chart at a={a}", labels)
    check(sp.expand(Q.subs(chart) - v) == 0,
          f"normalization V chart at a={a}", labels)
    check(sp.factor(t**a * (-1 + t * v)).subs(t, 0) == 0,
          f"missing divisor maps to U=0 at a={a}", labels)

    # At U=0 the projective fibre factors as S^a(T-VS): one retained
    # factor and one missing point, with the latter index a.
    T, S = sp.symbols("T S")
    fibre = sp.expand(T * S**a - V * S**(a + 1))
    check(sp.expand(fibre - S**a * (T - V * S)) == 0,
          f"retained/missing fibre factors at a={a}", labels)

    # lambda=-x^(a-1)y dx and omega=d lambda on both source charts.
    dxdt = sp.diff(1 / t, t)
    ychart = chart[y]
    lambda_coeff = sp.cancel(-t**(-(a - 1)) * ychart * dxdt)
    omega_coeff = sp.cancel(dxdt * sp.diff(ychart, v)
                            * t**(-(a - 1)))
    check(sp.simplify(lambda_coeff - (-1 / t + v)) == 0,
          f"primitive chart at a={a}", labels)
    check(omega_coeff == -1,
          f"regular global top form at a={a}", labels)
    check(sp.cancel(-sp.diff(lambda_coeff, v)) == omega_coeff,
          f"d lambda chart at a={a}", labels)
    check(sp.residue(lambda_coeff, t, 0) == -1,
          f"primitive has logarithmic transition at a={a}", labels)

    # Critical divisor and its exact target image.
    critical_y = -1 / ((a + 1) * x**a)
    critical_v = sp.cancel(Q.subs(y, critical_y))
    image_eq = (a + 1)**(a + 1) * critical_y * critical_v**a + a**a
    check(sp.cancel(fp.subs(y, critical_y)) == 0,
          f"critical divisor at a={a}", labels)
    check(sp.cancel(image_eq) == 0,
          f"critical image equation at a={a}", labels)
    check(sp.cancel(sp.diff(fp, y).subs(y, critical_y)) != 0,
          f"critical divisor simple at a={a}", labels)
    check(sp.cancel((y * x**(2 * a)).subs(y, critical_y)) != 0,
          f"dU coframe numerator survives at a={a}", labels)
    check(sp.cancel((-y * x**(a - 1)).subs(y, critical_y)) != 0,
          f"dV coframe numerator survives at a={a}", labels)

    # Positive residue control and deliberate mutations.
    check(sp.residue(sp.diff(t**3 + t**(-4), t), t, 0) == 0,
          f"exact differential residue control at a={a}", labels)
    check(sp.cancel(sp.residue(1 / t, t, 0)) != 0,
          f"mutation logarithmic residue detected at a={a}", labels)
    check(sp.cancel(jac.subs({x: 1, y: -sp.Rational(1, a + 1)})) == 0,
          f"non-Keller affine critical point at a={a}", labels)
    check(sp.cancel(jac + 1) != 0,
          f"mutation constant-Jacobian claim rejected at a={a}", labels)


def main() -> None:
    labels: list[str] = []
    for a in range(2, 8):
        audit_index(a, labels)
        audit_geometry(a, labels)
    print(json.dumps({
        "checks": len(labels),
        "indices": "2<=a<=7",
        "mutations": 6 * 4,
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "status": "PASS-INDEPENDENT-RE-CONTROL",
    }, sort_keys=True))


if __name__ == "__main__":
    main()
