#!/usr/bin/env python3
"""Exact, bounded controls for the TEMPLATE-REPAIR author proofs.

Requires Python 3.10+ and SymPy.  Uses rational split fibres only; it does
not certify an arbitrary algebraic fibre, topology, or a Keller source.
Run: python3 check_template_repairs.py
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from math import comb
import json
import platform

import sympy as sp

T, X, U, V, W = sp.symbols("T t u v w")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def poly(expr: sp.Expr, variable: sp.Symbol = X) -> sp.Poly:
    return sp.Poly(expr, variable, domain=sp.QQ)


@dataclass(frozen=True)
class Witness:
    parameter: int
    bound: int
    direction: sp.Expr
    intercept: sp.Expr


def validate_passport(p: sp.Expr, h: sp.Expr, s: int,
                      u0: sp.Rational, roots: tuple[sp.Rational, ...]) -> None:
    """Reject partial, repeated, nonrational or h-vanishing fibres."""
    pp, hh = poly(p), poly(h)
    if pp.LC() != 1 or pp.degree() < 2 or hh.is_zero or hh.LC() != 1:
        raise ValueError("Expected monic p of degree >=2 and nonzero monic h")
    if not isinstance(s, int) or hh.degree() > s - 2:
        raise ValueError("Outside the two-spare-degree hypothesis")
    if not all(sp.sympify(a).is_Rational for a in roots):
        raise ValueError("This finite checker implements rational split fibres only")
    if len(roots) != pp.degree() or len(set(roots)) != len(roots):
        raise ValueError("Fibre must contain every root, with no repetitions")
    expected = sp.prod(X - a for a in roots)
    if poly(p - u0 - expected) != poly(0):
        raise ValueError("Roots are not a complete exact fibre passport")
    if any(hh.eval(a) == 0 for a in roots):
        raise ValueError("Fibre meets h=0")


def actual_certificate(m: sp.Expr, q: sp.Expr,
                       roots: tuple[sp.Rational, ...]) -> bool:
    """Check literal line slopes/determinants, not the proof expansion."""
    slopes = [sp.expand(m).subs(X, a) for a in roots]
    heights = [sp.expand(q).subs(X, a) for a in roots]
    if any(slopes[i] == slopes[j] for i, j in combinations(range(len(roots)), 2)):
        return False
    for ids in combinations(range(len(roots)), 3):
        if sp.Matrix([[1, slopes[i], heights[i]] for i in ids]).det() == 0:
            return False
    return True


def certificate(p: sp.Expr, h: sp.Expr, s: int, u0: sp.Rational,
                roots: tuple[sp.Rational, ...], q_star: sp.Expr) -> Witness:
    """Find the theorem's exact witness on a supplied complete rational fibre.

    This verifies h-multiple perturbations and degree bounds. Membership of
    q_star in the user's jet kernel remains an explicit external premise.
    In the boundary case q_star is unused because q_T itself is a multiple
    of h, so its membership follows from h*C[t] being in that kernel.
    """
    validate_passport(p, h, s, u0, roots)
    boundary = poly(h).degree() == s - 2
    if not boundary and (poly(q_star).degree() != s or poly(q_star).LC() != 1):
        raise ValueError("Interior q_star must be monic of degree s")
    r = len(roots)
    bound = comb(r, 2) + (2 if boundary else 4) * comb(r, 3)
    for n in range(bound + 1):
        m = sp.expand((X + n) * h)
        q = sp.expand((X**2 + n**2) * h if boundary else
                      q_star + n**2 * X**2 * h + n**4 * h)
        require(poly(m).degree() <= s - 1, "Direction changed leading degree")
        require(poly(q).degree() == s and poly(q).LC() == 1, "Lost monicity")
        require(poly(m).rem(poly(h)).is_zero, "Direction does not vanish in jets")
        remainder = q if boundary else q - q_star
        require(poly(remainder).rem(poly(h)).is_zero, "Perturbation changes jets")
        if actual_certificate(m, q, roots):
            return Witness(n, bound, m, q)
    raise AssertionError("Bounded witness construction failed on valid input")


def p_coordinates(f: sp.Expr, p: sp.Expr) -> list[sp.Expr]:
    """Unique f=sum_i a_i(p)*t^i via repeated monic Euclidean division."""
    pp = poly(p)
    if pp.LC() != 1 or pp.degree() < 1:
        raise ValueError("p must be nonconstant and monic")
    coefficients = [sp.Integer(0)] * pp.degree()
    current = poly(f)
    power = 0
    while not current.is_zero:
        current, remainder = current.div(pp)
        for (i,), coefficient in remainder.terms():
            coefficients[i] += coefficient * U**power
        power += 1
    result = [sp.expand(a) for a in coefficients]
    reconstructed = sum(a.subs(U, p) * X**i for i, a in enumerate(result))
    require(poly(reconstructed - f).is_zero, "p-coordinate reconstruction failed")
    return result


def primitive_generator(m: sp.Expr, p: sp.Expr) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    coefficients = p_coordinates(m, p)
    divisor = poly(0, U)
    for a in coefficients[1:]:
        divisor = sp.gcd(divisor, poly(a, U))
    if divisor.is_zero:
        raise ValueError("m is in C[p], so supplies no rank-two generator")
    divisor = divisor.monic()
    h1 = sum(poly(a, U).exquo(divisor).as_expr().subs(U, p) * X**i
             for i, a in enumerate(coefficients) if i > 0)
    h1 = sp.expand(h1)
    require(poly(h1).degree() <= poly(m).degree(), "Primitive degree increased")
    require(poly(h1).degree() % poly(p).degree() != 0, "Wrong degree residue")
    require(poly(m - coefficients[0].subs(U, p) - divisor.as_expr().subs(U, p) * h1).is_zero,
            "Saturation reconstruction failed")
    return h1, coefficients[0], divisor.as_expr()


def must_reject(call, label: str) -> None:
    try:
        call()
    except ValueError:
        return
    raise AssertionError("Invalid passport was accepted: " + label)


def test_determinant_identities() -> None:
    a, b, c, ha, hb, hc, wa, wb, wc = sp.symbols("a b c ha hb hc wa wb wc")
    xx = sp.Matrix([a, b, c])
    one = sp.ones(3, 1)
    # Treat inverse h-values as independent b-coordinates.
    bb = sp.Matrix([ha, hb, hc])
    ww = sp.Matrix([wa, wb, wc])
    xx2 = sp.Matrix([a*a, b*b, c*c])
    det = lambda *columns: sp.Matrix.hstack(*columns).det()
    d0, d1, d2 = det(bb, xx, xx2), det(bb, one, xx2), det(bb, xx, one)
    require(sp.expand(det(bb, xx + T*one, xx2 + T*T*one) - d0 - T*d1 - T*T*d2) == 0,
            "Boundary determinant identity failed")
    expected = det(bb, xx, ww) + T*det(bb, one, ww) + T*T*d0 + T**3*d1 + T**4*d2
    require(sp.expand(det(bb, xx + T*one, ww + T*T*xx2 + T**4*one) - expected) == 0,
            "Interior determinant identity failed")


def main() -> None:
    test_determinant_identities()
    cases = []
    for r in range(2, 9):
        roots = tuple(sp.Rational(i) for i in range(1, r + 1))
        p = sp.expand(sp.prod(X - a for a in roots))
        s = r + 1
        for d in sorted({0, max(0, s-3), s-2}):
            h = sp.expand((X + 2)**d)
            q_star = sp.expand(h * X**(s-d))
            witness = certificate(p, h, s, sp.Rational(0), roots, q_star)
            cases.append({"r": r, "s": s, "D": d, "T": witness.parameter,
                          "bound": witness.bound})
    # An explicitly decomposable p outside the old full-interpolation range.
    roots = tuple(map(sp.Rational, (-2, -1, 1, 2)))
    p, h, s = X**4 - 5*X**2 + 4, (X-3)**3, 5
    witness = certificate(p, h, s, sp.Rational(0), roots, X**2*h)
    require(poly(h).degree() > s - poly(p).degree(), "Control is inside old bound")
    cases.append({"decomposable": True, "r": 4, "s": s, "D": 3,
                  "T": witness.parameter, "bound": witness.bound})
    # Make the search actually reject T=0 in each branch of the algorithm.
    for label, hh, qq in (("boundary_retry", X**3, X**5),
                          ("interior_retry", sp.Integer(1), X*p)):
        retried = certificate(p, hh, s, sp.Rational(0), roots, qq)
        require(retried.parameter > 0, "Retry control did not exercise the search")
        cases.append({"control": label, "r": 4, "s": s,
                      "D": int(poly(hh).degree()), "T": retried.parameter,
                      "bound": retried.bound})
    must_reject(lambda: certificate(p, h, s, sp.Rational(0), roots[:-1], X**2*h), "missing root")
    must_reject(lambda: certificate(p, h, s, sp.Rational(0), (roots[0],)*4, X**2*h), "repeated roots")
    must_reject(lambda: certificate(p, (X-1)**3, s, sp.Rational(0), roots, X**2*(X-1)**3), "h zero")
    must_reject(lambda: certificate(p, (X-3)**4, s, sp.Rational(0), roots, X*(X-3)**4), "degree wall")
    must_reject(lambda: certificate(p, h, s, sp.Rational(1), roots, X**2*h), "wrong fibre value")
    require(not actual_certificate(sp.Integer(1), X**2*h, roots), "Equal-slope mutation escaped")
    require(not actual_certificate(X, 2*X+1, roots), "Concurrent-line mutation escaped")

    # Sharpness: all allowed directions reduce to constants mod p-u.
    for r in range(2, 9):
        for direction in (sp.Integer(1), X**r):
            remainder = sp.Poly(direction, X, domain=sp.QQ.frac_field(U)).rem(
                sp.Poly(X**r-U, X, domain=sp.QQ.frac_field(U)))
            require(remainder.degree() == 0, "Sharpness direction separates a fibre")

    # Saturation repair, including a countercontrol to generator-in-L0.
    p = X**3-X
    m_a, m_b = (p+1)*X, (p**2+1)*X
    h1, a0, divisor = primitive_generator(m_a, p)
    require(poly(h1-X).is_zero and a0 == 0 and divisor == U+1, "Wrong primitive generator")
    require(poly((m_b-(p-1)*m_a)/2-X).is_zero, "Bezout certificate failed")
    require(sp.gcd(poly(U+1, U), poly(U**2+1, U)) == poly(1, U), "Noncoprime control")
    aa, bb = sp.symbols("alpha beta")
    # No nonzero constant lies in span_C(u+1,u^2+1).
    require(sp.solve(sp.Poly(aa*(U+1)+bb*(U**2+1)-1, U).all_coeffs(), [aa, bb]) == [],
            "Generator-in-L0 countercontrol failed")
    for p in (X**2-X, X**3-X, X**4-5*X**2+4):
        for exponent in range(1, poly(p).degree()):
            m = (p**2+1) + (p-2)*(X**exponent + p*X)
            primitive_generator(m, p)

    # Ramification-weighted multiplicities, not equal multiplicities.
    p = X**3-3*X
    require(poly(p+2-(X-1)**2*(X+2)).is_zero, "Ramified-fibre identity failed")
    factors = dict((str(f.as_expr()), int(e)) for f, e in sp.factor_list(poly(p+2))[1])
    require(sorted(factors.values()) == [1, 2], "Unequal multiplicities not detected")

    # Exact linking-number falsifier for the positive filling sign.
    f1 = U-V**3+V
    f = U**4+U**2*W-W**3
    require(sp.expand(f.subs(W, U*V)-U**3*f1) == 0, "Resultant pullback identity failed")
    forward = sp.Matrix([[1, 3], [0, 1]])
    require(forward*sp.Matrix([-3, 1]) == sp.Matrix([0, 1]), "Negative slope wrong")
    require(forward*sp.Matrix([3, 1]) == sp.Matrix([6, 1]), "Positive-sign mutation not caught")

    print(json.dumps({
        "status": "PASS (exact finite controls; not independent review)",
        "python": platform.python_version(), "sympy": sp.__version__,
        "certificate_cases": cases,
        "symbolic_determinant_identities": 2,
        "rejected_invalid_passports": 5,
        "rejected_geometric_mutations": 2,
        "sharpness_degrees": list(range(2, 9)),
        "saturation_countercontrol": "PASS",
        "ramification_multiplicity_control": "PASS",
        "filling_sign_H1_control": "PASS",
        "scope": "QQ exact split-fibre, polynomial and H1-coordinate controls only"
    }, indent=2))


if __name__ == "__main__":
    main()
