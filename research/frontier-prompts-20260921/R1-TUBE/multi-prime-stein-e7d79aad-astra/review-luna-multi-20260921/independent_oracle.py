#!/usr/bin/env python3
"""Independent exact checks for the two-prime trace packet.

This file reconstructs the integer/rational part from the simultaneous
Seifert equations instead of importing the author checker.  It also checks
the explicit affine control and deliberately mutated data.  It is not a
topology oracle: the actual source/collar/trace maps are reviewed in the
companion prose.
"""

from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, prod

import sympy as sy


F = Fraction


def qform(Q, v):
    return sum(v[i] * Q[i][j] * v[j] for i in range(2) for j in range(2))


def exceeds_adjunction(Q, c, v, genus):
    if v == (0, 0) and genus == 0:
        return False
    return qform(Q, v) + abs(c[0] * v[0] + c[1] * v[1]) > 2 * genus - 2


def pattern_equations(a1, a2, inherited):
    """Return (L,e,Q,D) from the determinant/Euler equations.

    If t is the number of genuine inherited cone orders and D their product,
    the orbifold equation and integral S^3 determinant give

        L = a1*a2*D*(t-sum(1/A)+1/a1+1/a2).

    This is the author's equation (4.4), rederived here as the input
    specification rather than read from their implementation.
    """
    t = len(inherited)
    D = prod(inherited) if inherited else 1
    Pi = a1 * a2 * D
    L = Pi * (F(t, 1) - sum((F(1, A) for A in inherited), F(0))
               + F(1, a1) + F(1, a2))
    e1, e2 = F(L - 1, a1), F(L - 1, a2)
    Q = ((F(1 - a2 * D, a1), F(-D)),
         (F(-D), F(1 - a1 * D, a2)))
    return L, (e1, e2), Q, D


def marked_fibre_equations(a1, a2, Q, D):
    """Check both torus equations in H_1(link exterior).

    With ell=-D and m_i=ell_i+n_i*lambda_i, h has coordinates
    (-a2*D,-a1*D).  This tests the two independent coordinate expressions,
    rather than merely checking the displayed matrix entries.
    """
    h_expected = (-a2 * D, -a1 * D)
    h_from_1 = (a1 * Q[0][0] - 1, a1 * Q[0][1])
    h_from_2 = (a2 * Q[1][0], a2 * Q[1][1] - 1)
    return h_from_1 == h_expected and h_from_2 == h_expected


def run_trace_checks():
    stats = {"patterns": 0, "regular_rows": 0, "one_exceptional_rows": 0,
             "two_exceptional_rows": 0, "annulus_failures": 0,
             "exceptional_failures": 0}
    # This is deliberately a different finite calibration range from the
    # author script; the proof itself is the unbounded formula above.
    max_order = 17
    inherited_choices = [()]
    inherited_choices += [(A,) for A in range(2, max_order + 1)]
    inherited_choices += list(combinations_with_replacement(range(2, max_order + 1), 2))

    for a1 in range(1, max_order + 1):
        for a2 in range(1, max_order + 1):
            for inherited in inherited_choices:
                genuine = list(inherited) + [a for a in (a1, a2) if a > 1]
                if len(genuine) > 2 or (len(genuine) == 2 and gcd(*genuine) != 1):
                    continue
                stats["patterns"] += 1
                L, e, Q, D = pattern_equations(a1, a2, inherited)
                assert L.denominator == 1
                assert marked_fibre_equations(a1, a2, Q, D)

                if a1 > 1 and a2 > 1:
                    stats["two_exceptional_rows"] += 1
                    # There is no inherited genuine order in this pattern;
                    # the smaller cap order makes Q[1,1] strictly between
                    # -1 and 0, so it cannot be an integral handle framing.
                    assert not (L.denominator == 1 and e[0].denominator == 1
                                and e[1].denominator == 1
                                and Q[1][1].denominator == 1)
                    continue

                if L < 5 or any(x.denominator != 1 or x < 1 for x in e):
                    continue
                assert all(Q[i][i].denominator == 1 for i in range(2))
                c = (1 - e[0], 1 - e[1])
                # The Chern and framing parities are not used as the proof;
                # this is a consistency check on the same primitive basis.
                assert all((c[i] - Q[i][i]).denominator == 1 for i in range(2))

                if a1 == a2 == 1:
                    stats["regular_rows"] += 1
                    assert qform(Q, (1, -1)) == 2
                    if not exceeds_adjunction(Q, c, (1, -1), 0):
                        stats["annulus_failures"] += 1
                    assert exceeds_adjunction(Q, c, (1, -1), 0)
                else:
                    stats["one_exceptional_rows"] += 1
                    exceptional = 0 if a1 > 1 else 1
                    A = inherited[0] if inherited else 1
                    v = (1, 0) if exceptional == 0 else (0, 1)
                    assert Q[exceptional][exceptional] + abs(c[exceptional]) == 2 * A - 2
                    if not exceeds_adjunction(Q, c, v, 0):
                        stats["exceptional_failures"] += 1
                    assert exceeds_adjunction(Q, c, v, 0)
                    assert not exceeds_adjunction(Q, c, (0, 0), 0)

    assert stats["annulus_failures"] == 0
    assert stats["exceptional_failures"] == 0
    return stats


