#!/usr/bin/env python3
"""Exact controls of local-degree.md. Not a source-realization or JC2 test."""
from __future__ import annotations
import json
import platform
from fractions import Fraction
from math import gcd
import sympy as sp


def degree(e: int, f: int, a: int, b: int) -> Fraction:
    if any(type(x) is not int for x in (e, f, a, b)):
        raise ValueError("integer parameters required")
    if e < 2 or f < 1 or a < 2 or b <= a or gcd(a, b) != 1:
        raise ValueError("outside the stated local theorem")
    return Fraction(e * f * f * a * b, f * (a + b) - 1)


def main() -> None:
    s, t, A, B, C = sp.symbols("s t A B C")
    for k in range(1, 31):
        p = t**2 + s**(2*k)
        q = t**3 + sp.Rational(3, 2)*s**(2*k)*t
        jac = sp.det(sp.Matrix([[sp.diff(p, s), sp.diff(p, t)],
                                [sp.diff(q, s), sp.diff(q, t)]]))
        assert sp.expand(jac - 3*k*s**(4*k-1)) == 0
        assert sp.expand(q*q-p**3 + sp.Rational(1, 4)*s**(4*k)*(3*t*t+4*s**(2*k))) == 0
        assert sp.expand(t**3 - 3*p*t + 2*q) == 0
        assert degree(4*k, 1, 2, 3) == 6*k
        assert degree(4*k, 1, 2, 3) - 4*k == 2*k
    p = t**4 + 4*s**3*t
    q = t**6 + 6*s**3*t**3 + 6*s**6
    jac = sp.factor(sp.det(sp.Matrix([[sp.diff(p, s), sp.diff(p, t)],
                                     [sp.diff(q, s), sp.diff(q, t)]])))
    disc = sp.factor(p**3-q*q)
    resultant = sp.resultant(p.subs(s, 1), q.subs(s, 1), t)
    assert jac == -144*s**8
    assert sp.expand(disc + 4*s**9*(9*s**3+2*t**3)) == 0
    assert resultant == -48
    assert p.subs(s, 0) == t**4 and q.subs(s, 0) == t**6
    for r in (p, q):
        assert sp.expand(r.subs({s: -s, t: -t}, simultaneous=True)-r) == 0
    pp, qq = C**2+4*A*B, C**3+6*B**3+6*A**3
    subst = {A: s*s, B: s*t, C: t*t}
    assert sp.expand(pp.subs(subst)-p) == 0
    assert sp.expand(qq.subs(subst)-q) == 0
    assert sp.expand((A*C-B*B).subs(subst)) == 0
    # Restrictions to all three retained lines, using Q[c]/(2c^3+9).
    c = sp.symbols("c")
    pr = sp.rem(sp.expand(p.subs(t, c*s)), 2*c**3+9, c)
    qr = sp.rem(sp.expand(q.subs(t, c*s)), 2*c**3+9, c)
    assert sp.expand(pr + sp.Rational(1,2)*c*s**4) == 0
    assert sp.expand(qr + sp.Rational(3,4)*s**6) == 0
    assert degree(9, 2, 2, 3) == 24
    assert degree(9, 2, 2, 3)/2 == 12
    assert degree(9, 2, 2, 3)/2 - 9 == 3
    # Independent colength certificate for the homogeneous finite map.
    gb = sp.groebner([p, q], s, t, order="lex")
    leading = [tuple(g.LM(order=gb.order).exponents) for g in gb.polys]
    sx = min(i for i, j in leading if j == 0)
    ty = min(j for i, j in leading if i == 0)
    standard = [(i,j) for i in range(sx) for j in range(ty)
                if not any(i >= u and j >= v for u,v in leading)]
    assert len(standard) == 24
    # Deliberate false bridges must be rejected by valid controls.
    mutations = {
        "fixed_cusp_defect_le_milnor": degree(8,1,2,3)-8 > 2,
        "missing_f_squared": Fraction(9*2*6, 2*5-1) != 24,
        "forget_quotient_division": degree(9,2,2,3) != 12,
        "smooth_formula_on_quotient": degree(9,1,2,3) != 12,
        "full_bijectivity_without_smoothness": 12-9 > 2,
        "quotient_control_is_plane_source": 12-9-3 != 1,
        "wrong_jacobian_sign": jac != 144*s**8,
    }
    assert all(mutations.values())
    bad = [(1,1,2,3),(2,0,2,3),(2,1,2,4),(2,1,3,2),(True,1,2,3)]
    for row in bad:
        try:
            degree(*row)
        except ValueError:
            pass
        else:
            raise AssertionError(("invalid input accepted", row))
    print(json.dumps({
        "status":"EXACT-COMPUTATION-SCOPED", "python":platform.python_version(),
        "sympy":sp.__version__, "fixed_cusp_rows":30,
        "quotient_control":{"jacobian":str(jac),"discriminant":str(disc),
            "resultant":str(resultant),"groebner_leading_exponents":leading,
            "standard_monomials":standard,"colength":len(standard),
            "uniformizing_degree":24,"quotient_degree":12,"index":9,"defect":3},
        "mutations_rejected":mutations,"invalid_inputs_rejected":len(bad),
        "boundary":"No analytic/topological proof or actual source is certified by this script."
    }, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
