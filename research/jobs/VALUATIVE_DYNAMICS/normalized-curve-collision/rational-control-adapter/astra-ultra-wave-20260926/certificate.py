#!/usr/bin/env python3
"""Exact behavioral controls over Q, interpreted geometrically over C.

No source or configuration edits. Run with Python and SymPy; JSON goes to stdout.
The independent oracles are Jacobians, reduced denominators, irreducibility,
discriminants, and exact local orders, rather than repository-state checks.
"""
import json
import sympy as S

x, y, t, s, z = S.symbols("x y t s z")


def clean(expr):
    return S.cancel(expr)


def jac(pair):
    return clean(S.Matrix(pair).jacobian((x, y)).det())


def on_curve(pair, gamma):
    return tuple(clean(f.subs({x: gamma[0], y: gamma[1]}, simultaneous=True))
                 for f in pair)


def order_zero(expr, variable=t):
    numerator, denominator = S.fraction(clean(expr))
    def order(poly):
        return min(monomial[0] for monomial, coefficient
                   in S.Poly(poly, variable).terms() if coefficient != 0)
    return order(numerator) - order(denominator)


def cover(n):
    relation = S.Poly(t**n-s, t, domain=S.QQ.frac_field(s))
    assert relation.is_irreducible
    disc = S.factor(S.discriminant(relation.as_expr(), t))
    assert order_zero(disc, s) == n-1
    assert order_zero(t**n) == n
    at_infinity = clean(1 / ((t**n).subs(t, 1/z)))
    assert order_zero(at_infinity, z) == n
    return {"degree": n, "irreducible_relation": str(relation.as_expr()),
            "discriminant": str(disc), "derivative": str(n*t**(n-1)),
            "ramification_index_zero": n, "ramification_index_infinity": n}


H7 = (y**5, (y**10-x-1/y)/(5*y**4))
T = (x**10/y, y**2/x**9)
F0 = (x**2, y)
H_gamma, T_gamma, F_gamma = (t**10, t), (t, t**10), (t, 0)
H_value, T_value, F_value = (on_curve(H7, H_gamma),
                           on_curve(T, T_gamma), on_curve(F0, F_gamma))
assert jac(H7) == 1
assert jac(T) == 11
assert jac(F0) == 2*x
assert H_value == (t**5, -1/(5*t**5))
assert T_value == (1, t**11)
assert F_value == (t**2, 0)
assert clean(H_value[0]*H_value[1]) == -S.Rational(1, 5)
assert order_zero(H_value[1]) == -5
assert S.factor(S.fraction(clean(H7[1]))[1]) == 5*y**5
assert clean(5*y**5*H7[1]).subs(y, 0) == -1
assert S.fraction(clean(T[0]))[1] == y
assert S.fraction(clean(T[1]))[1] == x**9

# Independent extension obstruction: a regular etale differential cannot kill
# the nonzero tangent of the smooth source curve at its removed origin.
source_tangent = S.Matrix(T_gamma).diff(t).subs(t, 0)
extended_image_tangent = S.Matrix(T_value).diff(t).subs(t, 0)
assert source_tangent == S.Matrix((1, 0))
assert extended_image_tangent == S.Matrix((0, 0))

# Positive oracle: global constant Jacobian is unnecessary on a whole curve.
G = (x, x*y**2+y)
assert jac(G) == 1+2*x*y
assert clean(jac(G).subs(x, 0)) == 1
assert on_curve(G, (0, t)) == (0, t)

# Deliberate mutation: xy gives the SAME restricted curve map but destroys
# constant ambient Jacobian. Curve evaluation alone must not admit this map.
T_mutated = (x**10/y, x*y)
assert on_curve(T_mutated, T_gamma) == T_value
assert jac(T_mutated) == 11*x**10/y
assert not jac(T_mutated).is_constant(x, y)

report = {
    "coefficient_field": "Q; geometry over C, characteristic zero",
    "variable_order": ["x", "y", "t", "s"],
    "H7": {"jacobian": str(jac(H7)), "ambient_domain": "y != 0",
           "source_curve": "x=y^10", "source_normalization": "A1_t",
           "removed_finite_parameters": ["0"], "actual_source": "C*_t",
           "composition": list(map(str, H_value)),
           "target_normalization": "C*_s, (U,V)=(s,-1/(5*s))",
           "normalization_map": "s=t^5", "pole_order_at_removed_zero": 5,
           "cover": cover(5)},
    "T": {"jacobian": str(jac(T)), "ambient_domain": "x*y != 0",
          "source_curve": "y=x^10", "source_normalization": "A1_t",
          "removed_finite_parameters": ["0"], "actual_source": "C*_t",
          "composition": list(map(str, T_value)),
          "closed_target_normalization": "A1_s, (U,V)=(1,s)",
          "actual_image": "s != 0", "normalization_map": "s=t^11",
          "composition_extends_at_zero": True,
          "etale_ambient_extension_at_zero_possible": False,
          "cover": cover(11)},
    "polynomial_negative": {"map": ["x^2", "y"],
          "jacobian": str(jac(F0)), "removed_finite_parameters": [],
          "non_etale_curve_parameters": ["0"], "cover": cover(2)},
    "polynomial_positive": {"map": list(map(str, G)),
          "jacobian": str(jac(G)), "curve": "x=0", "normalization_degree": 1},
    "deliberate_mutation": {"map": list(map(str, T_mutated)),
          "same_curve_composition": True, "jacobian": str(jac(T_mutated)),
          "constant_jacobian_admission": "rejected"},
    "status": "all exact algebraic assertions passed; no Keller-source promotion"
}
print(json.dumps(report, indent=2, sort_keys=True))
