#!/usr/bin/env python3
"""Exact bounded replay of the joint control, not its universal proof.

Coefficient field Q; source variable order (s,t), chart order (c,u).
No saturation or localization is used for the polynomial tests. The rational
Keller control is explicitly tested in Q(s,t), with retained denominator
3*(s**2*t+1)-2. The proof handles arbitrary m,l and the actual normalizer.
"""

import json

import sympy as sp


s, t, c, u, k, z = sp.symbols("s t c u k z")
U, V, X, Y, h = sp.symbols("U V X Y h")
quarter = sp.Rational(1, 4)
a = -sp.Rational(4, 27)
vk = k**2 * (k - 1)
pk = sp.diff(vk, k)
ks = s**2 * t + 1
gs = s**3 * t + s
checks = []


def equal(name, lhs, rhs=0):
    difference = sp.cancel(lhs - rhs)
    if difference != 0:
        raise AssertionError(f"{name}: {sp.factor(difference)}")
    checks.append(name)


def jac(f, g, x, y):
    return sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x)


def source_period(poly):
    """Compute the stated source primitive, then its actual Laurent residue."""
    source_poly = sp.Poly(sp.expand(poly), s, t)
    primitive = sum(
        coeff * s**i * t**(j + 1) / (j + 1)
        for (i, j), coeff in source_poly.terms()
    )
    pulled_form_coefficient = sp.expand(
        primitive.subs({s: 1 / u, t: -u**2}, simultaneous=True) / u**2
    )
    return pulled_form_coefficient.coeff(u, -1)


# Surface identities from the two actual source/chart parameterizations.
source_values = {"g": gs, "h": s * t, "j": s**2 * t, "t": t}
chart_values = {
    "g": c,
    "h": u * (u * c - 1),
    "j": u * c - 1,
    "t": u**2 * (u * c - 1),
}
for label, values in (("source", source_values), ("chart", chart_values)):
    g0, h0, j0, t0 = (values[name] for name in ("g", "h", "j", "t"))
    equal(f"{label}: h^2=tj", h0**2, t0 * j0)
    equal(f"{label}: tg=h(j+1)", t0 * g0, h0 * (j0 + 1))
    equal(f"{label}: hg=j(j+1)", h0 * g0, j0 * (j0 + 1))
equal("source chart volume", jac(1 / u, u**3 * c - u**2, c, u), u)
equal("critical-value factorization", vk - a, (3 * k - 2)**2 * (3 * k + 1) / 27)
equal("nonzero source period", source_period(gs), -sp.Rational(1, 2))

family_data = []
for m in range(1, 5):
    sm = sp.expand((3 * k + 1) * quarter * sum((vk / a)**j for j in range(m)))
    qm = sp.expand((k - 1) * sm)
    fm = z * (1 - (z / a)**m)
    P = sp.expand(gs * (3 * ks - 2))
    Q = sp.expand(t * sm.subs(k, ks))
    A = c * (3 * c * u - 2)
    B = sp.expand(u**2 * qm.subs(k, c * u))
    expected_source_jac = 1 - (m + 1) * (vk.subs(k, ks) / a)**m
    expected_chart_factor = 1 - (m + 1) * (vk.subs(k, c * u) / a)**m

    equal(f"m={m}: polynomial quotient", pk**2 * qm, fm.subs(z, vk))
    equal(f"m={m}: source Jacobian", jac(P, Q, s, t), expected_source_jac)
    equal(f"m={m}: chart Jacobian", jac(A, B, c, u), u * expected_chart_factor)
    equal(f"m={m}: source-to-chart P", P.subs({s: 1/u, t: u**3*c-u**2}, simultaneous=True), A)
    equal(f"m={m}: source-to-chart Q", Q.subs({s: 1/u, t: u**3*c-u**2}, simultaneous=True), B)
    equal(f"m={m}: S(0)", sm.subs(k, 0), quarter)
    equal(f"m={m}: S(1)", sm.subs(k, 1), 1)
    equal(f"m={m}: S(2/3)", sm.subs(k, sp.Rational(2, 3)), sp.Rational(3*m, 4))
    equal(f"m={m}: boundary A", A.subs(u, 0), -2*c)
    equal(f"m={m}: boundary B", B.subs(u, 0), 0)
    equal(f"m={m}: exact normal coefficient", sp.expand(B/u**2).subs(u, 0), -quarter)

    jac_difference = sp.Poly(sp.expand(expected_chart_factor - 1), u)
    actual_jet_order = min(monom[0] for monom, coeff in jac_difference.terms() if coeff)
    assert actual_jet_order == 2*m
    assert sp.Poly(expected_source_jac, s, t).total_degree() == 9*m
    assert sp.Poly(P, s, t).total_degree() == 7
    assert sp.Poly(Q, s, t).total_degree() == 9*m-5
    assert sp.expand(jac(A, B, c, u) - u) != 0
    checks.append(f"m={m}: non-Keller and exact jet order {2*m}")

    if m <= 3:
        for i in range(6):
            for j in range(3):
                equal(f"m={m}: source-primitive moment ({i},{j})", source_period(P**i * Q**j), 0)

    # A genuine mutation of the target subalgebra makes a moment nonzero.
    equal(f"m={m}: mutated target period", source_period(P + gs), -sp.Rational(1, 2))
    family_data.append({"m": m, "source_degrees": [7, 9*m-5], "jet_order": actual_jet_order})