def run_affine_control_checks():
    x, t, y, u, v = sy.symbols("x t y u v")
    z = t * (x**2 * t**2 - 1)
    P = z**2 + x
    Q = z**3 + sy.Rational(3, 2) * x * z
    jac = sy.expand(sy.diff(P, x) * sy.diff(Q, t)
                    - sy.diff(P, t) * sy.diff(Q, x))
    assert sy.expand(jac - sy.Rational(3, 2) * x * (3 * x**2 * t**2 - 1)) == 0
    assert sy.expand(x * z - (x * t) * ((x * t)**2 - 1)) == 0
    assert sy.expand(z**3 - 3 * P * z + 2 * Q) == 0
    assert sy.expand(sy.diff(z, t) - (3 * x**2 * t**2 - 1)) == 0
    # The retained factors cannot be deleted from the actual pullback.
    assert sy.expand(jac - sy.Rational(3, 2) * x) != 0
    assert all((3 * y**2 - 1).subs(y, a) != 0 for a in (0, 1, -1))

    # The compactified carrier: v_+=E0-E+, v_-=E0-E- in the basis
    # (Fx,Fy,E0,E+,E-), with the usual P1xP1 plus three exceptional forms.
    ambient = sy.Matrix([[0, 1, 0, 0, 0], [1, 0, 0, 0, 0],
                         [0, 0, -1, 0, 0], [0, 0, 0, -1, 0],
                         [0, 0, 0, 0, -1]])
    cocores = sy.Matrix([[0, 0], [0, 0], [1, 1], [-1, 0], [0, -1]])
    boundary = sy.Matrix([[1, 0, 1], [0, 1, 0], [0, 0, -1],
                          [0, 0, -1], [0, 0, -1]])
    exceptional = sy.Matrix([[0, 0], [0, 0], [0, 0], [1, 0], [0, 1]])
    assert cocores.T * ambient * cocores == sy.Matrix([[-2, -1], [-1, -2]])
    assert cocores.T * ambient * boundary == sy.zeros(2, 3)
    assert cocores.T * ambient * exceptional == sy.eye(2)
    # K_Y is trivial in the control; c1(TY) in the ambient compactification
    # is 2Fx+2Fy-E0-E+-E- and restricts to zero on the cocore lattice.
    c1 = sy.Matrix([2, 2, -1, -1, -1])
    assert cocores.T * ambient * c1 == sy.zeros(2, 1)
    assert all(qform(((-2, -1), (-1, -2)), w) == -2
               for w in ((1, 0), (0, 1), (1, -1)))
    return {"jacobian": str(jac), "compact_matrix": [[-2, -1], [-1, -2]]}


def run_mutations():
    Q = ((F(-5), F(-6)), (F(-6), F(-5)))  # inherited (2,3), regular caps
    c = (F(-17), F(-17))
    out = {}
    out["drop_c1_removes_component"] = not exceeds_adjunction(Q, (F(0), F(0)), (1, 0), 1)
    out["annulus_survives_drop_c1"] = exceeds_adjunction(Q, (F(0), F(0)), (1, -1), 0)
    shifted = ((F(-17), F(-6)), (F(-6), F(-17)))
    out["wrong_framing_removes_two_tests"] = (
        not exceeds_adjunction(shifted, c, (1, 0), 1)
        and not exceeds_adjunction(shifted, c, (1, -1), 0))
    # A split link or a shifted diagonal does not satisfy the independently
    # reconstructed fibre coordinates h=(-6,-6).
    out["split_link_breaks_marking"] = not marked_fibre_equations(1, 1,
        ((F(-5), F(0)), (F(0), F(-5))), F(6))
    out["shifted_matrix_breaks_marking"] = not marked_fibre_equations(1, 1, shifted, F(6))
    q_aff = ((F(-2), F(-1)), (F(-1), F(-2)))
    out["false_c1_rejects_control"] = exceeds_adjunction(q_aff, (F(-1), F(-1)), (1, 0), 0)
    out["zero_framing_rejects_control"] = exceeds_adjunction(((F(0), F(-1)),
                                                                (F(-1), F(-2))),
                                                               (F(0), F(0)), (1, 0), 0)
    out["null_sphere_exception"] = not exceeds_adjunction(q_aff, (F(0), F(0)), (0, 0), 0)
    assert all(out.values())
    return out


if __name__ == "__main__":
    print({"trace": run_trace_checks(),
           "affine": run_affine_control_checks(),
           "mutations": run_mutations(),
           "status": "PASS",
           "scope": "independent exact arithmetic and affine-control checks; topology excluded"})