# Positive monomial-J chart control and a deliberately rejected zero-J pair.
equal("positive chart determinant", jac(c, u**2/2, c, u), u)
equal("zero-J rejection", jac(c**2, c**4, c, u), 0)
assert jac(c**2, c**4, c, u) != u

# Finite target postcomposition is tested directly in independent variables.
for ell in range(1, 4):
    HH = U * V**ell
    AA, BB = U + HH**2, V + HH**3
    expected = 1 + 2*U*V**(2*ell) + 3*ell*U**3*V**(3*ell-1)
    equal(f"l={ell}: target determinant", jac(AA, BB, U, V), expected)
    eliminant = h - (X-h**2)*(Y-h**3)**ell
    assert sp.Poly(eliminant, h).degree() == 2 + 3*ell
    assert sp.Poly(eliminant, h).LC() == (-1)**ell
    equal(f"l={ell}: monic eliminant substitution", eliminant.subs({X: AA, Y: BB, h: HH}, simultaneous=True), 0)

# The formal exact limit has a retained pole, not a polynomial mate.
P_rational = sp.expand(s * pk.subs(k, ks))
Q_rational = t / (3*ks - 2)**2
equal("rational exact Keller determinant", jac(P_rational, Q_rational, s, t), 1)
pole_specialization = sp.cancel(Q_rational.subs(t, -1/(3*s**2) + z))
assert sp.limit(z**2 * pole_specialization, z, 0) == -1/(27*s**6)
checks.append("rational mate has an exact double retained pole")

# Normalized generic source chart, checked without assuming a new surface.
T = u**3*c-u**2
S = 1/u-T
new_g = sp.expand(S**3*T+S)
new_h = sp.expand(S*T)
new_j = sp.expand(S**2*T)
for name, value in (("g", new_g), ("h", new_h), ("j", new_j)):
    sp.Poly(value, c, u)  # rejects any surviving negative exponent
    checks.append(f"generic source chart: polynomial {name}")
equal("generic source chart boundary g", new_g.subs(u, 0), c)
equal("generic source chart boundary k", (new_j+1).subs(u, 0), 0)
equal("generic source chart volume", jac(S, T, c, u), u)

print(json.dumps({
    "status": "PASS-EXACT-BOUNDED-REPLAY",
    "sympy": sp.__version__,
    "coefficient_field": "Q",
    "family_cases": family_data,
    "moment_cases": "m=1..3, i=0..5, j=0..2, source polynomial primitive",
    "postcomposition_cases": "l=1..3, independent target variables",
    "checks_passed": len(checks),
    "controls": ["monomial-J positive", "non-Keller family", "zero-J rejected", "nonzero moment mutation", "rational retained double pole"],
    "non_claims": ["universal proof by computation", "normalizer certification by computation", "independent audit", "exact W16 counterexample"],
}, indent=2))
